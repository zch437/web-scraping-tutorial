# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class Music51Item(scrapy.Item):
    # 在这里定会好要获取的字段名
    # 只有在这里定义好了的字段，才能够后续交给pipeline进行数据处理
    name = scrapy.Field()
    singer = scrapy.Field()
    time = scrapy.Field()
    rq = scrapy.Field()
    zuoci = scrapy.Field()
    zuoqu = scrapy.Field()
    qufeng = scrapy.Field()