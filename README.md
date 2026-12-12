# Regain redesign: case study

A one-page, vertically scrolling case study for a redesign of Regain, a study-focus app. It covers the redesigned home screen, focus insights, the Start focus flow, the focus session screen and the home-screen widgets.

- **`index.html`**: the case study.
- **`prototype/`**: the interactive prototype of the home screen and focus flow.
- **`prototype/widgets.html`**: the home-screen widgets (the ring and the timeline).

All screens use sample data. These are plain static files with no build step.

## Run locally

```bash
python -m http.server 8000
```

Then open http://localhost:8000.

## Design system

`design-system/` holds the Regain tokens and UI component library.

- `tokens.css`: the source of truth. Primitive tokens (`--rg-green-300`) and the semantic tokens components use (`--rg-text-primary`).
- `tokens.json`: the same tokens in W3C Design Tokens format, generated with `python build-tokens.py`.
- `components.css`: `rg-` components built only from semantic tokens.
- `index.html`: the browsable library, with live components, code snippets and usage guidance.
