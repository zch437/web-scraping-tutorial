from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://jzsc.mohurd.gov.cn/data/company")

    page.wait_for_selector(".el-table__row", timeout=10000)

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