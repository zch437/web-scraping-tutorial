# Scrapy settings for biquge project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html

BOT_NAME = "biquge"

SPIDER_MODULES = ["biquge.spiders"]
NEWSPIDER_MODULE = "biquge.spiders"

ADDONS = {}


# ==================== 关键配置修改说明 ====================
#
# 1. USER_AGENT: 设置为与requests版本一致的User-Agent，模拟真实浏览器
# 2. ROBOTSTXT_OBEY: 设置为False，不遵守robots.txt协议（笔趣阁等网站可能限制爬虫）
# 3. ITEM_PIPELINES: 启用NovelPipeline，用于处理章节数据的文件保存
# 4. CONCURRENT_REQUESTS_PER_DOMAIN: 限制单域名并发数为1，避免对目标网站造成压力
# 5. DOWNLOAD_DELAY: 设置下载延迟为1秒，降低被封禁风险
# 6. FEED_EXPORT_ENCODING: 设置导出编码为UTF-8，确保中文正常显示
#
# =========================================================

# 爬虫身份标识，使用与requests版本相同的User-Agent
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/138.0.0.0"

# 不遵守robots.txt协议，允许爬取所有页面
ROBOTSTXT_OBEY = False

# 并发请求设置
# 单域名并发数设为1，避免请求过于频繁被封禁
CONCURRENT_REQUESTS_PER_DOMAIN = 1

# 下载延迟（秒），每次请求之间等待1秒
DOWNLOAD_DELAY = 1

# 是否启用随机延迟（在0.5*DOWNLOAD_DELAY 到 1.5*DOWNLOAD_DELAY之间随机）
RANDOMIZE_DOWNLOAD_DELAY = True

# Disable cookies (enabled by default)
# COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
# TELNETCONSOLE_ENABLED = False

# 默认请求头配置
DEFAULT_REQUEST_HEADERS = {
   "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
   "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
   "Accept-Encoding": "gzip, deflate, br",
   "Connection": "keep-alive",
}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
# SPIDER_MIDDLEWARES = {
#     "biquge.middlewares.BiqugeSpiderMiddleware": 543,
# }

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
# DOWNLOADER_MIDDLEWARES = {
#     "biquge.middlewares.BiqugeDownloaderMiddleware": 543,
# }

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
# EXTENSIONS = {
#     "scrapy.extensions.telnet.TelnetConsole": None,
# }

# 启用Item Pipeline，用于处理爬取到的数据
# 优先级数字越小越先执行
ITEM_PIPELINES = {
   "biquge.pipelines.NovelPipeline": 300,
}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
# AUTOTHROTTLE_ENABLED = True
# The initial download delay
# AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
# AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
# AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
# AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
# HTTPCACHE_ENABLED = True
# HTTPCACHE_EXPIRATION_SECS = 0
# HTTPCACHE_DIR = "httpcache"
# HTTPCACHE_IGNORE_HTTP_CODES = []
# HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"

# 日志格式，显示时间、级别和消息
LOG_FORMAT = "%(asctime)s [%(name)s] %(levelname)s: %(message)s"

# 配置日志的输出等级
LOG_LEVEL = "INFO"
LOG_FILE = "log.log"
LOG_ENABLED = True
# 0 debug 所有详细信息
# 1 info 默认级别
# 2 warning 警告级别
# 3 error 错误级别
# 4 critical 严重级别
