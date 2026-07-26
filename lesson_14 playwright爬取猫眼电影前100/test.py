from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto(
        "https://www.maoyan.com/board/4?timeStamp=1775017755776&channelId=40011&index=10&signKey=178a18ed7b66946ff811feb1d75481c9&sVersion=1&webdriver=false&offset=0")
    page.wait_for_timeout(500000)
    ele_dd = page.locator('//*[@id="app"]/div/div/div[1]/dl/dd')
    for dd in ele_dd.all():
        ele_name = dd.locator('//div/div/div[1]/p[1]/a')
        print("电影：" + ele_name.text_content())
        ele_actor = dd.locator('//div/div/div[1]/p[2]')
        print("演员：" + ele_actor.text_content())
        ele_time = dd.locator('//div/div/div[1]/p[3]')
        print(ele_time.text_content())
        print("------------------------------------------------------")