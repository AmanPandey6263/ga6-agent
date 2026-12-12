from playwright.sync_api import sync_playwright

URL = "https://exam.sanand.workers.dev/tds-2026-09-ga6"

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_context(storage_state="state.json").new_page()
    page.goto(URL)
    page.wait_for_timeout(15000)
    page.screenshot(path="check.png", full_page=True)