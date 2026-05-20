#!/usr/bin/env python3
"""Render Instagram carousel slides from HTML template using Playwright."""

import json
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

# ── Config ──
WIDTH, HEIGHT = 1080, 1350
TEMPLATE = Path(__file__).parent.parent / "templates" / "carousel.html"


def render_slides(slides_data, output_dir="./output"):
    """Render a list of slides. Each slide dict needs: n, img, lines, sub."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    
    base = TEMPLATE.read_text()
    
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": WIDTH, "height": HEIGHT})
        
        for slide in slides_data:
            html = base
            html = html.replace('01 / 08', f'{slide["n"]:02d} / {len(slides_data):02d}')
            
            lines_html = '\n'.join(
                f'<span class="line">{line}</span>' for line in slide["lines"]
            )
            html = html.replace(
                '<span class="line">HEADLINE_LINE1</span>\n      <span class="line">HEADLINE_LINE2</span>\n      <span class="line">HEADLINE_LINE3</span>',
                lines_html
            )
            html = html.replace('IMG_PLACEHOLDER', slide["img"])
            html = html.replace('SUB_PLACEHOLDER', slide["sub"])
            
            tmp = f'/tmp/slide_render_{slide["n"]}.html'
            Path(tmp).write_text(html)
            
            page.goto(f'file://{tmp}')
            page.wait_for_timeout(1200)
            
            path = out / f'slide_{slide["n"]:02d}.png'
            page.screenshot(path=str(path), full_page=False)
            print(f'✓ {path}')
        
        browser.close()
    
    print(f'\nDone. {len(slides_data)} slides in {out}/')


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python render.py slides.json [output_dir]")
        print("  slides.json: [{n, img, lines: [], sub}]")
        sys.exit(1)
    
    slides = json.load(open(sys.argv[1]))
    out = sys.argv[2] if len(sys.argv) > 2 else "./output"
    render_slides(slides, out)
