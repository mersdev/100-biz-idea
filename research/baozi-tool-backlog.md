# Baozi — 100 niche micro-tool research backlog

As of 3 Jan 2027 MYT: 100 candidates, 5 with individually sourced public pain signals, 1 live tested prototype, 0 independent tester validations, 0 verified sales. These are not 100 proven markets. Each corpus is a lead; validate individual file licensing, current competitor capability, actual recurring pain and buyer willingness before launch. Working hypothesis: a small specialist can deliver RM1,000/month recurring profit from 10 retained users if net monthly contribution is RM100 each. No public price or payment until validated.

**First live tool:** [T001 FitCheck](https://mersdev.github.io/100-biz-idea/tools/T001-fitcheck/) — browser-local STL size preflight; tested two actual public files, 3 offline Chromium viewport widths. [Evidence and limits](../tools/T001-fitcheck/README.md).

**Selection:** 16:00 MYT, five distinct tools/day, single outcome, standalone, no external service, account, dependency or paid API. Not all candidates are ready; use a corpus to test functionality, not as proof of demand. No protected-media retrieval.

## PDF/document production

Technical starting point: [library/standard](https://github.com/Hopding/pdf-lib) · [public test corpus lead](https://github.com/mozilla/pdf.js/tree/master/test/pdfs)

- **C001 — Bid desk:** Choose a strict upload cap; retain text/vector pages and search best achievable scan quality without silently overcompressing. **Pain signal:** [1](https://github.com/Stirling-Tools/Stirling-PDF/issues/4428) [2](https://github.com/Stirling-Tools/Stirling-PDF/issues/4442)
- **C002 — Legal secretaries:** List pages with hidden searchable text beneath opaque annotations; flag for review, never certify redaction.
- **C003 — Architecture document controllers:** Split drawing sets into per-sheet PDFs using selectable page labels, show missing/duplicate sequence before export.
- **C004 — Translation vendors:** Find pages with no extractable text before OCR handoff; output just those pages and page mapping.
- **C005 — Insurance admin:** Detect pages with clipped content outside print crop box, show before/after margin adjustment.
- **C006 — Training providers:** Turn stacks of portrait/landscape attendee-document scans into A4 packs with uniform margins and original order.
- **C007 — Copy shops:** Extract only pages with colour content vs grayscale; quote and export separate bundles without assuming printer tariffs.
- **C008 — Records clerks:** Build a page-to-file index for merged PDF bundle; bookmark original files and generate contents page.
- **C009 — Tender submission teams:** Check PDFs for page-size mismatch, encryption, empty fields, missing attachments and size limit; read-only report.
- **C010 — Exam print coordinators:** Odd-page blank inserts for duplex booklets; show every front/back page pair before export.

## Print and labels

Technical starting point: [library/standard](https://github.com/Hopding/pdf-lib) · [public test corpus lead](https://github.com/zxing/zxing/tree/master/core/src/test/resources/blackbox)

- **C011 — Small fulfilment houses:** Crop multi-carrier A4 waybills to exact thermal label size with saved crop profiles and barcode-read check.
- **C012 — Warehouse dispatch:** Highlight PDF labels with unreadable barcode after low-resolution export; list affected pages only.
- **C013 — Tag printers:** Batch compare label physical dimensions with requested stock width, no printer integration.
- **C014 — Event badge printers:** Generate sequential numbered badges from a local roster; warn duplicate seat/name labels.
- **C015 — Retail shelf-label contractors:** Render barcode label sheets from SKU file with missing code and check-digit report.
- **C016 — Signage shops:** Calculate print DPI from image pixels and selected physical panel size; batch flag low-res artwork.
- **C017 — Packaging proof desks:** Find small page-to-page logo placement shifts in proof images using a marked anchor.
- **C018 — Sticker sheet finishers:** Show actual cut sticker count per sheet with trim margins and rotation options, no machine control.
- **C019 — Book repair/bindery shops:** Impose spine-width and cover art mock-up, flag supplied PDF dimension differences.
- **C020 — Photocopy counters:** Split two-up ID/document scans into validated cropped pages with manually confirmed crop guides.

## Media localization

Technical starting point: [library/standard](https://github.com/w3c/webvtt.js) · [public test corpus lead](https://github.com/SHARProduction/subtitle-delivery-checker)

- **C021 — Subtitle localization agencies:** Repair only short SRT cue collisions with preview and minimum duration; never combine dialogue. **Pain signal:** [1](https://github.com/SubtitleEdit/subtitleedit/issues/7560) [2](https://github.com/SubtitleEdit/subtitleedit/issues/15357)
- **C022 — Bilingual course producers:** Compare Mandarin/English subtitle cue timings and mark unmatched ranges side-by-side.
- **C023 — Caption quality contractors:** Count reading-speed violations using client-set thresholds; separate CJK character rules.
- **C024 — Podcast caption editors:** Remove genuinely identical duplicated subtitle cues without merging different speakers.
- **C025 — Translation coordinators:** Lock original timecodes; map revised text file back by exact cue number and reject missing rows.
- **C026 — Screening festival teams:** Check package subtitle names and language codes against an editable delivery manifest.
- **C027 — Training-video editors:** Shift only captions after a selected cut point; show exact changes before saving.
- **C028 — Accessibility reviewers:** Flag long quiet gaps against user-selected cue threshold, but do not claim an audio transcript is missing.
- **C029 — Bilingual Reels producers:** Convert SRT timestamps into a clean printable shot/list cue sheet preserving original sequence.
- **C030 — Audio transcribers:** Mark text containing unclosed formatting tags and download corrected cue file after review.

## CAD/print-preflight

Technical starting point: [library/standard](https://github.com/gdsestimating/dxf-parser) · [public test corpus lead](https://github.com/mozman/ezdxf)

- **C031 — Laser sign shops:** Find exact duplicate/reversed straight DXF cut lines; highlight copies and report extra length; no toolpath generation. **Pain signal:** [1](https://github.com/MG-Jonathan/DXF-Doubles-Remover) [2](https://github.com/LightBurnSoftware/Documentation/blob/master/MenuCommands.md)
- **C032 — 3D print service bureaus:** Batch compare STL numeric bounding boxes under inch/mm interpretations and flag mismatching customer-target dimensions. **Pain signal:** [1](https://github.com/Ultimaker/Cura/issues/5253) [2](https://github.com/bambulab/BambuStudio/issues/13280) · [Live prototype](https://mersdev.github.io/100-biz-idea/tools/T001-fitcheck/)
- **C033 — Model prototyping shops:** List meshes with zero-size axes or degenerate triangles, review only.
- **C034 — Architectural modelmakers:** Check DXF sheet extents versus requested board dimensions; permit user-specified scale.
- **C035 — Vinyl plotter shops:** Flag unsupported SVG object types and disconnected open outline endpoints before customer approval.
- **C036 — Laser-cut acrylic quote desks:** Compute approximate line length by layer for cost estimates; report unsupported curves separately.
- **C037 — CNC signage estimators:** Separate parts by layer and summarize shape counts; no toolpath or operation optimization.
- **C038 — Packaging dieline studios:** Compare named layer counts between two revisions and highlight changes, no automated manufacturing instructions.
- **C039 — Maker-space managers:** Read STL header/triangles and batch report dimension outliers in requested print queue.
- **C040 — Display fabrication desks:** Create a single local thumbnail/contact sheet and dimensions for multiple neutral 3D model files.

## Image evidence and preflight

Technical starting point: [library/standard](https://developer.mozilla.org/en-US/docs/Web/API/Canvas_API) · [public test corpus lead](https://github.com/recurser/exif-orientation-examples)

- **C041 — Product photography agencies:** Bake EXIF orientation into JPEGs, preview all eight transforms and strip stale metadata, batch export. **Pain signal:** [1](https://github.com/catdad-experiments/heic-convert/issues/23) [2](https://github.com/GoogleChromeLabs/squoosh/issues/299)
- **C042 — Property inspection photographers:** Generate sorted, timestamped image contact sheets; flag missing capture dates without claiming chronology.
- **C043 — Auto detailing galleries:** Pair before/after photo files by user-selected ID and warn unmatched partners.
- **C044 — Document scanning bureaus:** Flag near-empty scan images and inconsistent page aspect ratios; user confirms deletion.
- **C045 — Catalog photographers:** Batch pad product photos to requested marketplace aspect ratio with exact safe margins.
- **C046 — Insurance photo collectors:** Export sanitized copies stripping embedded EXIF location, verify metadata removal in output.
- **C047 — Yearbook studios:** Find file names differing only after Unicode normalization; preview collision-safe renames.
- **C048 — Screen-print color separations desk:** Count distinct colors in non-antialiased logo PNGs and flag unexpected extra palette colors.
- **C049 — Photo proof delivery studios:** Generate watermarked proof contact sheets from local images with filename beneath each; original unmodified.
- **C050 — Graphic-design QA:** Visualize alpha edges over light/dark backgrounds and flag unexpected opaque square pixels.

## Spreadsheet and local data intake

Technical starting point: [library/standard](https://github.com/mholt/PapaParse) · [public test corpus lead](https://github.com/max-mapper/csv-spectrum)

- **C051 — ERP migration clerks:** Compare delimiter/quoted-newline parsing and preview columns before export; no spreadsheet coercion.
- **C052 — Inventory master-data teams:** Preserve leading zero product identifiers across CSV conversion and list damaged rows.
- **C053 — Lab sample coordinators:** Check sample IDs repeated under different batches and generate exception worksheet.
- **C054 — Uniform-order admin:** Group local order sizes by department and flag unknown size codes; output packing sheet.
- **C055 — wholesale invoice clerks:** Find cases where decimal comma vs dot changes amount parsing; require chosen locale.
- **C056 — Payroll export support:** Inspect date columns for ambiguous day/month and mixed formats; never infer a payroll amount.
- **C057 — Research staff:** Join two local datasets by confirmed key; flag one-to-many expansion and unmatched IDs.
- **C058 — Bookkeepers:** Compare header schemas and report renamed/missing/extra fields before monthly import.
- **C059 — QA clerks:** Check unit columns for mixed mm/cm/m and require explicit conversion per row.
- **C060 — Procurement data staff:** Detect duplicated supplier catalogue rows where codes match but descriptions conflict.

## Delivery packages and archives

Technical starting point: [library/standard](https://github.com/Stuk/jszip) · [public test corpus lead](https://github.com/Stuk/jszip/tree/main/test)

- **C061 — Document control:** List ZIP contents and nested unexpected files before opening; no execution, no dangerous extraction.
- **C062 — E-learning course packagers:** Compare chapter folders against local manifest and report missing assets.
- **C063 — Design handoff studios:** Audit duplicate filenames across delivery folders and create collision-safe renamed copy.
- **C064 — Printing subcontractors:** Check artwork folder for missing linked image filenames without uploading anything.
- **C065 — Localization project managers:** Compare expected locale-folder file sets and report missing translation files.
- **C066 — Legal document production:** Hash local bundle files into a printable delivery checksum manifest; no claim of authenticity.
- **C067 — Web agency handoff:** Find absolute filesystem paths in exported HTML bundle and report broken local asset links.
- **C068 — Research reproducibility assistant:** Create an inventory of submitted ZIP data files with extension, size, checksum and duplicate report.
- **C069 — Freelance designers:** Batch remove user-selected temporary files from a copy of ZIP after full preview.
- **C070 — Administrative filing service:** Standardize date-prefix filenames using explicit date parsing and preview every rename.

## Mapping and spatial file cleanup

Technical starting point: [library/standard](https://github.com/Turfjs/turf) · [public test corpus lead](https://github.com/opengeospatial/ogc-feat-geo-json)

- **C071 — Land survey data clerks:** Detect invalid or swapped latitude/longitude ranges; never auto-swap ambiguous coordinates.
- **C072 — Small delivery route planners:** Compare GPS track length and unusually large jumps; not route optimization.
- **C073 — Facility asset inventory:** De-duplicate points within configurable distance and show conflicting IDs for review.
- **C074 — GIS contractors:** Inspect missing polygon closures and winding orientation; output report, not cadastral certification.
- **C075 — Environmental field researchers:** Extract coordinates from local GeoJSON and separate records missing properties.
- **C076 — Estate operations:** Summarize counts of imported asset points by uploaded polygon; flag boundary ambiguities.
- **C077 — Adventure tour operators:** Convert GPX route into simplified printable waypoint cards from local input.
- **C078 — Property photo surveys:** Pair user-provided waypoint IDs and photo filenames, highlight gaps; no live maps or external API.
- **C079 — Field sampling teams:** Compare two survey-day point sets and highlight missing/repeated sites on local SVG map.
- **C080 — GIS delivery QA:** Check all GeoJSON feature types and null geometry, download an error report before handoff.

## Technical file QA

Technical starting point: [library/standard](https://github.com/json-schema-org/JSON-Schema-Test-Suite) · [public test corpus lead](https://github.com/json-schema-org/JSON-Schema-Test-Suite/tree/main/tests)

- **C081 — API test engineers:** Compare a sample JSON payload with a supplied schema; highlight exact missing path and types.
- **C082 — Data contract maintainers:** Diff two schemas for added required fields and changed types, flag review rather than declaring compatibility.
- **C083 — Configuration reviewers:** Show duplicate keys in raw JSON before parser loses one, then export line-level report.
- **C084 — Localization engineers:** Compare language JSON files for missing and additional translation keys; preserve order.
- **C085 — Release packagers:** Check ZIP manifest version and artifact names for mismatched versions, no package publishing.
- **C086 — QA automation teams:** Compare JSON test snapshots ignoring user-selected volatile fields; show meaningful differences.
- **C087 — Backend support:** Extract chosen timestamp/id/error-code from local structured log rows into chronological review; redact selected fields.
- **C088 — Frontend support:** Compare two local HAR files for response status and timing (no tokens or headers shown by default).
- **C089 — Test dataset maintainers:** Flag repeated identifiers and conflicting expected outputs in a local JSONL dataset.
- **C090 — Translation engineers:** Detect placeholder mismatches such as {name} or %s between source and translated strings.

## Audio, video and presentation assets

Technical starting point: [library/standard](https://github.com/ffmpegwasm/ffmpeg.wasm) · [public test corpus lead](https://github.com/ffmpegwasm/ffmpeg.wasm)

- **C091 — Voiceover editors:** Measure leading/trailing silence in local WAV and preview trim; preserve original and all speech.
- **C092 — Audio book QA:** Flag file durations outside client-defined ranges for chapter delivery, no protected media retrieval.
- **C093 — Training course publishers:** Extract a contact sheet of selected video frames for course review from authorized footage.
- **C094 — Video editors:** Find videos in a mixed delivery folder with wrong resolution/aspect ratio metadata; no reencoding required.
- **C095 — Interview transcription admins:** Divide self-recorded long WAV at manual markers with exact second offsets; no cloud transcription.
- **C096 — Animation exporters:** Identify variable video orientation metadata and produce a review sheet for inconsistent exports.
- **C097 — Voice-over studios:** Batch check supplied WAV sample rate/bit depth/channel count against client specification.
- **C098 — Subtitle translators:** Produce a printable time-coded dialogue-only cue list from user-owned SRT (preserve all text).
- **C099 — Podcast agencies:** Create a waveform overview from authorized audio and show potential long silences for review.
- **C100 — Screen-recording tutors:** Produce a size-limited short clip of provided recording with preview; verify exact output byte size or fail honestly.

Candidate and evidence state: [machine-readable ledger](../data/baozi-tools.json).
