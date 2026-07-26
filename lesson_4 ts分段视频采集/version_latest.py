import json
import requests
import re

cookies = {
    '_did': 'web_935026201A948E8A',
    'safety_id': 'AAKQ194mLDGWunTMLtEiUxep',
    'lsv_js_player_v2_main': 'ca85g8',
    'csrfToken': 'd09ahdtg7Vmqa6Coa4tTlCni',
    'webp_supported': '%7B%22lossy%22%3Atrue%2C%22lossless%22%3Atrue%2C%22alpha%22%3Atrue%2C%22animation%22%3Atrue%7D',
    'Hm_lvt_2af69bc2b378fb58ae04ed2a04257ed1': '1774183093,1774183971,1774233599',
    'HMACCOUNT': '7D188CF0E132DD7A',
    'cur_req_id': '547352100527CF72_self_9a808999bc47592b0066fd5376f14000',
    'cur_group_id': '547352100527CF72_self_9a808999bc47592b0066fd5376f14000_0',
    'Hm_lpvt_2af69bc2b378fb58ae04ed2a04257ed1': '1774235156',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.acfun.cn/',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
}

# 1. 获取页面
response = requests.get('https://www.acfun.cn/v/ac48364891', cookies=cookies, headers=headers)
html = response.text

# 2. 提取并解析JSON
pattern = re.compile(r'window\.pageInfo = window\.videoInfo = (.+?});')
each_info = re.findall(pattern, html)[0]
video_info = json.loads(each_info)

# 3. 取出 ksPlayJson 并解析
ks_play_json_str = video_info["currentVideoInfo"]["ksPlayJson"]
ks_play_data = json.loads(ks_play_json_str)

# 4. 取最高清晰度（adaptationSet[0] 里的第一个 representation 就是最高清）
adaptation_set = ks_play_data["adaptationSet"][0]
representations = adaptation_set["representation"]
best_rep = representations[0]  # 最高清
best_m3u8_url = best_rep["url"]

print("最高清晰度 m3u8 URL:")
print(best_m3u8_url)