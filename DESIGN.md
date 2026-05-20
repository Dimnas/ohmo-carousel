---
name: ohmo-carousel
description: Instagram carousel design system for AI news. Dark, cinematic, anti-slop.
---

# OHMO.AI Carousel Design System

## Philosophy
Scroll-stopping AI news carousels. Dark, cinematic, no AI-slop. Every slide must pass the Impeccable anti-pattern audit.

## Register
Brand (design IS the product — each carousel is a mini editorial piece).

## Color
- Strategy: **Restrained + one warm accent** (burnt amber at 5%)
- Background: `oklch(4% 0.006 270)` — near-black, cool-tinted
- Text: `oklch(97% 0.003 270)` — warm white
- Muted: `oklch(52% 0.01 270)` — dim for subtext/watermark
- No purple/blue neon. No gradients on text. No #000 or #fff.

## Typography
- **Headline**: League Spartan 800, 102px, line-height 0.94, letter-spacing -0.03em
- **Sub**: League Spartan 400, 17px, line-height 1.5
- **Watermark**: League Spartan 400, 11px, letter-spacing 0.18em
- **Indicator**: League Spartan 400, 11px, letter-spacing 0.08em
- Sentence case for headlines. No all-caps body. No Inter/Fraunces/DM Sans/IBM Plex.

## Layout
- Full-bleed image with cinematic gradient overlay
- Bottom-heavy composition: text anchored low
- Inset watermark bottom-left, indicator top-right
- No cards. No borders. No side-stripes.

## Imagery
- Real photographs, not AI-generated
- Filter: `contrast(1.03) saturate(0.65) brightness(0.78)`
- Must relate to the story (literal or lateral, never generic "tech" trope)

## Grain
- SVG fractal noise overlay at 0.12 opacity
- mix-blend-mode: overlay
- Visible but subtle — survives Instagram compression

## Anti-pattern scorecard
| Check | v9 |
|---|---|
| No gradient text | PASS |
| No purple/blue neon | PASS |
| No cards nested | PASS |
| No side-stripe border | PASS |
| Font NOT Inter/Fraunces/DM Sans/IBM Plex | PASS |
| No rounded-square icon tiles | PASS |
| No repeated tiny uppercase tracked labels | PASS |
| Has a clear POV | PASS |

## Slop score
~15-20 (lower is better). Down from ~80 in v1.
