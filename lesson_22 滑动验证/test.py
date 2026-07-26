import re
import requests
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://www.geetest.com/adaptive-captcha")
    page.wait_for_timeout(1000)
    page.click(".tab-item-1")
    page.wait_for_timeout(1000)
    page.click(".geetest_btn_click")
    page.wait_for_timeout(2000)
    ele_img = page.locator(".geetest_bg")
    img_style = ele_img.get_attribute("style")
    ele_png = re.compile(r'url\("(.+?)"\)')
    img_url = ele_png.findall(img_style)[0]
    print(img_url)
    response = requests.get(img_url)
    with open("1.png", "wb") as f:
        f.write(response.content)
