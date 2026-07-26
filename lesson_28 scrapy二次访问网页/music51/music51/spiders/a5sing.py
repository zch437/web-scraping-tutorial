import scrapy
import re
import json


class A5singSpider(scrapy.Spider):
    name = "5sing"
    allowed_domains = ["5sing.kugou.com"]
    start_urls = ["https://5sing.kugou.com/index.html"]

    custom_settings = {
        "DEFAULT_REQUEST_HEADERS": {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
            'accept-language': 'zh-CN,zh;q=0.9',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
            'cookie': 'kg_mid=94ae5cb0ff9fda8bd1e89ea8c46853a4; kg_dfid=3MqGF81g2Tq64cy0SV3kT5pr; sl-session=Z1wSDz6f3GmaGwefEC9jzA==; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; ACK_SERVER_10015=%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D; cct=01259e80; wsp_volume=0.8',
        }
    }

    def parse(self, response):
        print("=" * 50)
        print("✅ 首页获取成功，开始提取 hot 榜单数据...")

        html_text = response.text
        pattern = r'"hot":(\[.*?\])'
        hot_json = re.findall(pattern, html_text, re.S)[0]
        hot_list = json.loads(hot_json)

        print(f"✅ 成功提取到 {len(hot_list)} 首热榜歌曲")
        print("=" * 50)

        for song in hot_list:
            herf = f"https://5sing.kugou.com/bz/{song['songId']}.html"
            yield scrapy.Request(url=herf,
                                 callback=self.parse_detail,
                                 meta={
                                     'singer': song['singerName'],
                                     'song_name': song['songName'],
                                     'user_id': song['userId'],
                                     'user_nickname': song['userNickname']
                                 }
                                 )

    def parse_detail(self, response):
        data = response.meta
        song_name = data['song_name']

        print(f"🎵 正在爬取详情页：{song_name} | {response.url}")

        fenlei = response.xpath('/html/body/div[5]/div[1]/div[1]/div[3]/div[1]/ul/li[2]/text()').get()
        geshi = response.xpath('/html/body/div[5]/div[1]/div[1]/div[3]/div[1]/ul/li[3]/text()').get()
        daxiao = response.xpath('/html/body/div[5]/div[1]/div[1]/div[3]/div[1]/ul/li[4]/text()').get()
        xiazai = response.xpath('/html/body/div[5]/div[1]/div[1]/div[3]/div[1]/ul/li[5]/text()').get()

        result = {
            'song_id': response.url.split('/')[-1].replace('.html', ''),
            'singer': data['singer'],
            'song_name': data['song_name'],
            'user_id': data['user_id'],
            'user_nickname': data['user_nickname'],
            'category': fenlei,
            'format': geshi,
            'size': daxiao,
            'download_count': xiazai
        }

        print("✅ 数据提取成功：", song_name)
        yield result
