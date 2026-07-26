# 第一个playwright案例
from playwright.sync_api import sync_playwright, FloatRect

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_viewport_size({"width": 1300, "height": 800})
    page.goto("https://qzone.qq.com/")

    # 大部分playwright的内容,都会有内置的等待
    # 比如加载的页面的时候,会自动等待页面加载完成,再执行后续的代码

    # 固定等待某个时长
    page.wait_for_timeout(1000)

    # 如果元素是js渲染出来的,我们可以手动等待某个的加载
    page.wait_for_selector('#switcher_plogin')

    # 等待没有网络空闲
    page.wait_for_load_state('networkidle')

    # 其他页面等待
    page.wait_for_load_state('domcontentloaded') # dom加载完成(不用等待css\js\图片\音视频\字体...)
    page.wait_for_load_state('load') # 页面全部资源加载完成

    # 等待元素的各种状态
    page.wait_for_selector('#switcher_plogin', state='visible') # 可见
    page.wait_for_selector('#switcher_plogin', state='hidden') # 隐藏
    page.wait_for_selector('#switcher_plogin', state='attached') # 存在
    page.wait_for_selector('#switcher_plogin', state='detached') # 不存在








    page.wait_for_timeout(50000) # 毫秒