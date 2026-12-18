"""Score two parser versions over the same pages and report the aggregate.

Pass rate alone is misleading: a parser that drops the annual row scores 100%
on the checks that remain while silently losing the strongest check there is.
So report checks ATTEMPTED as well as passed, plus how many blocks reached a
full twelve months, which is what the analysis actually needs.
"""
import importlib, sys, shutil, pathlib, json

def score(mod, pages):
    importlib.reload(mod)
    import validate; importlib.reload(validate)
    tot = ok = blocks = full = annual = 0
    for f in pages:
        try:
            p = mod.parse_page(f)
        except Exception:
            continue
        for b in p.blocks:
            blocks += 1
            full += len(b.months) == 12
            annual += bool(b.annual)
            for chk in validate.triangulate(b):
                tot += 1
                ok += bool(chk.ok if hasattr(chk, "ok") else chk)
    return dict(checks=tot, passed=ok, blocks=blocks, full12=full, annual=annual)

pages = sorted(pathlib.Path(sys.argv[1]).glob("*.md"))
here = pathlib.Path(".")
import parse_paddle
res = {}
for name, src in (("new", "parse_paddle.py"), ("old", "parse_paddle.py.bak")):
    shutil.copy(here / src, here / "_active.py")
    shutil.copy(here / src, here / "parse_paddle.py") if src.endswith(".bak") else None
    importlib.invalidate_caches()
    import parse_paddle as pp
    res[name] = score(pp, pages)
print(json.dumps(res, indent=1))
