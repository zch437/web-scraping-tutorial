import json

import requests
import subprocess


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}

for pg in range(1, 5):
    response = requests.get(
        f'https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list?pg={pg}&pgsz=15&total=0',
        headers=headers,
    )
    data = response.text
    r = subprocess.run(
        ['node', '02-解密.js', data],
        capture_output=True,  # 捕获输出结果
        text=True,  # 指定输出结果为字符串
        encoding='utf-8',  # 指定输出的编码

    )
    result = json.loads(r.stdout)['data']['list']
    for item in result:
        print(item['QY_NAME'])
        print(item['QY_ORG_CODE'])
        print(item['QY_FR_NAME'])
        print('=' * 50)