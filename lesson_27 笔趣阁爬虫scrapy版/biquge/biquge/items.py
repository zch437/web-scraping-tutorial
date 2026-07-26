"""
Item定义模块
定义小说章节数据的数据结构
"""
import scrapy


class NovelItem(scrapy.Item):
    """
    小说章节Item类
    用于存储和传输单章小说的数据

    Fields:
        title: 章节标题
        content: 章节完整内容（包含标题和正文）
        url: 章节页面URL
        chapter_index: 章节序号
    """

    # 章节标题
    title = scrapy.Field()

    # 章节完整内容（已格式化）
    content = scrapy.Field()

    # 章节原始URL
    url = scrapy.Field()

    # 章节序号（用于排序和默认标题）
    chapter_index = scrapy.Field()
