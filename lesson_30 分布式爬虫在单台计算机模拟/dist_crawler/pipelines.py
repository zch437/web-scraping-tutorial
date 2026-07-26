# -*- coding: utf-8 -*-
"""
Scrapy pipelines for saving novel chapters
"""
import os
import re


class NovelPipeline:
    """保存小说章节到本地文件"""

    def __init__(self):
        self.novel_dir = 'novel'
        # 确保小说目录存在
        if not os.path.exists(self.novel_dir):
            os.makedirs(self.novel_dir)

    def process_item(self, item, spider):
        """处理每个章节Item"""
        chapter_title = item.get('chapter_title', '未知章节')
        chapter_content = item.get('chapter_content', '')

        # 清理文件名中的非法字符
        safe_title = re.sub(r'[<>:"/\\|?*]', '', chapter_title).strip()
        if not safe_title:
            safe_title = f"章节_{item.get('chapter_number', 'unknown')}"

        # 保存到文件
        filename = os.path.join(self.novel_dir, f"{safe_title}.txt")

        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"{chapter_title}\n\n")
                f.write(chapter_content)
            spider.logger.info(f"保存章节: {chapter_title}")
        except Exception as e:
            spider.logger.error(f"保存章节失败 {chapter_title}: {e}")

        return item
