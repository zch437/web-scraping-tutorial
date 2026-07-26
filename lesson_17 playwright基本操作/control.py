from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto(r"D:\science_discover\learn\爬虫长期学习\lesson_17 playwright基本操作\draggable.html")

    # ==============================================
    # 慢动作拖动：一步一步移动，肉眼完全看得见过程
    # ==============================================

    # 1. 移动到起点
    page.mouse.move(50, 50)
    time.sleep(0.5)

    # 2. 按下鼠标
    page.mouse.down()
    time.sleep(0.3)

    # 3. 分段慢慢拖动（关键！这样才会看到过程）
    for i in range(50, 200, 5):  # 从50 → 200，每次移动5px
        page.mouse.move(i, i)
        time.sleep(0.02)  # 越小越快，越大越慢

    # 4. 松开鼠标
    page.mouse.up()

    page.wait_for_timeout(2000)
    browser.close()