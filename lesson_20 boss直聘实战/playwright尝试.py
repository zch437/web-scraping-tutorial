from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.zhipin.com/web/geek/jobs?query=&city=101310100&position=100101")
    page.wait_for_timeout(500000)