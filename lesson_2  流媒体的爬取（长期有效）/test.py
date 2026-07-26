import json
import re
from pprint import pprint

import requests

cookies = {
    '_uuid': '7E5CAE75-8A3E-886A-E7B4-CCAE7F2E108EC26447infoc',
    'buvid_fp': '3d7540e0cdfc97ba4824e944815e1e23',
    'buvid3': '56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc',
    'b_nut': '1767032826',
    'CURRENT_QUALITY': '0',
    'rpdid': '0zbfVGat9D|1hCcJEhFs|2S|3w1VSxOU',
    'bili_ticket': 'eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzQyNTk5NjIsImlhdCI6MTc3NDAwMDcwMiwicGx0IjotMX0.PzjYs_y2SjLQaMulDIcdhNdEKe3LiT4wJuW0Z0AAutY',
    'bili_ticket_expires': '1774259902',
    'buvid4': '4D43BC50-85F7-E23B-6A45-E062EFC62AFG64004-026032017-4JlOJ+1efY0zeChsk9PR6tXuaoKDKW22y5Q/W+e2Dmk%3D',
    'bmg_af_switch': '1',
    'bmg_src_def_domain': 'i0.hdslb.com',
    'home_feed_column': '4',
    'browser_resolution': '1315-932',
    'CURRENT_FNVAL': '4048',
    'sid': '4nippqdl',
    'b_lsid': '1663A9FE_19D0F33CBFF',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.bilibili.com/',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    # 'cookie': '_uuid=7E5CAE75-8A3E-886A-E7B4-CCAE7F2E108EC26447infoc; buvid_fp=3d7540e0cdfc97ba4824e944815e1e23; buvid3=56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc; b_nut=1767032826; CURRENT_QUALITY=0; rpdid=0zbfVGat9D|1hCcJEhFs|2S|3w1VSxOU; bili_ticket=eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzQyNTk5NjIsImlhdCI6MTc3NDAwMDcwMiwicGx0IjotMX0.PzjYs_y2SjLQaMulDIcdhNdEKe3LiT4wJuW0Z0AAutY; bili_ticket_expires=1774259902; buvid4=4D43BC50-85F7-E23B-6A45-E062EFC62AFG64004-026032017-4JlOJ+1efY0zeChsk9PR6tXuaoKDKW22y5Q/W+e2Dmk%3D; bmg_af_switch=1; bmg_src_def_domain=i0.hdslb.com; home_feed_column=4; browser_resolution=1315-932; CURRENT_FNVAL=4048; sid=4nippqdl; b_lsid=1663A9FE_19D0F33CBFF',
}

params = {
    'spm_id_from': '333.1007.tianma.2-3-6.click',
}

response = requests.get('https://www.bilibili.com/video/BV1nXNczeEJg/', params=params, cookies=cookies, headers=headers)
html = response.text
pattern = re.compile(r"window\.__playinfo__=(.+?)</script>")
json_str = pattern.findall(html)[0]
json_data = json.loads(json_str)

# 假设你的JSON数据已经解析为字典（如果是字符串先解析）
# json_str = "你的JSON字符串"
# data = json.loads(json_str)
data = json_data  # 替换为实际的JSON字典变量

# -------------------------- 提取最高分辨率视频baseUrl --------------------------
# 1. 获取所有视频流
video_streams = data["data"]["dash"]["video"]

# 2. 按分辨率高度降序排序（height越大分辨率越高）
sorted_video_streams = sorted(
    video_streams,
    key=lambda x: x["height"],  # 按高度排序
    reverse=True  # 降序（从高到低）
)

# 3. 取第一个（分辨率最高）的baseUrl
highest_res_video_url = sorted_video_streams[0]["baseUrl"]
print(f"最高分辨率视频地址: {highest_res_video_url}")
print(f"分辨率: {sorted_video_streams[0]['width']}x{sorted_video_streams[0]['height']}")

# -------------------------- 提取音频baseUrl --------------------------
# 音频流通常只有一个（或取第一个即可）
audio_streams = data["data"]["dash"]["audio"]
audio_url = audio_streams[0]["baseUrl"]
print(f"音频地址: {audio_url}")

headers = {
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Connection': 'keep-alive',
    'Origin': 'https://www.bilibili.com',
    'Referer': 'https://www.bilibili.com/video/BV1G5wQzQEtQ/?spm_id_from=333.1007.tianma.3-3-9.click',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}
r = requests.get(highest_res_video_url, headers=headers)
with open("video_test.mp4", "wb") as f:
    f.write(r.content)
    print("视频下载完成")
r = requests.get(audio_url, headers=headers)
with open("audio_test.mp3", "wb") as f:
    f.write(r.content)
    print("音频下载完成")
