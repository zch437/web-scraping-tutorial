# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html
import scrapy

class Music51Item(scrapy.Item):
    song_id = scrapy.Field()
    singer = scrapy.Field()
    song_name = scrapy.Field()
    user_id = scrapy.Field()
    user_nickname = scrapy.Field()
    category = scrapy.Field()
    format = scrapy.Field()
    size = scrapy.Field()
    download_count = scrapy.Field()