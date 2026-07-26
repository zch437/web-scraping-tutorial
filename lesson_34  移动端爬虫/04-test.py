import requests
import json

# 请求头信息
headers = {
    "X-SS-STUB": "4EA814AD4FE39F9E82F3536834E3EC5D",
    "Accept-Encoding": "gzip",
    "Accept": "application/json; charset=utf-8,application/x-protobuf",
    "X-Xs-From-Web": "0",
    "X-SS-REQ-TICKET": "1763559159240",
    "x-reading-request": "1763559159241-1926486078",
    "x-vc-bdturing-sdk-version": "3.7.2.cn",
    "comment-source": "1",
    "server-channel": "4",
    "lc": "101",
    "sdk-version": "2",
    "passport-sdk-version": "50564",
    "x-tt-store-region": "cn-hn",
    "x-tt-store-region-src": "did",
    "User-Agent": "com.dragon.read/68532 (Linux; U; Android 12; zh_CN; 23117RK66C; Build/V417IR;tt-ok/3.12.13.4-tiktok)",
    "X-Ladon": "aR3G9A==",
    "X-Khronos": "1763559156",
    "X-Soter": "AAEAAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA",
    "X-Argus": "9MYdaQ==",
    "X-Gorgon": "0404c069440093271d8d247c90e20855dc6509ff8038a1bac4ac",
    "X-Helios": "51lbGGMeWwLoUqjgPi3hfCc6fZqx9nGK8dRCkOP4U/t9d6vd",
    "X-Medusa": "8MYdaeapnRwSQ69fTC2Zo9YNXoEfHwABM5m6GjMvEdkMGpDbDlOIAGeIZ1lJggLFlT5m+CYVJa5rwdZVVM4KlLb665iPyNcVRe8q6CTamAZRuOwd1ugdxHk2t9nAlxTB68UDOSxXoS20lXxzNV7P7WkAEi8Pl/2wyNszDFHYUSQmT1uVyOnsX1WACp5THuC8uqxg1nMdzl6F8xBbxG6sOE2QMvNdW+1FApyIWJNvrM+atZNG6eQS4fjeXS4FzUX/IUYWKJDfFghCFL8t064dqpJT4n+WvlIt9GiFG2sbKIUOjaXAw9GFxTPPJpR2SIIHrRyG+LuhkVxo+qwcCfC3mJQZTx+s4yt0lN0L+GmI2R8zfzpacer8ND25XTjwejRY/86TF/az96vElNxczDDIchKt2FwrMGl7C2jHF+joYEmJzf7d6rr+bTFrvjm/ycKsbimnkuuyTbSJ/G7Vlx44ViMNAWNGDqXef28tfGflkzTJkj4jjmkePuQoHaZ0Wj3wg90grg9hsiT/BLcKlnyjI81qKQNATI+M1AJomFm8djUkx/UNncT9nJ5ioqjXL4U4c3vvrlQOjygAlxSmMxe4p3QhKTDUeASEB1nW4ewvHt2wzy7wDswLvx9ap6SOXZCpXlyN0iapVTCOYyH+u9OxaaDskPjPFqM6PDB7Agx+vQ6/M/Kq79Htjds8KDcnPz9hWvlNngtF6P6/Zl6gRAawH2BfbunfJ0Fhtw3TWrlub4rt2XICZAApTgkyAW6SE7tqrOL+K6FXRkkCQIn6e/gOOWdsZH9nCguiEyKWKdonvrXCnZXQ35h/ZWPjOdGc6ORALg5d90H3A785yawxEEmrSydylt8bFTwjXb7TAAtMv+nWiC5+qxJjBdUoB/ExMzc+SJm5xZwDvDrl7hFr48/SvY8QvkY8MObiScPVGh9OYjZyYVPR3pro4CnWwTon6n36eBrjxYFCivX1ee1R+s22aDwj/puBVqCIFPPM0tewNONcLkfUtbEyhuZSDFmZYD/H5wOUd3UCdAU4LU0tl/f//5f3/7sNBQ==",
    "Content-Type": "application/json; charset=utf-8",
    "Content-Length": "343",
    "Host": "api5-normal-sinfonlineb.fqnovel.com",
    "Connection": "Keep-Alive",
    "Cookie": "store-region=cn-hn; store-region-src=did; install_id=2499648768452009; ttreq=1$c7cec3f664fae00da62c26d100e251100ea2e7a1; odin_tt=cbe5735f53ee015e0a021cb0cbf66d2771146b43f4e601a9ec2c064c7242765458fb483f642431a8f62d7a947b1303baf87333f4989fa2577e1313c6a59b739f0b7b442a0e585e581b931ca6089f3c1a"
}

# URL参数
params = {
    "aid": "1967",
    "compliance_status": "0",
    "iid": "2499648768452009",
    "device_id": "2499648768447913",
    "ac": "wifi",
    "channel": "43536071a",
    "app_name": "novelapp",
    "version_code": "68532",
    "version_name": "6.8.5.32",
    "device_platform": "android",
    "os": "android",
    "ssmix": "a",
    "device_type": "23117RK66C",
    "device_brand": "Redmi",
    "language": "zh",
    "os_api": "32",
    "os_version": "12",
    "manifest_version_code": "68532",
    "resolution": "1600*900",
    "dpi": "240",
    "update_version_code": "68532",
    "_rticket": "1763559159222",
    "host_abi": "armeabi-v7a",
    "dragon_device_type": "phone",
    "pv_player": "68532",
    "need_personal_recommend": "1",
    "player_so_load": "1",
    "is_android_pad_screen": "1",
    "rom_version": "V417IR release-keys",
    "cdid": "4e96efc4-2a1d-43f5-bdda-06b4032f3594"
}

# POST数据
data = {
    "business_param": {
        "book_id": "7501902210347830334",
        "end_offset_time": 0,
        "item_count": 0,
        "max_item_count": 0,
        "need_count": False,
        "para_index": 0,
        "read_item_count": 0,
        "req_type": 0,
        "start_offset_time": 0,
        "playlet_item_duration": 0
    },
    "comment_source": 1,
    "comment_type": 2,
    "count": 3,
    "group_id": "7501902210347830334",
    "group_type": 1,
    "server_channel": 4,
    "sort": 1
}

# 请求URL
url = "https://api5-normal-sinfonlineb.fqnovel.com/novel/commentapi/comment/list/7501902210347830334/v1"

# 发送POST请求
response = requests.post(url, headers=headers, params=params, data=json.dumps(data))

# 输出响应结果
print(response.text)
