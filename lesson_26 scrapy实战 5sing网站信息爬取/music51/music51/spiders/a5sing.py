import json
import re
import scrapy
from music51.items import Music51Item

class A5singSpider(scrapy.Spider):
    name = "5sing"
    allowed_domains = ["5sing.kugou.com"]
    start_urls = ["https://5sing.kugou.com/index.html"]

    custom_settings = {
        "DEFAULT_REQUEST_HEADERS": {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'zh-CN,zh;q=0.9',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
            'cookie': 'sl-session=KnwoWozQ2WnAl0asRw39Rw==; kg_mid=94ae5cb0ff9fda8bd1e89ea8c46853a4; kg_dfid=3MqGF81g2Tq64cy0SV3kT5pr; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; ACK_SERVER_10015=%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D; cct=b149131f',
        },
        "REFERER_POLICY": "same-origin",
    }

    def parse(self, response):
        print("=" * 50)
        print("✅ 爬虫开始执行，页面请求成功")
        print(f"✅ 响应状态码：{response.status}")

        html = response.text
        with open("5sing.html", "w", encoding="utf-8") as f:
            f.write(html)
        print("✅ 页面已保存为 5sing.html")

        pattern = re.compile(r'bz_songs\s*=\s*(\{.*?\});', re.S)
        result = pattern.search(html)

        if not result:
            print("❌ 错误：没有匹配到 bz_songs 数据！")
            return

        print("✅ 成功匹配到 bz_songs 数据")
        json_str = result.group(1)

        try:
            bz_songs = json.loads(json_str)
            print("✅ JSON 解析成功！")
            print(f"✅ 数据包含的key：{list(bz_songs.keys())}")
        except Exception as e:
            print(f"❌ JSON 解析失败：{e}")
            return

        print("\n==== 开始处理下载榜单 ====")
        # ✅ 这里修复成网站真实的 key：dowload
        for song in bz_songs['dowload']:
            print(f"🎵 下载榜 -> 歌曲：{song['songName']} | 歌手：{song['singerName']}")
            item = Music51Item(
                name=song['songName'],
                singer=song['singerName']
            )
            yield item
            print("✅ 下载榜数据已传给 pipeline")

        print("\n==== 开始处理热门榜单 ====")
        for song in bz_songs['hot']:
            print(f"🎵 热门榜 -> 歌曲：{song['songName']} | 歌手：{song['singerName']}")
            item = Music51Item(
                name=song['songName'],
                singer=song['singerName']
            )
            yield item
            print("✅ 热门榜数据已传给 pipeline")

        print("\n🎉 所有数据处理完成！")