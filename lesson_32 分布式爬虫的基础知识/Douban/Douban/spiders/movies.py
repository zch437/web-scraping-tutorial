import scrapy
from Douban.items import DoubanItem
from scrapy_redis.spiders import RedisSpider

class MoviesSpider(RedisSpider):
    name = "movies"
    allowed_domains = ["movie.douban.com"]
    # 原来是因为是单一的电脑运行，所以指定启动url
    # start_urls = ["https://movie.douban.com/top250"]
    # 现在不是单一的电脑执行，如果还指定启动url，那么就会执行多次，会重复爬取数据
    # 需要设定一个redis_key,用于redis作为标识推送url
    redis_key = "afei"

    def parse(self, response):
        lis = response.xpath("//ol[@class='grid_view']/li")
        for li in lis:
            href = li.xpath(".//div[@class='hd']/a/@href").get()
            title = li.xpath(".//div[@class='hd']/a/span[1]/text()").get()
            yield scrapy.Request(
                href,
                callback=self.parse_detail,
                meta={"title": title}
            )

        # 下一页请求
        next_url = response.xpath('//span[@class="next"]/a/@href').get()
        if next_url:
            next_url = "https://movie.douban.com/top250" + next_url
            yield scrapy.Request(
                next_url,
                callback=self.parse
            )


    def parse_detail(self, response):
        director = response.xpath('//*[@id="info"]/span[1]/span[2]/a/text()').get()
        summary =  response.xpath('//div[@id="link-report-intra"]/span[@property="v:summary"]/text()').get()
        yield DoubanItem(
            title=response.meta["title"],
            director=director,
            summary=summary
        )



# import scrapy
# from Douban.items import DoubanItem
#
# class MoviesSpider(scrapy.Spider):
#     name = "movies"
#     allowed_domains = ["movie.douban.com"]
#     start_urls = ["https://movie.douban.com/top250"]
#
#     def parse(self, response):
#         lis = response.xpath("//ol[@class='grid_view']/li")
#         for li in lis:
#             href = li.xpath(".//div[@class='hd']/a/@href").get()
#             title = li.xpath(".//div[@class='hd']/a/span[1]/text()").get()
#             yield scrapy.Request(
#                 href,
#                 callback=self.parse_detail,
#                 meta={"title": title}
#             )
#
#     def parse_detail(self, response):
#         director = response.xpath('//*[@id="info"]/span[1]/span[2]/a/text()').get()
#         summary =  response.xpath('//div[@id="link-report-intra"]/span[@property="v:summary"]/text()').get()
#         yield DoubanItem(
#             title=response.meta["title"],
#             director=director,
#             summary=summary
#         )
