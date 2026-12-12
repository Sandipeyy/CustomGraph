# CustomGraph

Create contribution-style pixel artwork from text. Customize the palette, preview the result instantly, and export it as SVG or PNG.

**CustomGraph is an artwork generator. It does not create Git commits or modify GitHub contribution history.**

## Features

- Turn short text into a 7-row pixel pattern.
- Preview the design on a 53 × 7 contribution-style grid.
- Choose from four built-in colour palettes.
- Adjust the on-screen cell size.
- Export artwork as SVG or PNG.
- Works locally in your browser with no account, API key, backend, or external dependency.

## Run locally

Because the app uses JavaScript modules, open it through a local static web server rather than using a `file://` URL.

For example, with Python installed:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## Deploy with GitHub Pages

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select `main` and the `/ (root)` folder.
4. Save and wait for the Pages deployment to finish.

The site uses only static files, so no build step is needed.

## Project structure

```text
CustomGraph/
├── assets/
│   ├── css/style.css
│   └── js/
│       ├── app.js
│       └── renderer.js
├── docs/
│   └── architecture.md
├── index.html
├── LICENSE
└── README.md
```

## Privacy

Text and settings are processed in the browser. CustomGraph does not send designs to a server or request GitHub credentials.

## License

Released under the MIT License. See [LICENSE](LICENSE).
