import ddddocr
from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("http://www.ttshitu.com/login.html?spm=null")

    # 账号密码
    page.fill("div.l_content form div:nth-child(1) input", "zch")
    page.fill("div.l_content form div:nth-child(2) input", "Ff507813zc")

    # 截图
    img_bytes = page.locator("#captchaImg").screenshot()

    # ddddocr 识别
    ocr = ddddocr.DdddOcr()
    code = ocr.classification(img_bytes)
    print("识别结果:", code)

    # 定位验证码框（你复制的 selector）
    code_input = page.locator("body > div > div > div.l_content > form > div.l_input_wrapper.pure-g > div.pure-u-2-3 > input")

    # ✅ 关键：逐字输入（模拟真人），网站不会拦截
    for char in code:
        code_input.type(char)
        time.sleep(0.1)  # 每个字符间隔100ms

    # 点击登录
    page.click("body > div > div > div.l_content > form > button")

    page.wait_for_timeout(5000)