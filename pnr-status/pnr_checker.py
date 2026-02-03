from playwright.sync_api import sync_playwright
import sys

# Usage: python pnr.py <PNR_NUMBER>
try:
    pnr = sys.argv[1]
except IndexError:
    print("Error: Provide PNR number.")
    sys.exit(1)

def fetch_raw_pnr_data(pnr_number):
    with sync_playwright() as p:
        # Keep it visible (headless=False) so you can watch it work
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        url = f"https://www.confirmtkt.com/pnr-status/{pnr_number}"
        page.goto(url)

        try:
            # 1. Wait for a more specific indicator that the PNR status data has loaded
            # For example, waiting for text like "Booking Status" which appears in the results table
            page.wait_for_selector("text=Booking Status", timeout=25000) # Increased timeout

            # 2. Get the entire body's inner text AFTER the dynamic content should be loaded
            raw_text = page.locator("body").inner_text()
            print(raw_text)

        except Exception as e:
            print(f"Error fetching data or timeout: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    fetch_raw_pnr_data(pnr)