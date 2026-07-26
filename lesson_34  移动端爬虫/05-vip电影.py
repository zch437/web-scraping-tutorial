import random

u = input("请输入要解析的网址：")
url = "https://jx.xmflv.com/?url=" + u
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/98.0.4758.102 Safari/537.36"
}
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    # 调用本地浏览器
    context = p.chromium.launch_persistent_context(
        # 1. 浏览器安装路径
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        # 2. 指定一个用户数据的文件夹（任意的空文件夹）（为什么要？因为需要登录，指定一个用户数据的路径以便于后续打开的时候，不需要重复的登录操作）
        user_data_dir=r"C:\Users\53498\Documents\user-data",
        # 3. 有头模式
        headless=False,
        # 4. 浏览器窗口最大化
        no_viewport=True,
        args=["--start-maximized"]
    )
    page = context.new_page()
    page.goto(url)
    input("运行中......")