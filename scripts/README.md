# TU Delft Quarto slide template

TU Delft house style (from the official Keynote template) for Quarto/reveal.js slides,
packaged as a Quarto extension: `format: tudelft-revealjs`.

## Start a new talk
```bash
./new-talk.sh ~/Documents/Presentations/my-talk
cd ~/Documents/Presentations/my-talk
quarto preview my-talk.qmd     # live preview while editing
quarto render my-talk.qmd      # writes my-talk.html
```
Put figures and movies in `media/` of the talk folder.

## What is in the extension (`_extensions/tudelft/`)
- `_extension.yml`: format settings (1600x900, slide numbers, logo, MathJax, ...)
- `tudelft.scss`: style: cyan bar (#00A6D6, 17.3% wide), white logo, cyan titles and bullets,
  Helvetica/Arial, `.callout-tud` box and `.hl` highlight class
- `tudelft.html`: hides the slide number on the title slide
- `mathjax-fallback.html`: MathJax loading order (MathJax itself is not included):
  1. `node_modules/` in the talk folder (`npm install mathjax@3`)
  2. global npm install (`npm install -g mathjax@3`): /usr/local/lib/node_modules,
     /usr/lib/node_modules, /opt/homebrew/lib/node_modules (check yours with `npm root -g`)
  3. the internet (jsdelivr CDN)
- `logo-white.svg`, `logo-black.svg`: logos extracted from the Keynote template

Any setting can be overridden per talk:
```yaml
format:
  tudelft-revealjs:
    slide-number: false
```

## PDF
```bash
npx decktape reveal --size 1600x900 my-talk.html my-talk.pdf
```
The warning "Cannot read properties of undefined (reading 'Config')" is harmless.
The PDF is self-contained (formulas are baked in).

## Changing the style everywhere
Edit `_extensions/tudelft/` here. Existing talks keep their own copy of `_extensions/`;
copy the updated folder into a talk to update it.
