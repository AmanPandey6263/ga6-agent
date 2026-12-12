import subprocess, time
from playwright.sync_api import sync_playwright

URL = "https://exam.sanand.workers.dev/tds-2026-09-ga6"
end = time.time() + 330 * 60

with sync_playwright() as p:
    b = p.chromium.launch()
    page = b.new_context(storage_state="state.json").new_page()
    page.goto(URL)
    page.get_by_text("Best of luck").wait_for(timeout=60000)
    while time.time() < end:
        time.sleep(30)
        text = page.inner_text("body")
        if "You are logged in as" not in text or "The chart without a CSV" not in text:
            raise SystemExit("page not loaded or not logged in")
        if "No chart currently available" not in text:
            b.close()
            task = f"Open {URL}. You are already logged in. Go to question 2, 'The chart without a CSV'. Do what it asks, publish the files to a new public GitHub repo with gh, submit the link, click Check, then click Save. Be fast. If you see a sign in button, stop."
            subprocess.run(["opencode", "run", "-m", "google/gemini-3.8-flash", task], check=True)
            break