import requests
import re
import json
import subprocess

cookies = {
    'HWWAFSESID': '9101282dec5b2ddcab',
    'HWWAFSESTIME': '1774584394048',
    'Hm_lvt_bbe853b61e20780bcb59a7ea2d051559': '1774584397',
    'HMACCOUNT': '7BD2AC601EA0EC1B',
    'Hm_lpvt_bbe853b61e20780bcb59a7ea2d051559': '1774585448',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
}

response = requests.get('https://www.qtfm.cn/channels/322795/', cookies=cookies, headers=headers)
html = response.text

result = re.search(r'window.__initStores=(\{.*\})\s*<\/script>', html, re.S)
if result:
    data = json.loads(result.group(1))
    cid = data["AlbumStore"]["cid"]
    plist = data["AlbumStore"]["plist"]

    for index, item in enumerate(plist):
        audio_id = str(item["id"])
        title = item["title"]

        try:
            # 调用 FM.js 并传参
            result = subprocess.run(
                ["node", "FM.js", cid, audio_id],
                capture_output=True,
                text=True,
                encoding="utf-8"
            )
            final_url = result.stdout.strip()
            print(f"[{index+1}] {title}")
            print(f"音频ID：{audio_id}")
            print(f"播放地址：{final_url}")
            print("-" * 60)
        except Exception as e:
            print(f"[{index+1}] {title} | 生成失败：{e}")
else:
    print("未匹配到数据")