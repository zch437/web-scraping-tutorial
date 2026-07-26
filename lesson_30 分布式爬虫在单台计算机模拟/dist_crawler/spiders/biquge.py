from scrapy_redis.spiders import RedisSpider


class BiqugeSpider(RedisSpider):
    name = 'biquge'
    redis_key = 'biquge:start_urls'

    def parse(self, response):
        print("\n" + "=" * 50)
        print("✅ 分布式爬虫成功！")
        print("🔗 网址:", response.url)
        print("✅ 状态码:", response.status)
        print("📌 页面长度:", len(response.text))
        print("=" * 50 + "\n")

        yield {
            'url': response.url,
            'status': response.status,
            'success': True
        }