# Scientific Visualisation · T120D102

An English doctoral-level course companion prepared from eight decks by Prof. Robertas Damaševičius, Kaunas University of Technology. Start at the homepage or use the slide editions to find the original visual evidence behind a chapter. The documentation site needs no server-side application.

## Preview on Windows 11

Extract the ZIP. Open PowerShell in the folder containing mkdocs.yml. Install Python 3.12 and Git if needed. The commands below use the virtual environment directly and require no PowerShell activation.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m mkdocs serve
```

Open http://127.0.0.1:8000/ and use Ctrl+C to stop the server. Use the sidebar or the mobile navigation button to open a chapter. Each experiment supports play, pause, replay, step and reset. Assessment progress uses browser-local storage and is specific to the browser and site origin.

## Publish to GitHub Pages

Create an **empty** repository named **scientific-visualisation-wiki** under **damarobe**. In Settings → Pages → Build and deployment choose **GitHub Actions**. Review the slide media and rights notes in LICENSE before making the site public. From the extracted project directory:

```powershell
git init -b main
git add .
git commit -m "Add Scientific Visualisation course wiki"
git remote add origin https://github.com/damarobe/scientific-visualisation-wiki.git
git push -u origin main
```

Check the Actions tab for the build and deploy jobs. The workflow also validates pull requests. After publication open https://damarobe.github.io/scientific-visualisation-wiki/. If you use another repository name, change site_url in mkdocs.yml and the remote URL. The workflow builds from the root of main.

## Maintenance

- Edit chapter explanations and terminology in metadata/course.txt, and worked cases in metadata/workshops.json. Run `python scripts/build_content.py` to regenerate the affected Markdown and graph records. Keep existing term IDs stable when renaming labels, or add an anchor alias for previous links.
- Edit the reusable experiment controls in docs/assets/labs.js. Each tutorial uses the same component as its chapter. The animation gallery points to its playback controls.
- For replacement PDFs, keep filenames starting with “Lecture N”. Install requirements-conversion.txt and optionally install Tesseract on PATH for OCR. Run `python scripts/convert_slides.py originals` from the repository root, followed by `python scripts/build_content.py`. The converter keys each cache by the PDF SHA-256, writes the completed inventory last, and can be rerun after interruption. Delete a lecture's inventory.json to force regeneration. Review OCR, slide ranges, teaching text and page references whenever a deck changes.
- For a new lecture, extend the course data, numerical checks, case studies, navigation and teaching component before the next build. Include a lecture in the concept index by defining its terms in course.txt.
- Run `python -m mkdocs build --strict` followed by `python scripts/validate_links.py` before committing. Local paths and fragment IDs are checked after rendering. See VALIDATION.md for the delivered edition.
- Original PDFs are bundled in originals/ and excluded from Git and Pages. For authorized redistribution, upload originals to a GitHub Release and add verified release links to the source inventory.

## Instructor-provided interactive tutorials

Open **Experiments → Teaching tutorials**, or use the tutorial links in each lecture and the concept encyclopedia. Every tutorial has an embedded view and a standalone link for projection or small screens. The 15 original HTML files are in `docs/assets/teaching/`. Replace a file there to update its content. Edit its lecture and concept associations in `scripts/integrate_tutorials.py`, then run `python scripts/build_content.py` and the strict build.

## Course films

Open **Experiments → Course films** or follow **Course films** on a lecture or workshop page. Each film has an embedded player and a standalone view for projection. Use the player's start button to begin. Several films use WebGL and sound, so check the classroom browser and audio output before teaching.

Original HTML bytes are stored in `docs/assets/films/` under URL-safe names. The manifest `metadata/films.json` records the supplied filename, lecture and related workshop. To add another film, update the manifest, add the file and its navigation entry, then regenerate the course and run the strict build.
