
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.baidu.com/")
    page.set_viewport_size({"width" : 1920,"height" : 1080})
    page.wait_for_timeout(5000)

