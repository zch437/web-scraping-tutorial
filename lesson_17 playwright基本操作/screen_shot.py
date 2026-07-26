from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless= False)
    page = browser.new_page()
    page.goto("https://www.baidu.com")

    hot_search = page.locator("#s-hotsearch-wrapper")
    print(hot_search.bounding_box())
    page.screenshot(path="baidu.png", clip=hot_search.bounding_box())

    page.wait_for_timeout(500000)