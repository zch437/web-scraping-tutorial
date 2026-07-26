"""
https://www.biquge365.net/newbook/83621/                示例书本
https://www.biquge365.net/chapter/83621/81448223.html   示例网址（具体到每一章）
"""
import requests
from lxml import etree
import os
import time

# 开始计时
start_time = time.time()

# 确保 novel 文件夹存在
if not os.path.exists("novel"):
    os.mkdir("novel")

url_part = "https://www.biquge365.net"
url_html = "https://www.biquge365.net/newbook/83621/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/138.0.0.0"
}
response = requests.get(url=url_html, headers=headers)
response.encoding = "utf-8"
tree = etree.HTML(response.text)
li = tree.xpath("/html/body/div[1]/div[4]/ul/li")
chapter_count = 0
max_chapter = 10

for i in li:
    if chapter_count >= max_chapter:
        break

    a = i.xpath("./a/@href")[0]
    url = url_part + a

    response = requests.get(url=url, headers=headers)
    response.encoding = "utf-8"
    tree = etree.HTML(response.text)

    title = tree.xpath('//*[@id="neirong"]/h1/text()')
    chapter_title = title[0].strip() if title else f"第{chapter_count + 1}章"

    text_list = tree.xpath('//*[@id="txt"]//text()')

    lines = []
    for t in text_list:
        line = t.strip()
        if line:
            lines.append(line)

    content = "\n\n".join(lines)
    full_content = f"\n{chapter_title}\n\n{content}\n\n"

    with open(f"novel/{chapter_title}.txt", "w", encoding="utf-8") as f:
        f.write(full_content)

    print(f"已写入：{chapter_title}")
    chapter_count += 1

# 结束计时
end_time = time.time()
print(f"\n【单线程】总耗时：{end_time - start_time:.2f} 秒")