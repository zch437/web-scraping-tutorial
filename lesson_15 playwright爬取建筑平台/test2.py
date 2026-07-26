from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://jzsc.mohurd.gov.cn/data/company")

    page.wait_for_selector(".el-table__row", timeout=10000)

    # 循环爬取，这里用 while True 配合 break 逻辑最稳
    while True:
        # 获取所有行并爬取当前页数据
        tr_list = page.locator(".el-table__row")
        for tr in tr_list.all():
            num = tr.locator("td:nth-child(1) div")
            print("序号" + num.text_content())
            code = tr.locator("td:nth-child(2) div")
            print("社会信用代码" + code.text_content())
            name = tr.locator("td:nth-child(3) span.link")
            print("名称" + name.text_content())
            human = tr.locator("td:nth-child(4) div")
            print("法人" + human.text_content())
            address = tr.locator("td:nth-child(5) div")
            print("地址" + address.text_content())
            print("------------------------------------------------------------")

        # ========== 翻页逻辑开始（只加了这一段） ==========
        # 定位下一页按钮
        next_btn = page.locator("button.btn-next")

        # 检查按钮是否可用（包含 disabled 属性说明是最后一页）
        # 如果按钮不可点击（最后一页），则 break 循环
        if next_btn.is_disabled():
            print("已到达最后一页，爬取结束！")
            break

        # 点击下一页
        next_btn.click()

        # 等待页面加载新数据，给一点缓冲时间
        page.wait_for_timeout(2000)
        # 等待新数据的第一行出现，确保翻页成功
        page.wait_for_selector(".el-table__row", timeout=15000)
        # ========== 翻页逻辑结束 ==========

    # 循环结束后关闭浏览器
    browser.close()