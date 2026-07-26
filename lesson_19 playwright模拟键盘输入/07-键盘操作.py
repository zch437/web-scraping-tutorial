# 第一个playwright案例
from playwright.sync_api import sync_playwright, FloatRect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_viewport_size({"width": 1300, "height": 800})
    page.goto("https://www.baidu.com")
    page.wait_for_timeout(1000)

    # 键盘操作
    # 直接输入input内容
    page.keyboard.type("abcd") # 掌握这个就可以了

    page.wait_for_timeout(1000)
    # 按键输入input内容
    page.keyboard.press("x")
    page.keyboard.press("y")
    page.keyboard.press("z")
    page.wait_for_timeout(1000)
    page.keyboard.down("f")
    page.wait_for_timeout(1000)
    page.keyboard.up("f")
    # page.keyboard.down("Enter")
    # page.keyboard.up("Enter")
    page.keyboard.press("Enter")






    page.wait_for_timeout(50000) # 毫秒