from pprint import pprint
import requests
from lxml import etree

cookies = {
    'leftMenuLastMode': 'COLLAPSE',
    'cna': 'sBhMIkK15j8CAW8c+e1dviks',
    'mtop_partitioned_detect': '1',
    '_m_h5_tk': 'cb8dd60ea288748d56c672d578bb41e7_1774536760651',
    '_m_h5_tk_enc': '35a719c0e6d788c851c45e2b66f43e5e',
    'xlly_s': '1',
    'plugin_home_downLoad_cookie': '%E4%B8%8B%E8%BD%BD%E6%8F%92%E4%BB%B6',
    'leftMenuModeTip': 'shown',
    '_user_vitals_session_data_': '{"user_line_track":true,"ul_session_id":"uj4jd21u03","last_page_id":"detail.1688.com%2Ftfm7n0mu8d"}',
    'taklid': '5de010ce56ea4e63acc92a2855a47ead',
    'isg': 'BGxsut5XKfrp7z3GXC3wIz4NPUqeJRDPFPBmCcateJe60Qzb7jXgX2Jw85np2Ugn',
    'tfstk': 'goR-CzNoMmmkoCljX7DDtxIYqOgcpxYzZ38_tMjudnKv5FrldT_QlrsvYgXlNBp49F8eZ45nz_8PT6iijfVpzU5FUwmWaQCflNYbFM6SnsONrCotjfcMzY_PtEiMEqivAwQgO665V-af0we7dWtChS_Fc7_QNwZjkwSfO7N5Rtsf-Nz5O6tBlqQFcM1CFHTjkwSfAj5m-iwFAWpXbOzEZ82Qa7RAyTILtgNpInNGpGTfDWi6KaEFfUsYOWs_lwk6kUm8_EfyOhQMqjNJXeTwdtdLccIeMEOWdEr-l1LvndXJH0NdmQbdC66YRWTvPiXfr1G_DZJXrpOy2yFCzQAGpGWxRWWhGCX6C3UE7E15RHWwtcPPVeTw_dftwl7JhFCA4IAM6FOLjGQ3Fq3YLJW5uaW4uhhh5v7RkG0-KJyFnA_Ajq3YLJW5uZIioCeULtD1.',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.bing.com/',
    'sec-ch-ua': '"Chromium";v="146", "Not.A.Brand";v="24", "Microsoft Edge";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'cross-site',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
}

# 请求页面
response = requests.get('https://www.1688.com/', cookies=cookies, headers=headers)
html = etree.HTML(response.text)

# 获取所有商品卡片
cards = html.xpath("//div[contains(@class, 'offer-card-container')]")
print(f"✅ 成功抓取到商品总数：{len(cards)}")
print("-" * 80)

# ========== 核心修改1：切片忽略前10个，从第11个开始 ==========
for index, card in enumerate(cards[10:], 11):  # cards[10:] 跳过前10个，序号从11开始

    # 商品名称
    name = card.xpath(".//span[@class='offer-title']/text()")
    name = name[0].strip() if name else "无"

    # 商品图片
    img_url = card.xpath(".//img[@class='main-img']/@src")
    img_url = img_url[0].strip() if img_url else "无"

    # 价格提取
    price_wrap = card.xpath(".//div[@class='price-wrap']")
    if price_wrap:
        s1 = price_wrap[0].xpath("string(.//span[1])").strip()
        s2 = price_wrap[0].xpath("string(.//span[2])").strip()
        s3 = price_wrap[0].xpath("string(.//span[3])").strip()
        price = s2 + s3
    else:
        price = "无"

    # 销量
    sales = card.xpath(".//div[contains(@class,'price-other-item')]/text()")
    sales = sales[0].strip() if sales else "无"

    # 服务信息
    service_items = card.xpath(".//div[@class='service-item']/div/text()")
    collect = service_items[0].strip() if len(service_items) > 0 else "无"
    peer_buy = service_items[1].strip() if len(service_items) > 1 else "无"

    # ========== 核心修改2：提取 厂家名称 ==========
    # 先定位 a 标签 class="company-wrap" → 再取里面 span 公司名
    factory_name = card.xpath(".//a[contains(@class,'company-wrap')]//span[@class='company-name']/text()")
    factory = factory_name[0].strip() if factory_name else "无"

    # 输出
    print(f"📌 第 {index} 个商品")
    print(f"产品名称：{name}")
    print(f"商品图片：{img_url}")
    print(f"销售价格：{price}")
    print(f"商品销量：{sales}")
    print(f"同行采购：{peer_buy}")
    print(f"生产厂家：{factory}")  # 这里输出你要的厂家名
    print("-" * 80)