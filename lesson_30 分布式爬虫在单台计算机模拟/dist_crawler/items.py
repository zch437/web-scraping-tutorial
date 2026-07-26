# -*- coding: utf-8 -*-
"""
Scrapy item definitions
"""
import scrapy


class NovelItem(scrapy.Item):
    """小说章节Item"""
    chapter_title = scrapy.Field()  # 章节标题
    chapter_content = scrapy.Field()  # 章节正文
    chapter_url = scrapy.Field()  # 章节URL
    chapter_number = scrapy.Field()  # 章节序号
