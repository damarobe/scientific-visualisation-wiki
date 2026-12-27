# Delivered edition

- Processed 338 pages in eight lecture PDFs. Every slide has an optimized visual reference, a stable anchor and a transcription panel. 117 transcriptions use OCR. Native text is retained alongside OCR when available. Inventory JSON files store the original filename, SHA-256 digest and page data.
- Regenerated teaching pages from source metadata. Ran the strict MkDocs build and validated local links, fragment identifiers and image paths across 35 content pages. Checked 53 graph nodes, 189 relationships and all slide references. Node syntax check passed for the custom browser code.
- Served the build under /scientific-visualisation-wiki/ and exercised it in Chromium. Tested eight playback components, retries and correct answers for all 24 assessments, browser-local completion counts, concept navigation, the 3D canvas, the 2D fallback with WebGL disabled, Mermaid rendering, MathJax rendering and execution of the bundled Python exercise. Tested the navigation drawer and a tutorial page at a 390 px viewport.
- The validation scripts are supplied in scripts/ and tests/. Browser tests use Playwright with the CHROMIUM executable path and BASE_URL of the running site. Windows commands in README are provided for local setup; browser tests ran on Linux.
- The strict build validates the site locally. GitHub account settings, live publication, physical-device behaviour and every external reading link were outside the local test. OCR was not proofread line by line. Low-text and image-heavy slides should be checked against the supplied PDFs, particularly dense mathematical notation. The two dates flagged in the source inventory require lecturer confirmation.

## Integrated teaching tutorials

The updated strict build and link validation cover 65 content pages, 68 graph nodes and 227 relationships. Chromium opened all 15 embedded tutorials under the GitHub Pages project path and exercised one interactive control in each. No page exception was reported during those checks. Each supplied HTML file matched its deployed copy byte for byte.

## Course films

The strict build and internal link checks passed across 105 content pages, with 88 graph nodes and 267 typed relationships. Chromium opened each of the 20 film pages under the repository base path, clicked its embedded start control, and captured two different canvas frames after playback started. The test recorded no browser page exceptions. All 20 deployed film files matched the supplied HTML byte for byte. Audio output and full-duration playback were not tested.
