from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False) # 设置无头模式，默认为True
    page = browser.new_page()
    page.goto("https://www.baidu.com/")
    page.set_viewport_size({"width" : 1920,"height" : 1080})
    # print(page.title())
    # print(page.url)
    # print(page.content())
    # 用xpath给输入框填内容
    ele_input = page.locator('//textarea[@id="chat-textarea"]')
    ele_input.fill("你好")
    # css 选择器，给按钮点击
    ele_bottom = page.locator('#chat-submit-button')
    ele_bottom.click()
    page.wait_for_timeout(50000000)
