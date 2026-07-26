from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.zhipin.com/haikou/?seoRefer=index")
    page.wait_for_timeout(5000000)
    