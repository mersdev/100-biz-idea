---
name: baozi-fitcheck
description: Inspect local ASCII or binary STL files, compare their physical bounding dimensions against supplied millimetre requirements using explicitly confirmed source units, and report mismatches before quoting or printing. Use for mixed inch/mm STL deliveries, dimensional batch preflight, or customer STL file size verification—not mesh repair or machine instructions.
metadata:
  version: "1.0.0"
  paired-web-app: "https://mersdev.github.io/100-biz-idea/tools/T001-fitcheck/"
---

# Baozi FitCheck

**Requirements:** Terminal-enabled agent with Python 3.9+; standard library only, no network, account, GUI or third-party package required.

Return a trustworthy dimension review for the customer's actual STL files. The companion [browser app](https://mersdev.github.io/100-biz-idea/tools/T001-fitcheck/) performs the same single-purpose check; use the local CLI here instead when the agent has authorized access to the files.

## Decision rules

- STL does not encode reliable units. Report raw extents and possible mm/cm/inch dimensions; never infer a source unit from file size or a filename. If the user didn't specify the source units, leave them unconfirmed.
- Expected dimensions must come from the user or their authorized drawing/order. Do not invent tolerances or assign an unconfirmed orientation. The bounds are axis-aligned in file XYZ; they do not prove part fit or printability.
- Keep every original unchanged. Read only explicitly supplied or authorized files; do not resize, repair, upload, send, or generate toolpaths.
- An error, missing target, or unknown unit is a finding, not a pass. Flag unreadable files and continue with the remaining supplied files.

## Workflow

1. Gather the STL path(s), any explicitly confirmed units (mm, cm, in), per-file expected XYZ dimensions in mm, and optional tolerance (default 0.1 mm; clearly state this default). If the paths exist but other inputs are absent, perform the raw inspection first and only ask for the missing values needed for a pass/fail comparison.
2. Run `python3 scripts/inspect_stl.py FILE [FILE ...]` from the skill directory. This prints a structured JSON record for each file, including raw extents and candidate unit interpretations. For files with the same explicitly confirmed unit and target dimensions, use:
   ```sh
   python3 scripts/inspect_stl.py --unit in --expected-mm 50.8 50.8 25.4 --tolerance-mm 0.1 part.stl
   ```
   For differing units or targets, run the script separately per file; do not apply one customer's values to the rest of a batch.
3. Summarize: filename, detected format, triangle count, raw XYZ extents, source unit, expected vs converted dimensions, differences and verdict. A match requires all three absolute differences within the stated tolerance. Include errors and unresolved details even if other files match.
4. Verify that results cover exactly the supplied files and that an unconfirmed unit cannot yield "Within tolerance." Supply a brief report, or write a separate new report file if requested. Do not claim machine compatibility, shape integrity, rotated fit, or manufacturing approval.

## Examples

- "Inspect these two STLs, I'm not sure if they are inches or mm." → show candidate interpretations separately and ask which source unit is confirmed; no pass/fail.
- "Check this part exported in inches, target 50.8 × 50.8 × 25.4 mm." → execute explicit conversion and compare each axis.
- "One file is malformed." → report the parser error for that file, continue other checks.

The implementation intentionally supports standard ASCII/binary STL only, up to 12 files and 15 MiB each. For the paired app's actual public fixture tests and limitations see [FitCheck evidence](https://github.com/mersdev/100-biz-idea/blob/main/tools/T001-fitcheck/README.md).
