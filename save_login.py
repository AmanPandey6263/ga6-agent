from playwright.sync_api import sync_playwright

URL = "https://exam.sanand.workers.dev/tds-2026-09-ga6"

with sync_playwright() as p:
    b = p.chromium.launch(headless=False, channel="chrome",
                          args=["--disable-blink-features=AutomationControlled"],
                          ignore_default_args=["--enable-automation"])
    c = b.new_context()
    c.new_page().goto(URL)
    input("log in, then press enter")
    c.storage_state(path="state.json", indexed_db=True)