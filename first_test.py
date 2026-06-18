from playwright.sync_api import sync_playwright


def open_google(headless: bool = True, wait_ms: int = 0) -> str:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.google.com")
        page.wait_for_load_state("domcontentloaded")

        if wait_ms:
            page.wait_for_timeout(wait_ms)

        title = page.title()
        browser.close()
        return title

def test_open_google():
    title = open_google(headless=True)
    assert "Google" in title

def main():
    title = open_google(headless=False, wait_ms=5000)
    print(f"Opened Google: {title}")

if __name__ == "__main__":
    main()