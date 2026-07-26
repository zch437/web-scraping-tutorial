# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import csv

class Music51Pipeline:

    # 保存到txt文件
    # def process_item(self, item, spider):
    #     with open('music51.txt', 'a', encoding='utf-8') as f:
    #         f.write(item['name'] + ' ' + item['singer'] + ' ' + item['time'] + ' ' + item['rq'] + '\n')
    #     return item

    # 保存到csv文件
    # def open_spider(self, spider):
    #     w = open('music51.csv', 'a', encoding='utf-8', newline='')
    #     self.writer = csv.writer(w)
    #     self.writer.writerow(['歌曲名', '歌手', '发布时间', '人气'])
    # def process_item(self, item, spider):
    #     self.writer.writerow([item['name'], item['singer'], item['time'], item['rq']])
    #     return item
    # def close_spider(self, spider):
    #     self.writer.close()

    def process_item(self, item, spider):
        return item

    # 如果要保存成常见的格式，比如 csv json
    # 那么直接可以使用命令保存
    # scrapy crawl sing51 -o music51.csv
    # scrapy crawl sing51 -o music51.json

