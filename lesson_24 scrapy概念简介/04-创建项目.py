'''
1. 创建项目
在要放置的项目的文件夹目录下，运行命令：
scrapy startproject 项目名 （例如 scrapy startproject MyTest）

2. 创建爬虫任务
在项目目录下，运行命令：
scrapy genspider 爬虫名 爬虫起始url（例如 scrapy genspider douban https://movie.douban.com/top250）

(!!重要！！：确保MyTest是pycharm的根目录！！！)
认识目录结构：
MyTest/ - 项目文件夹
    - MyTest/    -- 主目录，与项目同名
        - spider/         ---存储具体的爬虫文件
            - __init__.py     ----包表示
            - douban.py       ----单个爬虫任务文件
            - music51.py      ----单个爬虫任务文件
        - __init__.py     ---包表示
        - items.py        ---定义要爬取的数据结构，需要爬取哪些字段，提前在这里定义好
        - middlewares.py  ---定义 请求/响应 的中间件（在 请求/响应 开始前结束后额外要执行的代码），一般不需要修改
        - pipelines.py    ---数据处理管道，清洗、存储数据
        - settings.py     ---项目相关的设置，比如请求头、robots、并发、延迟......
    - scrapy.cfg -- 项目默认配置文件，一般不需要修改

编写代码之前，手动配置一下 settings.py 的基础设置
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
ROBOTSTXT_OBEY = False

运行爬虫文件的方式：
scrapy crawl 爬虫名 （例如  scrapy crawl douban ）

不带日志的运行：
scrapy crawl douban --nolog


'''