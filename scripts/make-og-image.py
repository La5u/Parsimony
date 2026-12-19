"""Render a page's chart as a 1200x630 link-preview card (needs Playwright with Chromium).

    python scripts/make-og-image.py site/index.html site/og-harnesses.png "20 coding harnesses on DeepSWE"
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

page_path, out, subtitle = sys.argv[1:4]
CSS = """
main { max-width: 780px !important; padding: 10px 0 0 !important; }
main > *:not(section[aria-labelledby="complexity"]) { display: none !important; }
section[aria-labelledby="complexity"] > *:not(#graph):not(#company-legend):not(#og-title) { display: none !important; }
#og-title { font-size: 26px; margin: 0 0 4px; }
#og-title span { font-weight: 400; color: #666; }
#company-legend { margin: 0 0 4px !important; gap: 3px 8px !important; font-size: 0.72rem !important; }
"""
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 630})
    page.goto(Path(page_path).resolve().as_uri())
    page.add_style_tag(content=CSS)
    if page.locator("#graph svg.grouped").count():
        page.add_style_tag(content="""
            main { max-width: 904px !important; padding-top: 16px !important; }
            #company-legend { display: none !important; }
            #graph .point-label.hub-label { font-size: 14px; line-height: 16px; }
        """)
    page.evaluate("""s => { const h = document.createElement('h1'); h.id = 'og-title';
        h.innerHTML = '<b>Parsimony</b> <span>· ' + s + '</span>';
        document.querySelector('section[aria-labelledby="complexity"]').prepend(h);
        window.dispatchEvent(new Event('resize')); }""", subtitle)
    page.wait_for_timeout(500)
    page.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': 1200, 'height': 630})
    browser.close()
