import requests

# 请求头信息
headers = {
    "client": "4",
    "version": "7119.2",
    "channel": "oppo",
    "act-code": "1757772204",
    "act-timestamp": "1757772202",
    "pset": "1",
    "pseudo-id": "170595926505243",
    "device": "23117RK66C",
    "brand": "Redmi",
    "sdk": "32,12",
    "resolution": "900*1600",
    "dpi": "1.5",
    "timezone": "28800",
    "language": "zh",
    "cns": "10",
    "uuid": "1a493540-c93c-44b0-8844-498f6ce9a0a5",
    "User-Agent": "Mozilla/5.0 (Linux; Android 12; 23117RK66C Build/V417IR; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/101.0.4951.61 Safari/537.36",
    "battery-level": "0.91",
    "battery-state": "1",
    "caid": "170595926505243",
    "bssid": "02:00:00:00:00:00",
    "display-resolution": "900*1600",
    "scale": "1.5",
    "reach": "1",
    "syscmp-time": "1761899334000",
    "countrycode": "CN",
    "sysmemory": "5181943808",
    "sysdisksize": "134 GB",
    "is-hmos": "false",
    "terms-accepted": "1",
    "newbie": "0",
    "bootmark": "bc1adeff-5195-473b-abc7-4c293f31da62",
    "updatemark": "1756187525.736666618",
    "app-state": "0",
    "Content-Type": "application/x-www-form-urlencoded; charset=utf-8",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "Keep-Alive",
    "session-info": "kQlIQjIM8MjiP8IAUttdbv0vkwvzBSsnlBhTFx6S/aLuih/mm35xMse9Ur4yUjDaag5CogQ6g3A/oUg6/bhvGxtTPa7whvhRNP9uhb8bJaAWnwnIBDHurKyDl5fHXTvC",
    "Host": "api.douguo.net",
    "Content-Length": "164"
}

# POST数据
data = {
    "client": "4",
    "_session": "17635583693818d6a43e8fcb091d1",
    "author_id": "0",
    "_vs": "12100",
    "is_new_user": "1",
    "recall": "C_NEW_HOT",
    "sign_ran": "ddb5871e67397251d8d8e7c01e52a0b3",
    "code": "e6177da048147e42"
}

# 请求URL
url = "https://api.douguo.net/recipe/v2/detail/3343537"

# 发送POST请求
response = requests.post(url, headers=headers, data=data)

# 输出响应结果
print(response.json())
