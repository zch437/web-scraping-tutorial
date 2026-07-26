import base64
import re
import requests
from lxml import etree
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
import ddddocr
import io

# 初始化 OCR
ocr = ddddocr.DdddOcr()

cookies = {
    '__jsluid_s': 'b5fe5d40a4c160b189e65d25d0bbbd18',
    'utm_source_first': 'PC',
    'utm_source': 'PC',
    'utm_campaign': 'PC',
    'adClose': 'true',
    'Hm_lvt_03465902f492a43ee3eb3543d81eba55': '1774411850',
    'HMACCOUNT': '7BD2AC601EA0EC1B',
    'adCloseOpen': 'true',
    'position': 'pc_search_flss',
    'Hm_lpvt_03465902f492a43ee3eb3543d81eba55': '1774412000',
    'bottom_banner': 'true',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'if-none-match': '"910e4-g79XhAeHm7xiA2hpxEliUDY/JSw"',
    'priority': 'u=0, i',
    'referer': 'https://www.shixiseng.com/',
    'sec-ch-ua': '"Chromium";v="146", "Not.A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
}

params = {
    'keyword': '互联网IT',
    'city': '全国',
    'type': 'intern',
    'from': 'menu',
}

# ===================== 核心：自动提取 + 拼接字体完整URL =====================
response = requests.get('https://www.shixiseng.com/interns', params=params, cookies=cookies, headers=headers)
html = response.text

# 正则提取动态字体路径
pattern = r'(/interns/iconfonts/file\?rand=[\d.]+)'
result = re.search(pattern, html)
font_path = result.group(1)
base_url = "https://www.shixiseng.com"
full_font_url = base_url + font_path  # 完整可访问的字体URL

# ===================== 以下完全保留你原来的代码、原理、数据处理方式 =====================
# 初始化 OCR
ocr = ddddocr.DdddOcr()


# ===================== 下载字体文件（使用自动拼接的URL） =====================
def get_font_from_url(url):
    font_resp = requests.get(url, headers=headers, cookies=cookies)
    return font_resp.content


# ===================== 【核心】内存解析字体，不写硬盘！！！=====================
def build_font_map_from_url(font_url):
    font_data = get_font_from_url(font_url)

    # 直接从内存读取字体 ✅ 超快
    buf = io.BytesIO(font_data)
    font = TTFont(buf)
    cmap = font['cmap'].getBestCmap()
    font_map = {}

    for code, _ in cmap.items():
        char = chr(code)
        img_size = 120
        img = Image.new("RGB", (img_size, img_size), "white")
        draw = ImageDraw.Draw(img)

        # 从内存加载字体，不读本地文件 ✅
        fnt_buf = io.BytesIO(font_data)
        fnt = ImageFont.truetype(fnt_buf, 80)

        text_bbox = draw.textbbox((0, 0), char, font=fnt)
        text_w = text_bbox[2] - text_bbox[0]
        text_h = text_bbox[3] - text_bbox[1]
        x = (img_size - text_w) // 2
        y = (img_size - text_h) // 2 - 8

        draw.text((x, y), char, font=fnt, fill="black")

        img_buf = io.BytesIO()
        img.save(img_buf, format="PNG")
        res = ocr.classification(img_buf.getvalue())

        if res:
            font_map[char] = res
    return font_map


# ===================== 统一解密函数 =====================
def decode_text(encrypted_str, font_map):
    return ''.join([font_map.get(c, c) for c in encrypted_str])


# ===================== 主程序 =====================
if __name__ == '__main__':
    # 生成字体映射
    font_map = build_font_map_from_url(full_font_url)

    HTML = etree.HTML(html)
    li_list = HTML.xpath('//*[@id="__layout"]/div/div[2]/div[2]/div[1]/div[1]/div[1]/div')

    for li in li_list:
        career = li.xpath('.//div[1]/div[1]/p[1]/a[1]/text()')[0]
        encrypted_salay = li.xpath('.//div[1]/div[1]/p[1]/span/text()')[0]
        company = li.xpath('.//div[1]/div[2]/p[1]/a/text()')[0]

        # 解密岗位名称 + 解密薪资
        real_career = decode_text(career, font_map)
        real_salary = decode_text(encrypted_salay, font_map)

        print(f'岗位：{real_career} | 真实薪资：{real_salary} | 公司：{company}')