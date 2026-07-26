'''
通过playwright的话，登录状态会保存，可以继续后续的访问其他页面
如果说是纯代码形式，要解决就是登录状态保存的问题

'''
from ddddocr import DdddOcr
import requests
session = requests.session()
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}
# 验证码图片的请求
r1 = session.post('https://api.kol.cn/api/auth/captcha/generate',  headers=headers)
print(r1.json())
# 图片token
captcha_token = r1.json()['data']["captcha_token"]
# 图片地址
src = r1.json()['data']['src']
# 图片请求
r_img = requests.get(src,headers= headers)
# with open('captcha.png', 'wb') as f:
#     f.write(r_img.content)
# 图片验证码的识别
ocr = DdddOcr(show_ad=False)
text = ocr.classification(r_img.content)

# 登录请求的发送
json_data = {
    "mobile": "15575127515",
    "device": "pc",
    "password": "15575127515",
    "captcha_token": captcha_token,
    "captcha": text,
    "identity": "advertiser"
}
r2 = session.post('https://api.kol.cn/api/auth/authenticate',headers= headers, json=json_data)
print(r2.json())

# r3 = session.get("https://i.kol.cn/#home", headers=headers)
# print(r3.text)

# headers = {
#     'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
#     'accept-language': 'zh-CN,zh;q=0.9',
#     'cache-control': 'no-cache',
#     'pragma': 'no-cache',
#     'priority': 'u=0, i',
#     'referer': 'https://i.kol.cn/login',
#     'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
#     'sec-fetch-dest': 'document',
#     'sec-fetch-mode': 'navigate',
#     'sec-fetch-site': 'same-origin',
#     'sec-fetch-user': '?1',
#     'upgrade-insecure-requests': '1',
#     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
#     # 'cookie': 'utm_fv=https://i.kol.cn/login; AGL_USER_ID=d0bf153f-9158-46c2-938e-37f946cea44b; remember_account=15575127515; newLogin=true',
# }
#
# response = requests.get('https://i.kol.cn/login', headers=headers)
# print(response)
# response.encoding = response.apparent_encoding
# print(response.text)



# 图片验证码有个token，但是这个token不是固定的（或者说固定之后不行，会过期），所以得从页面中获取
# headers = {
#     'accept': '*/*',
#     'accept-language': 'zh-CN,zh;q=0.9',
#     'cache-control': 'no-cache',
#     'content-type': 'application/json;charset=UTF-8',
#     'origin': 'https://i.kol.cn',
#     'platform': 'xinmeibao',
#     'pragma': 'no-cache',
#     'priority': 'u=1, i',
#     'referer': 'https://i.kol.cn/',
#     'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
#     'sec-ch-ua-mobile': '?0',
#     'sec-ch-ua-platform': '"Windows"',
#     'sec-fetch-dest': 'empty',
#     'sec-fetch-mode': 'cors',
#     'sec-fetch-site': 'same-site',
#     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
#     'x-identity': 'advertiser',
# }
# data = {
#     'mobile': '15575127515',
#     'device': 'pc',
#     'password': '15575127515',
#     'captcha_token': 'BIF3geRmoQNHs6VWo3FZ60QmBlMibrtjnpSC3oiF',
#     'captcha': '7310',
#     'identity': 'advertiser',
# }
# session = requests.session()
#
# #登录
# response = session.post('https://api.kol.cn/api/auth/authenticate', headers=headers, json=data)
# print(response)
# print(response.json())

