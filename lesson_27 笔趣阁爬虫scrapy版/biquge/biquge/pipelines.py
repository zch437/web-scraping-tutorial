"""
Item Pipeline模块
处理爬取到的NovelItem，实现文件存储功能
"""
import os
from itemadapter import ItemAdapter


class NovelPipeline:
    """
    小说章节数据处理管道
    负责将爬取到的章节内容保存为txt文件
    """

    def __init__(self):
        """
        管道初始化方法
        设置存储路径和计数器
        """
        # 小说保存目录，使用项目根目录下的novel文件夹
        self.novel_dir = "novel"
        # 已处理章节计数器
        self.saved_count = 0
        # 最大保存章节数
        self.max_save = 10

    def open_spider(self, spider):
        """
        爬虫启动时调用
        用于执行一次性初始化操作

        Args:
            spider: 当前运行的爬虫实例
        """
        spider.logger.info("Pipeline启动，准备保存小说章节")

        # 检查并创建novel文件夹
        if not os.path.exists(self.novel_dir):
            os.makedirs(self.novel_dir)
            spider.logger.info(f"创建目录: {self.novel_dir}")
        else:
            spider.logger.info(f"使用已有目录: {self.novel_dir}")

    def process_item(self, item, spider):
        """
        处理每个Item的方法
        将章节内容写入txt文件

        Args:
            item: 爬取到的NovelItem对象
            spider: 当前运行的爬虫实例

        Returns:
            NovelItem: 处理后的Item对象（传递给下一个Pipeline）
        """
        adapter = ItemAdapter(item)

        # 检查是否已达到最大保存数量
        if self.saved_count >= self.max_save:
            spider.logger.info(f"已保存 {self.saved_count} 章，达到上限，跳过: {adapter.get('title')}")
            return item

        # 获取章节标题和内容
        chapter_title = adapter.get('title', '未知章节')
        content = adapter.get('content', '')

        # 构建文件路径（使用章节标题作为文件名）
        file_path = os.path.join(self.novel_dir, f"{chapter_title}.txt")

        try:
            # 以UTF-8编码写入文件
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)

            self.saved_count += 1
            spider.logger.info(f"[{self.saved_count}/{self.max_save}] 已写入: {chapter_title}.txt")

        except Exception as e:
            spider.logger.error(f"写入文件失败 {chapter_title}.txt: {str(e)}")

        return item

    def close_spider(self, spider):
        """
        爬虫关闭时调用
        用于执行收尾工作

        Args:
            spider: 当前运行的爬虫实例
        """
        spider.logger.info(f"Pipeline关闭，共保存 {self.saved_count} 章到 {self.novel_dir}/ 目录")
