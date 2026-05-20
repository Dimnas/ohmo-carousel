# OHMO.AI Carousel Design System

Instagram carousel posts for AI news — designed through 9 iterations with the [Impeccable](https://github.com/pbakaus/impeccable) anti-slop framework.

**Slop score: ~15-20** (down from ~80 in v1). Every design decision is documented and defensible.

---

## What this is

A dark, cinematic, scroll-stopping carousel template for AI news. Built for accounts that want editorial quality without the AI-generated-template look.

**Key principle:** Design is the product. Each carousel is a mini editorial piece.

---

## The 9-iteration journey

| Version | What changed | Slop score |
|---|---|---|
| v1 | Basic Bebas Neue, top-left watermark, "NEWS" tag | ~80 |
| v2 | Watermark moved bottom-right, deeper gradient | ~70 |
| v3 | 124px Bebas, no tags, abstract background | ~65 |
| v4 | OKLCH colors, real Unsplash images | ~55 |
| v5 | Pure abstract background (no images) | ~60 |
| v6 | Frame border + corner brackets, kicker + sub hierarchy, amber accent | ~38 |
| v7 | Sentence case, warmer accent, visible grain | ~30 |
| v8 | League Spartan font, no frame, vertical watermark | ~20-30 |
| **v9** | **Final polish: readable watermark, deeper gradient, all checks clean** | **~15-20** |

---

## Anti-pattern scorecard (Impeccable rules)

| Check | v9 |
|---|---|
| No gradient text (`background-clip: text`) | ✅ PASS |
| No purple/blue neon slop | ✅ PASS |
| No cards nested in cards | ✅ PASS |
| No side-stripe border accent | ✅ PASS |
| Font NOT Inter/Fraunces/DM Sans/IBM Plex | ✅ PASS (League Spartan) |
| No rounded-square icon tiles above headings | ✅ PASS |
| No repeated tiny uppercase tracked labels | ✅ PASS |
| Has a clear POV/design lane | ✅ PASS |

---

## Design system

### Color
- Strategy: **Restrained + one warm accent** (burnt amber at 5%)
- Background: `oklch(4% 0.006 270)` — near-black, cool-tinted
- Text: `oklch(97% 0.003 270)` — warm white
- Muted: `oklch(52% 0.01 270)` — dim for subtext/watermark

### Typography
- **Headline**: League Spartan 800, 102px, line-height 0.94, letter-spacing -0.03em
- **Sub**: League Spartan 400, 17px, line-height 1.5
- **Watermark**: League Spartan 400, 11px, letter-spacing 0.18em
- Sentence case for headlines. No all-caps body.

### Layout
- Full-bleed image with cinematic gradient overlay
- Bottom-heavy: text anchored low
- Inset watermark bottom-left, indicator top-right
- No cards. No borders. No side-stripes.

### Imagery
- Real photographs, not AI-generated
- Filter: `contrast(1.03) saturate(0.65) brightness(0.78)`
- Must relate to the story (literal or lateral)

### Grain
- SVG fractal noise overlay at 0.12 opacity
- `mix-blend-mode: overlay`
- Visible but subtle — survives Instagram compression

---

## Usage

### Render from JSON

```bash
pip install playwright
python -m playwright install chromium

python scripts/render.py slides.json ./output
```

`slides.json` format:
```json
[
  {"n": 1, "img": "https://images.unsplash.com/...", "lines": ["Headline line 1", "line 2", "line 3"], "sub": "One-sentence sub"},
  ...
]
```

### Customize

Edit `templates/carousel.html` — change the font import in `<style>`, adjust the `--bg` and `--text` OKLCH values, or modify the gradient height.

---

## Files

| File | Purpose |
|---|---|
| `templates/carousel.html` | The v9 template with placeholder variables |
| `scripts/render.py` | Playwright renderer: JSON → 8 PNGs |
| `PRODUCT.md` | Brand context for Impeccable |
| `DESIGN.md` | Design system documentation |
| `renders/v9/` | Final 8-slide example output |

---

## Credits

- Design framework: [Impeccable](https://github.com/pbakaus/impeccable) by Paul Bakaus
- Font: [League Spartan](https://www.theleagueofmoveabletype.com/league-spartan) via Google Fonts
- Built by [Dimnas](https://github.com/Dimnas)
