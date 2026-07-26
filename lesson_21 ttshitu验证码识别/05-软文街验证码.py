from playwright.sync_api import sync_playwright
import base64
import json
import requests
# 打码平台代码
def base64_api(uname, pwd, img, typeid):
    with open(img, 'rb') as f:
        base64_data = base64.b64encode(f.read())
        b64 = base64_data.decode()
    data = {"username": uname, "password": pwd, "typeid": typeid, "image": b64}
    result = json.loads(requests.post("http://api.ttshitu.com/predict", json=data).text)
    if result['success']:
        return result["data"]["result"]
    else:
        #！！！！！！！注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
        return result["message"]
    return ""

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    # 访问页面
    page.goto("https://i.kol.cn/login")

    # 输入账号
    page.fill("#app > div.login-page > div.login-container.pt-1 > div.login-core.mt-50 > div.login-core-container > div.form-box > form > div:nth-child(1) > div > div.el-input.el-input--prefix.el-input--suffix > input", "15575127515")
    # 输入密码
    page.fill("#app > div.login-page > div.login-container.pt-1 > div.login-core.mt-50 > div.login-core-container > div.form-box > form > div:nth-child(2) > div > div.el-input.el-input--prefix.el-input--suffix > input", "15575127515")

    # 获取图片标签
    page.wait_for_timeout(1000)
    img = page.locator("#app > div.login-page > div.login-container.pt-1 > div.login-core.mt-50 > div.login-core-container > div.form-box > form > div:nth-child(4) > div > div:nth-child(3) > img")
    # 保存图片
    img.screenshot(path="5.png")
    # 识别图片
    img_path = "5.png"
    text = base64_api(
        uname='fei53498870',
        pwd='Fei53498870',
        img=img_path,
        typeid=1
    )
    print(text)

    # 输入验证码
    page.fill("#app > div.login-page > div.login-container.pt-1 > div.login-core.mt-50 > div.login-core-container > div.form-box > form > div:nth-child(4) > div > div:nth-child(1) > div > div > div.el-input.el-input--prefix.el-input--suffix > input", text)
    page.wait_for_timeout(2000)
    # 点击登录
    page.click("#app > div.login-page > div.login-container.pt-1 > div.login-core.mt-50 > div.login-core-container > div.form-box > form > div.el-form-item.mt-15 > div > button")




    page.wait_for_timeout(500000)