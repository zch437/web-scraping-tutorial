'''
分布式爬虫：
    - 概念：利用多台计算机协同工作，共同完成爬虫任务
    - 核心逻辑：将一个爬虫任务分成多个小任务（多个单独的url），分发给不同的计算机执行，最后汇总
    - 使用场景：请求数量极其庞大（几百万/几千万）时使用
    - 优势：多台计算机效率更高，即使某一台计算机出问题，也不会影响整体的运行

注意：分布式爬虫的使用场景是极大的爬虫项目，一般我们不会接触到，所以学习过程中，以了解原理为重点

部署一个分布式爬虫：
    主服务器：配置数据库redis，用于 共享/分发 请求，汇总最终数据
    从服务器A：运行相同爬虫代码
    从服务器B：运行相同爬虫代码
    从服务器C：运行相同爬虫代码
    从服务器D：运行相同爬虫代码
    ......

分布式爬虫需要解决哪些问题？
    1. 如何分配任务？
    2. 如何避免重复抓取？
    3. 如何共享数据？数据汇总？

分布式爬虫目前最佳实现的包：scrapy-redis

什么是redis数据库？
    - redis是一个基于内存的、键值对格式存储的数据库，提供丰富的数据结构（List、Set、过滤器、发布/订阅）
    - 因为基于内存，所以拥有极高的性能。比硬盘存储型数据库（mongodb/mysql...）读写数据高出几个量级
    - 提供持久化的保存（RDB快照、AOF追加日志），即使爬虫任务意外终止，下次启动时也可以从磁盘恢复进度
    - 也因为基于内存，数据持久化和数据安全不是它的强项（有风险）
    - 同时内存的价格是远高于硬盘的，所以不会用redis数据库来存储大量的数据
    - 应用场景：分布式任务的数据共享/任务分发，缓存数据以缓解硬盘读写压力

redis数据库：就像内存，速度极快，一旦断电数据就没了（可以持久化保存但是有任务），而且价格昂贵
mongodb/mysql数据库: 就像硬盘，速度相对较慢，但是能长久稳定的保存数据，价格相对便宜

'''
'''
利用scrapy-redis部署一个分布式爬虫任务

安装redis数据库：
    下载链接：https://github.com/microsoftarchive/redis/releases/tag/win-3.2.100
    验证是否安装成功： redis-cli -v

安装对应的py包： pip install scrapy-redis

在本地电脑（一台电脑）模拟分布式的情况：
    主服务器（当前电脑）：配置数据库redis，用于 共享/分发 请求，汇总最终数据
    从服务器A（单独的一个cmd）：运行相同爬虫代码
    从服务器B（单独的一个cmd）：运行相同爬虫代码
    从服务器C（单独的一个cmd）：运行相同爬虫代码
    从服务器D（单独的一个cmd）：运行相同爬虫代码
    .....
    
scrapy-redis的项目，是基于scrapy项目结构开始的，其中一部分内容做一些修改：
1. settings文件中：
    # 确保所有爬虫通过redis共享相同的重复过滤器。
    DUPEFILTER_CLASS = "scrapy_redis.dupefilter.RFPDupeFilter"
    # 在redis中启用调度存储请求队列。
    SCHEDULER = "scrapy_redis.scheduler.Scheduler"
    # 不要清理redis队列，允许暂停/恢复抓取。
    SCHEDULER_PERSIST = True
    # 使用scrapy-redis的队列
    SCHEDULER_QUEUE_CLASS = "scrapy_redis.queue.PriorityQueue"
    # 指定redis服务器的地址
    # REDIS_URL = "redis://127.0.0.1:6379"

2. 爬虫文件中：
    # 引入RedisSpider，并确保爬虫继承自RedisSpider
    from scrapy_redis.spiders import RedisSpider
    class MoviesSpider(RedisSpider):
        ......
    
        
    # 原来是因为是单一的电脑运行，所以指定启动url
    # start_urls = ["https://movie.douban.com/top250"]
    # 现在不是单一的电脑执行，如果还指定启动url，那么就会执行多次，会重复爬取数据
    # 需要设定一个redis_key,用于redis作为标识推送url
    redis_key = "afei"

3. 运行项目：
    1️⃣从服务器运行  scrapy crawl 爬虫名
    2️⃣主服务运行
        redis-cli
        lpush key值 起始路径 
    
    
'''












