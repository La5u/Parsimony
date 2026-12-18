"""Render a page's chart as a 1200x630 link-preview card (needs Playwright with Chromium).

    python scripts/make-og-image.py site/index.html site/og-harnesses.png
    python scripts/make-og-image.py site/models.html site/og.png "model leaderboards"
"""
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

page_path, out = sys.argv[1:3]


def harness_card(page):
    # Reuse the site's default selections and matched estimates.
    page.add_script_tag(path=str(Path(__file__).resolve().parents[1] / 'parsimony/matched.cjs'))
    result = page.evaluate("""() => {
        const names = ['left', 'right'].map(id => document.getElementById('matched-' + id).value);
        const data = JSON.parse(document.getElementById('parsimony-data').textContent);
        return {names, ...matchedHarnesses(data, ...names)};
    }""")
    page.set_content(Path(__file__).with_name('harness-card.html').read_text())
    page.evaluate("""r => {
        document.querySelector('p').textContent =
            `${r.n} matched repairs across ${r.distinct} tasks and ${r.rows.length} model settings`;
        document.querySelectorAll('main span').forEach((label, i) => {
            const ratio = i ? r.y : r.x;
            const bar = label.nextElementSibling.firstChild;
            label.textContent = r.names[i];
            bar.style.width = ratio * 100 + '%';
            bar.textContent = ratio.toFixed(2) + '×';
            label.nextElementSibling.nextElementSibling.textContent =
                ((i ? r.solvedY : r.solvedX) * 100).toFixed(1) + '%';
        });
    }""", result)


def chart(page, subtitle):
    CSS = """
main { max-width: 780px !important; padding: 10px 0 0 !important; }
main > *:not(section[aria-labelledby="complexity"]) { display: none !important; }
section[aria-labelledby="complexity"] > *:not(#graph):not(#company-legend):not(#og-title) { display: none !important; }
#og-title { font-size: 26px; margin: 0 0 4px; }
#og-title span { font-weight: 400; color: #666; }
#company-legend { margin: 0 0 4px !important; gap: 3px 8px !important; font-size: 0.72rem !important; }
"""
    page.add_style_tag(content=CSS)
    page.evaluate("""s => { const h = document.createElement('h1'); h.id = 'og-title';
        h.innerHTML = '<b>Parsimony</b> <span>· ' + s + '</span>';
        document.querySelector('section[aria-labelledby="complexity"]').prepend(h);
        window.dispatchEvent(new Event('resize')); }""", subtitle)
    page.wait_for_timeout(500)


with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 630})
    page.goto(Path(page_path).resolve().as_uri())
    if page.locator('#matched').is_visible():
        harness_card(page)
    else:
        chart(page, sys.argv[3])
    page.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': 1200, 'height': 630})
    browser.close()
