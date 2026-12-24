# Computer Vision & Perceptive AI portfolio

Assignment landing page for Hoàng Như Thanh, Vietnamese-German University.

## Edit and publish

- Edit `site.json` to update assignment descriptions and resource links. Each `links` object accepts `results`, `pdf`, `code`, and `video` URLs. Use HTTPS or relative paths (relative to the landing page).
- Run `python build.py` to generate the landing page and initial assignment scaffolds in `docs/`.
- The generator rebuilds the landing page but preserves existing assignment pages. Write your actual results directly in `docs/i1/index.html`, etc. Remove an assignment page only if you want the generator to recreate its scaffold.
- Edit `docs/style.css` to change the design. The Manrope font is self-hosted under `docs/fonts/` with its OFL license. No frontend framework or build dependencies are required.
- Upload actual report PDFs under `docs/reports/` and add their paths to the landing page. Add the real assignment repository and YouTube URLs as they become available.
- Change each assignment's “Not submitted” status in `docs/index.html` when appropriate.
- GitHub Pages serves the `docs/` folder from `main`.

## Local preview

```sh
python -m http.server 3000 --directory docs --bind 0.0.0.0
```

## Submission checklist

Individual deadlines are 23:59 Vietnam time (UTC+7): I1 7 January 2027 (4%), I2 28 January 2027 (7%), I3 18 February 2027 (6%), I4 25 February 2027 (3%). The group project follows its separate brief.

Every final entry needs four working links: GitHub Pages results, a short PDF, reproducible code, and an approximately ten-minute YouTube video. The PDF needs clickable links to results, code, and video. Results and PDF need an accurate AI Disclosure Statement. I4's code repository must include exported point clouds. All graded content is in English.

Current result pages are explicitly marked as scaffolds. No measurements, experiments, assignment code, PDFs, or videos have been supplied or invented. The original course PDF is not republished.

## Profile and group members

Edit the four entries in `team` in `site.json` to set each member’s name and `landing_page` URL (an HTTPS GitHub Pages course site), then run `python build.py`. Empty entries display a placeholder. The current design intentionally has no profile picture. Existing assignment result pages are preserved.

## Vision Playground and theme

- `docs/playground.js` computes grayscale luminance and Gaussian-smoothed Sobel edges from `docs/assets/vision-sample.webp`. The still-life sample is AI-generated, contains no branding, and is illustrative; it is not a coursework result.
- Select Original, Grayscale, or Edges. Drag across the image or use the labelled range control (arrow keys, Home, End) to compare views. Reset returns to a half-original, half-edge view.
- Processing runs locally in Canvas, with no camera, uploads, analytics, or model service. The sample remains visible without JavaScript; processing controls stay disabled.
- `docs/theme.js` follows the system color preference until the visitor selects a theme. The Dark mode button saves that choice locally when browser storage is available. It also works on the assignment pages.
