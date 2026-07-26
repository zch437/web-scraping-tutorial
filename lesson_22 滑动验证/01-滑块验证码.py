import random
import re
import time
import requests
import base64
import json
import requests
# from Demos.mmapfile_demo import offset
from ddddocr import DdddOcr
from playwright.sync_api import sync_playwright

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
        # ！！！！！！！注意：返回 人工不足等 错误情况 请加逻辑处理防止脚本卡死 继续重新 识别
        return result["message"]
    return ""

class Geetest:
    def __init__(self):
        self.page = None
        # 只需要进行缺口测量，不需要进行ocr识别
        self.det = DdddOcr(det=False,ocr=False,show_ad= False)

    # 点击滑块验证部分的按钮
    def click_slider_btn(self):
        page = self.page
        # 点击滑块部分按钮
        page.click(".tab-item-1")
        page.wait_for_timeout(1000)
        page.click(".geetest_btn_click")
        page.wait_for_timeout(4000)

    # 识别缺口位置（打码平台方案）
    # def get_offset(self):
    #     page = self.page
    #     # 获取背景图片
    #     bg_img = page.locator(".geetest_bg").get_attribute("style")
    #     p = re.compile(r'url\("(.*?)"\)')
    #     img_url = p.findall(bg_img)[0]
    #     r = requests.get(img_url)
    #     with open("1.png", "wb") as f:
    #         f.write(r.content)
    #     img_path = "1.png"
    #     offset = base64_api(uname='fei53498870',pwd='Fei53498870',img=img_path,typeid=33)
    #     return offset

    # 识别缺口位置（ddddocr方案）
    def get_offset(self):
        page = self.page
        bg_img = page.locator(".geetest_bg").get_attribute("style")
        target_img = page.locator(".geetest_slice_bg").get_attribute("style")
        p = re.compile(r'url\("(.*?)"\)')
        bg_img_url = p.findall(bg_img)[0]
        target_img_url = p.findall(target_img)[0]
        target_img_bytes = requests.get(target_img_url).content
        bg_img_bytes = requests.get(bg_img_url).content

        # 目标图片，背景图片
        offset = self.det.slide_match(target_img_bytes, bg_img_bytes,simple_target= True)
        # {'target_x': 0, 'target_y': 0, 'target': [170, 34, 250, 114]}
        # target：左上角坐标，右下角坐标
        return offset['target'][0]

    # 拖拽滑块
    def drag_slider(self, offset):
        page = self.page
        slider = page.locator(".geetest_btn")
        location = slider.bounding_box()
        # 初始位置
        start_x = location['x'] + 10
        start_y = location['y'] + 10
        # 位移值
        x_ = 0
        # 总位置值
        # offset -= 12

        # 移动到初始位置
        page.mouse.move(x=start_x, y=start_y)
        # 按下
        page.mouse.down()
        # 移动
        while True:
            x_ += random.randint(10, 20)
            x_ = min(x_, offset)
            # 当前位置
            x = start_x + x_
            y = start_y
            page.mouse.move(x=x, y=y)
            if x_ == offset:
                break
            time.sleep(random.uniform(0.01,0.05))
        # 抬起
        page.mouse.up()


    def run(self):
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            self.page = page
            page.goto('https://www.geetest.com/adaptive-captcha')
            page.wait_for_timeout(1000)

            # 点击滑块验证部分按钮
            self.click_slider_btn()
            # 识别缺口位置
            offset = self.get_offset()
            # print(offset)
            # 拖拽滑块
            self.drag_slider(int(offset))


            page.wait_for_timeout(20000000)

if __name__ == '__main__':
    geetest = Geetest()
    geetest.run()




# with sync_playwright() as p:
#     browser = p.chromium.launch(headless=False)
#     context = browser.new_context()
#     page = context.new_page()
#
#     page.goto('https://www.geetest.com/adaptive-captcha')
#
#     page.wait_for_timeout(2000)
#
#     # 打开滑块部分
#     # ele_btn = page.locator(".tab-item-1")
#     # ele_btn.click()
#     page.click(".tab-item-1")
#     page.wait_for_timeout(1000)
#     # page.click("#captcha > div.geetest_captcha_0d9274bf.geetest_captcha.geetest_float.geetest_customTheme.geetest_dark.geetest_nextReady > div.geetest_holder_0d9274bf.geetest_holder > div.geetest_btn_click_0d9274bf.geetest_btn_click")
#     page.click(".geetest_btn_click")
#
#     # 获取缺口背景图
#     page.wait_for_timeout(2000)
#     # e = page.locator("#gt-showZh-mobile > div > section > div > div > div.config-right > div.demo-title > h2")
#     # e.screenshot(path="1.png")
#     ele_bg = page.locator(".geetest_bg")
#     # ele_bg.screenshot(path="1.png")
#     # 获取元素background-image属性的只
#     bg_img = ele_bg.get_attribute("style")
#     # print(bg_img.split('"')[1])
#     p = re.compile(r'url\("(.*?)"\)')
#     img_url = p.findall(bg_img)[0]
#     # print(img_url)
#     r = requests.get(img_url)
#     with open("1.png", "wb") as f:
#         f.write(r.content)
#
#
#     page.wait_for_timeout(500000)