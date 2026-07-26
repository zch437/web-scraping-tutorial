import requests
from lxml import etree
import os
import redis
import time

if not os.path.exists("novel"):
    os.mkdir("novel")

r = redis.Redis(decode_responses=True)
headers = {"User-Agent": "Mozilla/5.0"}

node = int(time.time() * 1000) % 1000
print(f"🖥️ 分布式节点 {node} 已启动")

while True:
    url = r.rpop("chapter_queue")
    if not url:
        print(f"🖥️ 节点 {node} —— 全部任务完成！")
        break

    try:
        res = requests.get(url, headers=headers)
        res.encoding = "utf-8"
        tree = etree.HTML(res.text)

        title = tree.xpath('//*[@id="neirong"]/h1/text()')
        chapter_title = title[0].strip() if title else "未知章节"
        text_list = tree.xpath('//*[@id="txt"]//text()')

        lines = [t.strip() for t in text_list if t.strip()]
        content = "\n\n".join(lines)

        with open(f"novel/{chapter_title}.txt", "w", encoding="utf-8") as f:
            f.write(f"\n{chapter_title}\n\n{content}\n\n")

        print(f"✅ 节点 {node} 成功：{chapter_title}")

    except Exception as e:
        print(f"❌ 失败：{url}")