#!/usr/bin/env python3
"""Swappable OCR backends. Each one turns a page image into a Page.

Add a model by writing a class with .name and .extract(image_path) -> Page and
registering it in BACKENDS. Nothing else in the harness changes.
"""
from __future__ import annotations

import json
from pathlib import Path

from schema import ALL_COLS, MONTHS, CityBlock, Page


class Backend:
    name = "base"
    available = False

    def extract(self, image_path: Path) -> Page:  # pragma: no cover
        raise NotImplementedError


class JSONBackend(Backend):
    """Loads a hand-keyed or previously-saved extraction.

    Used for the ground-truth page and to re-score a saved run without
    re-running a model.
    """
    name = "json"
    available = True

    def __init__(self, json_dir: Path):
        self.json_dir = Path(json_dir)

    def extract(self, image_path: Path) -> Page:
        p = self.json_dir / (Path(image_path).stem + ".json")
        if not p.exists():
            raise FileNotFoundError(f"no saved extraction at {p}")
        return page_from_dict(json.loads(p.read_text(encoding="utf-8")))


class PaddleOCRVLBackend(Backend):
    """PaddleOCR-VL via the paddleocr package.

    Returns the page's tables as structured output, which parse_markdown_tables
    then maps onto the KGA schema.
    """
    name = "paddleocr-vl"

    def __init__(self, **kwargs):
        self.kwargs = kwargs
        self._pipe = None
        try:
            import paddleocr  # noqa: F401
            self.available = True
        except Exception:
            self.available = False

    def _pipeline(self):
        if self._pipe is None:
            from paddleocr import PaddleOCRVL
            self._pipe = PaddleOCRVL(**self.kwargs)
        return self._pipe

    def extract(self, image_path: Path) -> Page:
        out = self._pipeline().predict(str(image_path))
        raw = []
        for res in out:
            raw.append(res.markdown if hasattr(res, "markdown") else str(res))
        page = Page(label=Path(image_path).stem, source_file=str(image_path),
                    backend=self.name)
        page.notes = "\n\n".join(str(r) for r in raw)
        return page


class TesseractBackend(Backend):
    """Documented floor, not a candidate."""
    name = "tesseract"

    def __init__(self, lang="deu_frak+deu"):
        self.lang = lang
        import shutil
        self.available = shutil.which("tesseract") is not None

    def extract(self, image_path: Path) -> Page:
        import subprocess
        r = subprocess.run(["tesseract", str(image_path), "stdout",
                            "-l", self.lang, "--psm", "6"],
                           capture_output=True, text=True, timeout=600)
        page = Page(label=Path(image_path).stem, source_file=str(image_path),
                    backend=self.name)
        page.notes = r.stdout
        return page


def page_from_dict(d: dict) -> Page:
    page = Page(label=d.get("label", ""), source_file=d.get("source_file", ""),
                backend=d.get("backend", "json"), notes=d.get("notes", ""))
    for bd in d.get("blocks", []):
        page.blocks.append(CityBlock(
            city=bd.get("city", "?"),
            population=bd.get("population"),
            data_year=bd.get("data_year"),
            months={m: bd.get("months", {}).get(m, {}) for m in MONTHS
                    if m in bd.get("months", {})},
            annual=bd.get("annual", {}),
        ))
    return page


def page_to_dict(p: Page) -> dict:
    return {
        "label": p.label, "source_file": p.source_file, "backend": p.backend,
        "notes": p.notes,
        "blocks": [{"city": b.city, "population": b.population,
                    "data_year": b.data_year, "months": b.months,
                    "annual": b.annual} for b in p.blocks],
    }


BACKENDS = {
    "json": JSONBackend,
    "paddleocr-vl": PaddleOCRVLBackend,
    "tesseract": TesseractBackend,
}
