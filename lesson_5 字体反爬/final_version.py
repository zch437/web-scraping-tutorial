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
    'f': 'n',
    'commontopbar_new_city_info': '414%7C%E9%95%BF%E6%B2%99%7Ccs',
    'userid360_xml': '419C0DF0CC09883983903B04ED8FD531',
    'time_create': '1776918678169',
    'id58': 'CkwAkmnCEzwM56s4CahkAg==',
    'city': 'cs',
    '58home': 'cs',
    'commontopbar_ipcity': 'haikou%7C%E6%B5%B7%E5%8F%A3%7C0',
    '58tj_uuid': '24cab507-fed9-446c-9f96-b73013b860e8',
    'new_uv': '1',
    'utm_source': '',
    'spm': '',
    'init_refer': '',
    'als': '0',
    'sessionid': '12b250b8-3d50-4644-8211-2a4d1fa54066',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'referer': 'https://cs.58.com/',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
}

params = {'PGTID': '0d100000-0019-e1c5-7133-0546f9746d09', 'ClickID': '6'}

# ===================== 提取 base64 字体 =====================
def get_font_base64(html):
    pattern = re.compile(r'base64,([A-Za-z0-9+/=]+?)\'', re.S)
    return pattern.findall(html)[0]

# ===================== 【核心】内存解析字体，不写硬盘！！！=====================
def build_font_map_from_base64(b64_str):
    b64_str = re.sub(r'\s+', '', b64_str)
    font_data = base64.b64decode(b64_str)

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

        if res and res.isdigit() and len(res) == 1:
            font_map[char] = res
    return font_map

# ===================== 解密价格 =====================
def decode_price(encrypted_str, font_map):
    return ''.join([font_map.get(c, c) for c in encrypted_str])

# ===================== 主程序 =====================
if __name__ == '__main__':
    response = requests.get('https://cs.58.com/ershouche/', params=params, cookies=cookies, headers=headers)
    b64_data = get_font_base64(response.text)

    # 直接生成映射，不写文件 ✅
    font_map = build_font_map_from_base64(b64_data)

    html = etree.HTML(response.text)
    li_list = html.xpath('//li[@class="info"]')

    for li in li_list:
        name = li.xpath('.//span[@class="info_link"]/text()')[0].strip()
        encrypted_price = li.xpath('.//b[@class="info_price fontSecret"]/text()')[0]
        real_price = decode_price(encrypted_price, font_map)
        print(f'名称：{name} | 真实价：{real_price}万')