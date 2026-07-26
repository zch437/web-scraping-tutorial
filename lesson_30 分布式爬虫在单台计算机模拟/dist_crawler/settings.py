# -*- coding: utf-8 -*-
"""
Scrapy-Redis 分布式爬虫设置
"""
import os

BOT_NAME = 'dist_crawler'

SPIDER_MODULES = ['dist_crawler.spiders']
NEWSPIDER_MODULE = 'dist_crawler.spiders'

# 遵守 robots.txt 规则
ROBOTSTXT_OBEY = False

# 默认请求头
DEFAULT_REQUEST_HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
}

# 下载延迟（秒），避免对服务器造成压力
DOWNLOAD_DELAY = 0.5

# 并发请求数
CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 8

# 禁用 cookies
COOKIES_ENABLED = False

# 禁用 Telnet
TELNETCONSOLE_ENABLED = False

# 编码设置
FEED_EXPORT_ENCODING = 'utf-8'

# ============================================
# Scrapy-Redis 分布式配置
# ============================================

# 使用 Scrapy-Redis 的调度器
SCHEDULER = "scrapy_redis.scheduler.Scheduler"

# 使用 Scrapy-Redis 的去重过滤器
DUPEFILTER_CLASS = "scrapy_redis.dupefilter.RFPDupeFilter"

# 使用 Scrapy-Redis 的管道
ITEM_PIPELINES = {
    'dist_crawler.pipelines.NovelPipeline': 300,
    'scrapy_redis.pipelines.RedisPipeline': 400,
}

# Redis 连接配置（默认本地）
REDIS_HOST = 'localhost'
REDIS_PORT = 6379
REDIS_PARAMS = {
    'encoding': 'utf-8',
    'decode_responses': True,
}

# 调度器持久化（支持爬虫暂停后继续）
SCHEDULER_PERSIST = False

# 调度器队列类（优先级队列）
SCHEDULER_QUEUE_CLASS = 'scrapy_redis.queue.PriorityQueue'

# 启动时清空 Redis 队列（False = 不清空，True = 清空）
SCHEDULER_FLUSH_ON_START = False

# 去重键的过期时间（秒），0 表示永不过期
DUPEFILTER_EXPIRE = 86400

# 日志级别
LOG_LEVEL = 'INFO'

# 请求失败重试
RETRY_ENABLED = True
RETRY_TIMES = 3
RETRY_HTTP_CODES = [500, 502, 503, 504, 408, 429, 403]

# 下载超时
DOWNLOAD_TIMEOUT = 30

# 随机 User-Agent（可选，如需更真实可启用）
# DOWNLOADER_MIDDLEWARES = {
#     'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware': None,
#     'scrapy_fake_useragent.middleware.RandomUserAgentMiddleware': 400,
# }
