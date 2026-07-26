
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://movie.douban.com/chart")
    max_height = page.evaluate("document.body.scrollHeight")
    top = 0
    while True:
        top += 20
        page.mouse.wheel(0,20)
        page.wait_for_timeout(20)
        if top > max_height:
            break

    page.wait_for_timeout(2000000)