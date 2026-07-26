import requests
from lxml import etree
import os
import time
import threading

# ===================== 固定配置 =====================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NOVEL_DIR = os.path.join(BASE_DIR, "novel")
os.makedirs(NOVEL_DIR, exist_ok=True)

url_part = "https://www.biquge365.net"
index_url = "https://www.biquge365.net/newbook/83621/"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/138.0.0"
}


# 每次都重新获取章节 → 不会空
def get_tasks():
    resp = requests.get(index_url, headers=headers)
    resp.encoding = "utf-8"
    tree = etree.HTML(resp.text)
    hrefs = tree.xpath("//div[@class='listmain']//a/@href")
    return [url_part + h for h in hrefs[:10]]


# 分布式爬取
def crawl(url):
    try:
        resp = requests.get(url, headers=headers)
        resp.encoding = "utf-8"
        tree = etree.HTML(resp.text)

        title = tree.xpath('//h1/text()')[0].strip()
        texts = tree.xpath("//div[@id='txt']//text()")
        content = "\n".join([t.strip() for t in texts if t.strip()])

        path = os.path.join(NOVEL_DIR, f"{title}.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(title + "\n\n" + content)

        print(f"✅ {threading.current_thread().name} → {title}")
    except:
        print(f"❌ 失败：{url}")


# 任务分发
def worker(tasks):
    while True:
        try:
            url = tasks.pop()
            crawl(url)
        except IndexError:
            break


# ===================== 启动 =====================
if __name__ == "__main__":
    start = time.time()
    tasks = get_tasks()
    print(f"🚀 开始分布式爬取，共 {len(tasks)} 章，4 线程并发\n")

    # 4 线程分布式爬虫
    t1 = threading.Thread(target=worker, args=(tasks,), name="节点1")
    t2 = threading.Thread(target=worker, args=(tasks,), name="节点2")
    t3 = threading.Thread(target=worker, args=(tasks,), name="节点3")
    t4 = threading.Thread(target=worker, args=(tasks,), name="节点4")

    t1.start()
    t2.start()
    t3.start()
    t4.start()

    t1.join()
    t2.join()
    t3.join()
    t4.join()

    print(f"\n🎉 分布式爬取完成！耗时：{time.time() - start:.2f}s")