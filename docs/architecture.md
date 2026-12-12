# Architecture

CustomGraph is a static browser application. It has no server-side component and does not require a build system.

## Data flow

1. The editor reads the user's text, palette, and cell-size settings.
2. `renderer.js` converts supported characters into a seven-row pixel matrix.
3. `app.js` updates the preview and passes the matrix to the export functions.
4. SVG export serializes the matrix into vector rectangles. PNG export rasterizes that SVG in a browser canvas.

## Modules

- `index.html`: accessible page structure and editor controls.
- `assets/css/style.css`: responsive layout, theme tokens, and graph presentation.
- `assets/js/renderer.js`: character patterns, matrix generation, preview rendering, and SVG serialization.
- `assets/js/app.js`: UI state, input handling, and file downloads.

## Boundaries

- No GitHub API integration or authentication.
- No Git commands, commit generation, or contribution-history manipulation.
- No external runtime dependencies.
- All artwork generation happens locally in the browser.
