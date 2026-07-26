# 第一个playwright案例
from playwright.sync_api import sync_playwright, FloatRect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_viewport_size({"width": 1300, "height": 800})
    page.goto("https://qzone.qq.com/")
    page.wait_for_timeout(1000)

    # 获取密码登录按钮
    # a = page.locator("#switcher_plogin")
    # a.click()

    # 先找iframe
    iframe = page.frame_locator("#login_frame")
    # 再找元素进行点击
    iframe.locator("#switcher_plogin").click()



    page.wait_for_timeout(50000) # 毫秒