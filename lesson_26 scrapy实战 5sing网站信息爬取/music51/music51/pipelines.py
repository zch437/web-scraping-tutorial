# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html
import csv

# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class Music51Pipeline:
    def open_spider(self, spider):
        w = open('music51.csv', 'w', encoding='utf-8', newline='')
        self.writer = csv.writer(w)
        self.writer.writerow(['歌曲名', '歌手'])
    def process_item(self, item, spider):
        self.writer.writerow([item['name'], item['singer']])
        return item
    def close_spider(self, spider):
        self.writer.close()