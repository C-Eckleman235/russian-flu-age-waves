# Preregistration protocol

**Purpose:** to guard against the garden of forking paths, not against fraud.
Every analysis choice we would otherwise be tempted to make after seeing
results — specification, sample, outcome, what counts as confirming or
refuting — gets written down first.

Same protocol as the Dollars per Vote project, reusing its scripts.

## Procedure

1. **Draft** `prereg/<NN>-<name>.md` before computing any outcome in the sample
   it covers. Downloading, OCRing, parsing and checking coverage are fine.
   Computing age-specific excess in that sample is not.
2. **Freeze** with `bash code/freeze_prereg.sh prereg/NN-name.md`, which
   commits the file, tags it with the SHA-256 in the tag message,
   OpenTimestamps it (only the hash leaves the machine; it is anchored in the
   Bitcoin blockchain), writes the `.ots` proof, adds a register row, and
   pushes.
3. **Complete the proof** a few hours later with
   `bash code/upgrade_stamps.sh`.
4. **Deviate only in writing.** Anything that has to change goes in
   [deviations.md](deviations.md) *before* the changed analysis runs, with an
   honest note on whether we had seen results when we decided.
5. **Report** the preregistered result even when it is boring, alongside any
   deviation-based result, clearly labelled.

### How anyone can verify a preregistration
- Drag the `.md` and its `.ots` onto <https://opentimestamps.org>.
- Or `pip install opentimestamps-client` then `ots verify prereg/NN-name.md.ots`
  (`ots --no-bitcoin verify …` without a local node).
- `sha256sum` of the file should match the register and the git tag message.
- Windows: use `code/ots.sh` in place of bare `ots` — it works around the
  client's OpenSSL DLL bug.

### What counts as "touching the data"
- **OK before freezing:** downloading volumes, OCRing pages, parsing tables,
  scoring them against the printed row and column totals, recovering
  denominators, checking which cities and years exist.
- **Not OK before freezing:** computing age-specific excess mortality, or
  looking at plots of it, in the sample the preregistration covers.
- **Already seen, and declared:** London 1884–1896 (Hanlon) in full, including
  age-specific excess by wave. London is the proof of concept and is excluded
  from every confirmatory test. Switzerland's *published aggregate* figures are
  also seen, but its age-stratified weekly series has not been analysed.

## Register

| ID | Name | Tag | Commit | SHA-256 of file | Frozen (UTC) |
|---|---|---|---|---|---|
| 01 | age-shift-across-waves | `prereg-age-shift-across-waves-v1` | see tag | `28c9ba710ea263fee880a71885688a1ee7cecd2586778dd078355cbdbf79f770` | 2026-12-18T17:36:34Z |
| 02 | infant-gap-first-wave | `prereg-infant-gap-first-wave-v1` | `7e4e1d0e29` | `8b388f5cd943b6c8e224e1c6f88b90ccd7650a526c1ec56efbb21b169a0370d6` | 2026-12-28T18:12:59Z |
| 03 | norway | `prereg-norway-v1` | `902efe802e` | `b1b22236fd9a589e30a9802e38a98dbeca1c73fbab5702d123ce22ed8fe6b6d1` | 2026-12-28T18:55:04Z |
| 04 | yearly-ages | `prereg-yearly-ages-v1` | `bc96420321` | `200f9372b2814c1d3e1ff51c65f13aa91d8ac32a823be5c086c5f44ddf5f691a` | 2026-12-28T19:33:21Z |
| 05 | victoria | `prereg-victoria-v1` | `547737dfcb` | `5dc55c8a1938d15b1b212b9985aa4d9156d6cf0ab75d261cd2f7403a79362833` | 2026-12-28T20:07:13Z |
| 06 | new-york | `prereg-new-york-v1` | `9177a39333` | `983204d85755185b11e9c4fcb49dabbce08dbcddbdb0590d3939b561c13f20e6` | 2026-12-29T00:31:08Z |

Before the repository went public, private planning and account files were removed from its history. That
changed the commit IDs. Commit dates, tags, the file hash above and the timestamp proof are unchanged.
