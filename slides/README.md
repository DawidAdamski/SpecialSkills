# Slides

`deck.md` is a [Marp](https://marp.app/) deck: for every skill, what it is based on, why it makes a good skill, and an example with its result.

Published version: https://dawidadamski.github.io/SpecialSkills/ (built by `.github/workflows/slides.yml` on every change under `slides/`).

## Build locally

```bash
# HTML (what GitHub Pages serves)
npx @marp-team/marp-cli@4 --html slides/deck.md -o slides/index.html

# PDF or PNG images (need Chrome or Chromium)
npx @marp-team/marp-cli@4 --html --pdf slides/deck.md -o slides/deck.pdf
npx @marp-team/marp-cli@4 --html --images png slides/deck.md -o slides/png/slide.png

# live preview while editing
npx @marp-team/marp-cli@4 --html --preview slides/deck.md
```

The theme is defined in the `style:` block of the front matter. `--html` is required because the slides use small HTML blocks for two-column layouts and tags.
