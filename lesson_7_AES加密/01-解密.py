'''

python得到的加密数据怎么给node？
    - 用subprocess执行node，通过命令行参数进行传递

node解密之后的json文本怎么给python？
    - node中只需要正常的console.log()打印
    - python中捕获subprocess的输出

'''
import json
import subprocess

import requests

def req(pg):
    url = f"https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list?pg={pg}&pgsz=15&total=450"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
    }
    response = requests.get(url,headers=headers)
    return response.text

for i in range(5):
    # 获取加密数据
    data = req(i)
    # 运行node解密代码
    r = subprocess.run(
        ['node','01-解密.js',data],
        capture_output=True, # 捕获输出结果
        text=True, # 指定输出结果为字符串
        encoding='utf-8',# 指定输出的编码
    )
    result = json.loads(r.stdout)['data']['list']
    for item in result:
        print(item['QY_NAME'])
        print(item['QY_ORG_CODE'])
        print(item['QY_FR_NAME'])
        print('='*50)
