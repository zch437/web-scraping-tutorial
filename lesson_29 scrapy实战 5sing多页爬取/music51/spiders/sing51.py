'''
pipeline处理数据的前置步骤：
1. items.py  定义好字段名
2. settings.py  解除 ITEM_PIPELINES 的注释
3. 爬虫项目.py
    1️⃣ 引入items.py的对应class  from music51.items import Music51Item
    2️⃣ 将数据封装成item对象
    3️⃣ 数据“流向”pipelines

'''

from music51.items import Music51Item

import scrapy

class Sing51Spider(scrapy.Spider):
    name = "sing51"
    allowed_domains = ["5sing.kugou.com"]
    start_urls = ['https://5sing.kugou.com/yc/list?t=1&l=&s=&p=1']
    # start_urls = [f"https://5sing.kugou.com/yc/list?t=1&l=&s=&p={i}" for i in range(1,51)]


    # 如果单独要配置headers的话，可以在这里配置
    custom_settings = {
        "DEFAULT_REQUEST_HEADERS": {
            'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'accept-language': 'zh-CN,zh;q=0.9',
            'upgrade-insecure-requests': '1',
            'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
            ,'cookie': 'kg_mid=eaa1ae32c74a32d8cfe0529ae9e09aff; kg_dfid=1bq3jP1k0ric0hvjTb0xJFJn; wsp_volume=0.8; sl-session=Q4CYAEJrGGnq5/t9G0NxZQ==; ACK_SERVER_10015=%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; kg_mid_temp=eaa1ae32c74a32d8cfe0529ae9e09aff; ACK_SERVER_10016=%7B%22list%22%3A%5B%5B%22bjreg-user.kugou.com%22%5D%5D%7D; ACK_SERVER_10017=%7B%22list%22%3A%5B%5B%22bjverifycode.service.kugou.com%22%5D%5D%7D; cct=f4b14310',
        }
    }

    def parse(self, response):
        # 不再额外的需要lxml的转化步骤，直接可以xpath
        dls = response.xpath('//div[@class="lists"]/dl')
        for dl in dls:
            name = dl.xpath('./dd[@class="l_info"]/h3/a/text()').get()
            time = dl.xpath('./dd[@class="l_time"]/text()').get()
            rq = dl.xpath('./dd[@class="l_rq"]/text()').get()

            href = dl.xpath('./dd[@class="l_info"]/h3/a/@href').get()
            href = "https://5sing.kugou.com" + href

            # 通过yield让parse_detail发起href的请求
            yield scrapy.Request(
                url=href,
                callback=self.parse_detail,
                meta={'name': name,'time': time,'rq': rq} # 传递数据
            )

        for i in range(2,8):
            yield scrapy.Request(
                url=f"https://5sing.kugou.com/yc/list?t=1&l=&s=&p={i}",
                callback=self.parse
            )

    # 解析详情页内容
    def parse_detail(self, response):
        meta = response.meta
        # print(meta)
        singer = response.xpath('//ul[@class="lt mb15"]/li[1]/a/text()').get() # 歌手
        zuoci = response.xpath('//ul[@class="lt mb15"]/li[2]/a/text()').get() # 作词
        zuoqu = response.xpath('//ul[@class="lt mb15"]/li[3]/a/text()').get() # 作曲
        qufeng = response.xpath('//ul[@class="lt mb15"]/li[8]/text()').get() # 曲风

        # 数据整合
        item = Music51Item({
            'name': meta['name'],
            'singer': singer,
            'time': meta['time'],
            'rq': meta['rq'],
            'zuoci': zuoci,
            'zuoqu': zuoqu,
            'qufeng': qufeng
        })
        yield item




# class Sing51Spider(scrapy.Spider):
#     name = "sing51"
#     allowed_domains = ["5sing.kugou.com"]
#     start_urls = ["https://5sing.kugou.com/yc/list?t=1"]
#
#     # 如果单独要配置headers的话，可以在这里配置
#     custom_settings = {
#         "DEFAULT_REQUEST_HEADERS": {
#             'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#             'accept-language': 'zh-CN,zh;q=0.9',
#             'upgrade-insecure-requests': '1',
#             'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36'
#             ,'cookie': 'kg_mid=eaa1ae32c74a32d8cfe0529ae9e09aff; kg_dfid=1bq3jP1k0ric0hvjTb0xJFJn; wsp_volume=0.8; sl-session=Q4CYAEJrGGnq5/t9G0NxZQ==; ACK_SERVER_10015=%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; kg_mid_temp=eaa1ae32c74a32d8cfe0529ae9e09aff; ACK_SERVER_10016=%7B%22list%22%3A%5B%5B%22bjreg-user.kugou.com%22%5D%5D%7D; ACK_SERVER_10017=%7B%22list%22%3A%5B%5B%22bjverifycode.service.kugou.com%22%5D%5D%7D; cct=f4b14310',
#         }
#     }
#
#     def parse(self, response):
#         # 不再额外的需要lxml的转化步骤，直接可以xpath
#         dls = response.xpath('//div[@class="lists"]/dl')
#         for dl in dls:
#             n = dl.xpath('./dd[@class="l_info"]/h3/a/text()').get()
#             s = dl.xpath('./dd[@class="l_info"]/p/a/text()').get()
#             t = dl.xpath('./dd[@class="l_time"]/text()').get()
#             r = dl.xpath('./dd[@class="l_rq"]/text()').get()
#
#             # 将数据封装成item对象
#             # item = Music51Item()
#             # item['name'] = n
#             # item['singer'] = s
#             # item['time'] = t
#             # item['rq'] = r
#             item = Music51Item({
#                 'name': n,
#                 'singer': s,
#                 'time': t,
#                 'rq': r
#             })
#
#             # 将数据“流向”pipelines.py
#             yield item
