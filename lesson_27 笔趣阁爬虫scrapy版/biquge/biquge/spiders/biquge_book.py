"""
笔趣阁小说爬虫
目标网站：https://www.biquge365.net
功能：爬取指定小说的前10章内容并保存为txt文件
"""
import scrapy
from ..items import NovelItem


class BiqugeBookSpider(scrapy.Spider):
    """
    笔趣阁小说爬虫类
    继承自scrapy.Spider，实现小说章节的自动抓取
    """

    # 爬虫名称，用于scrapy命令行启动时指定
    name = "biquge_book"

    # 允许爬取的域名列表，防止爬虫跑到其他网站
    allowed_domains = ["biquge365.net"]

    # 起始URL，爬虫从这里开始爬取
    start_urls = ["https://www.biquge365.net/newbook/83621/"]

    # 网站域名前缀，用于拼接完整URL
    base_url = "https://www.biquge365.net"

    def __init__(self, **kwargs):
        """
        爬虫初始化方法
        设置计数器用于限制爬取章节数量
        """
        super().__init__(**kwargs)
        # 当前已爬取的章节计数器
        self.chapter_count = 0
        # 最大爬取章节数
        self.max_chapter = 10

    def parse(self, response):
        """
        解析目录页，提取所有章节链接
        这是爬虫的起始回调方法，处理start_urls中的URL响应

        Args:
            response: Scrapy的Response对象，包含页面HTML内容

        Yields:
            scrapy.Request: 每个章节的请求对象
        """
        self.logger.info(f"正在解析目录页: {response.url}")

        # 使用XPath提取章节列表
        # 路径：/html/body/div[1]/div[4]/ul/li
        chapter_list = response.xpath("/html/body/div[1]/div[4]/ul/li")
        self.logger.info(f"共找到 {len(chapter_list)} 个章节")

        # 遍历章节列表，提取前10章的链接
        for index, li in enumerate(chapter_list):
            # 如果已达到最大章节数，停止提取
            if self.chapter_count >= self.max_chapter:
                self.logger.info(f"已达到最大爬取章节数 {self.max_chapter}，停止提取新章节")
                break

            # 提取章节链接的href属性
            # 路径：./a/@href
            href_list = li.xpath("./a/@href").getall()

            if href_list:
                # 拼接完整URL
                chapter_url = self.base_url + href_list[0]
                self.logger.info(f"提取到第 {index + 1} 章链接: {chapter_url}")

                # 创建章节请求，回调parse_chapter方法处理章节页
                # meta用于传递额外数据（如章节序号）
                yield scrapy.Request(
                    url=chapter_url,
                    callback=self.parse_chapter,
                    meta={'chapter_index': index + 1}
                )

                # 增加章节计数
                self.chapter_count += 1

    def parse_chapter(self, response):
        """
        解析章节页，提取标题和内容
        这是parse方法回调的方法，处理每个章节的页面

        Args:
            response: Scrapy的Response对象，包含章节页HTML内容

        Yields:
            NovelItem: 包含章节数据的Item对象
        """
        chapter_index = response.meta.get('chapter_index', 0)
        self.logger.info(f"正在解析第 {chapter_index} 章: {response.url}")

        # 提取章节标题
        # 路径：//*[@id="neirong"]/h1/text()
        title_list = response.xpath('//*[@id="neirong"]/h1/text()').getall()

        # 如果提取到标题则使用，否则使用默认标题
        if title_list:
            chapter_title = title_list[0].strip()
        else:
            chapter_title = f"第{chapter_index}章"
            self.logger.warning(f"未提取到标题，使用默认标题: {chapter_title}")

        # 提取章节内容
        # 路径：//*[@id="txt"]//text()
        text_list = response.xpath('//*[@id="txt"]//text()').getall()

        # 处理文本内容：去除空行、保留有效段落
        lines = []
        for text in text_list:
            # 去除首尾空白
            line = text.strip()
            # 只保留非空行
            if line:
                lines.append(line)

        # 将段落用双换行连接，实现分段效果
        content = "\n\n".join(lines)

        # 组装完整内容格式：标题 + 空行 + 内容
        full_content = f"\n{chapter_title}\n\n{content}\n\n"

        self.logger.info(f"第 {chapter_index} 章内容提取完成，标题: {chapter_title}")

        # 创建Item对象，传递数据给Pipeline
        item = NovelItem()
        item['title'] = chapter_title
        item['content'] = full_content
        item['url'] = response.url
        item['chapter_index'] = chapter_index

        yield item
