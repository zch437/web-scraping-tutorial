import requests
import subprocess
import json
cookies = {
    'P_INFO': '19947349823|1771505294|1|phoenix_client|00&99|null&null&null#hun&430400#10#0|&0||19947349823',
    '_iuqxldmzr_': '32',
    '_ntes_nnid': '623a2f4762169253ea32c77d2aff9e47,1774614535715',
    '_ntes_nuid': '623a2f4762169253ea32c77d2aff9e47',
    'NMTID': '00OD5ZuRM1A5UXocUKejaCRmrUZd3IAAAGdL0TiGw',
    'WEVNSM': '1.0.0',
    'WNMCID': 'vhbfmu.1774614536897.01.0',
    'WM_TID': 'QpopFeypENZEBUBBBBbD5l2uMHT8ldSD',
    'sDeviceId': 'YD-LDMZIphzPP9BFxARRELCokm%2FcWDtnHPa',
    '__snaker__id': 'AMkK4XuyG8TcaxOg',
    'ntes_utid': 'tid._.BQNCW3530SpABgQUEUeDoxz%252BMXCsnWZV._.0',
    'ntes_kaola_ad': '1',
    'gdxidpyhxdE': '1sV26w8kNN07rryp7T%5CkbA%5CSD854nPoiCImdiTtY5KelSQ43xKyhzjcvMUU%2FfJjq7mtNHfcb7%2BvV66bWlQHJk6WYkEtx1%2BZvv0Gk7V14HubgmnybELAOTJg%5C4wYzVMmQ5Q6mfpvPx5hwE7tfzTAl8zrXwspPJHKK9Z1rfuZWuc5PziJO%3A1774780807105',
    'MUSIC_U': '00C23B45677FA1E7E7FB6D50B4DBAE97FD575621848E3FC0C72ACF836F39EA89F5A01B2F16F22B8C54C7B9467EB4B5DCF0F7612D89C2486EF98C5D453A87CCC91AB1E497E3FC2D371AD8C20D4B829A762E3B6AE60D560911F3A3341DD6B6BF725F3AE745766A6894635B010E38F01FAF5CEB27AF62DA87DF7FCC5B8D5E7EDB97638628A2CF0FDA161926514DEFBFA5D2D82F5A9FF5FECE5BCC7319A8C22F295F34D7BD4491E25967D4FCAAF88AEE093D2883517074C07DC66B596EE8077FDB7899684B528B025B5DD3FEBB3B66D131765E7F0322FAD59CC6232768CACC009E0701722126E53245B33973473241080169AB7FFD164529573F8DF49516598DF47C0E09750D4873A2AE1D1F05CDD1FA2DA438BEFBA1C5529FD49CEBEF2DE5BC289DBDC5B1E1402F79FC275E047ED9FBACC282FF9363F478380D77C90E78C2BEEC6698C971E4D77CE3F1C41B6FF8FC63120AE4BF4D3D824606D7F56C80F6A0A3ECBDAFEDB9BE602AF3178B2E773490F9C05057C87F9560489B1F815C9CBD708AD1BF179DFD7569D3D2F9CD957090CFF6FD1E6A0C49634A13223AE641098EAFCE7A072E',
    '__csrf': 'f31c762f9047cb4efd42ce23eb02c267',
    'JSESSIONID-WYYY': 'jgpQ6lFiNFQWk%2BxhvHlXVFWMp11MdPr3UNBfbejuoQblHZE7ZY8qDe9ZPsvPfde0Kz2J8njiVdCPeepdQVkHCN19RXzZ8za8%2FXbZ8VVjZhSiWNAbCvtdBeOb75GyJdSo7PaeJDl9Nkb%2BEmsAXaBTBplJfPPv3wjkDvWB6wKEx%5CMDFXVH%3A1774855020604',
    'Hm_lvt_1483fb4774c02a30ffa6f0e2945e9b70': '1774694449,1774697609,1774779899,1774853221',
    'HMACCOUNT': '7BD2AC601EA0EC1B',
    'WM_NI': 'TyRsMMvSYyyUPXaxZD1it9GrzI1Br0hQJNHtkhJ6YA606fCwZPkMxJTVfwEhLGrsJxisFaD7V5fYObNMtD098iyQDVZ1g9RGpHrw3zYXX9XGeSZUdTgj%2BZkemnaUz2w3N1g%3D',
    'WM_NIKE': '9ca17ae2e6ffcda170e2e6eed5cf4a96bb8ab3ce5ba8b48ba2d14f929e8a87c234f3aea7b0f873ade788d2ca2af0fea7c3b92a98a79e94d047b68d979afc5f9488af99d950f3b7bcdac67aba97ffa3f13cac8f86afcb80a9b886d7dc4bf6f0fa87c27d9a90a5aefb42988aaa98c8649099be94c974abad8a82c73d96ebaabace6a8e93bca5b333fcb7b7b2c75e9aefa9dad14db498be98b2729b8898dadb4da78d96b6e760a5b6e5bbea6fafb2afb6f93ab5ed82d2e637e2a3',
    'Hm_lpvt_1483fb4774c02a30ffa6f0e2945e9b70': '1774853240',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://music.163.com',
    'priority': 'u=1, i',
    'referer': 'https://music.163.com/song?id=479598964',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    # 'cookie': 'P_INFO=19947349823|1771505294|1|phoenix_client|00&99|null&null&null#hun&430400#10#0|&0||19947349823; _iuqxldmzr_=32; _ntes_nnid=623a2f4762169253ea32c77d2aff9e47,1774614535715; _ntes_nuid=623a2f4762169253ea32c77d2aff9e47; NMTID=00OD5ZuRM1A5UXocUKejaCRmrUZd3IAAAGdL0TiGw; WEVNSM=1.0.0; WNMCID=vhbfmu.1774614536897.01.0; WM_TID=QpopFeypENZEBUBBBBbD5l2uMHT8ldSD; sDeviceId=YD-LDMZIphzPP9BFxARRELCokm%2FcWDtnHPa; __snaker__id=AMkK4XuyG8TcaxOg; ntes_utid=tid._.BQNCW3530SpABgQUEUeDoxz%252BMXCsnWZV._.0; ntes_kaola_ad=1; gdxidpyhxdE=1sV26w8kNN07rryp7T%5CkbA%5CSD854nPoiCImdiTtY5KelSQ43xKyhzjcvMUU%2FfJjq7mtNHfcb7%2BvV66bWlQHJk6WYkEtx1%2BZvv0Gk7V14HubgmnybELAOTJg%5C4wYzVMmQ5Q6mfpvPx5hwE7tfzTAl8zrXwspPJHKK9Z1rfuZWuc5PziJO%3A1774780807105; MUSIC_U=00C23B45677FA1E7E7FB6D50B4DBAE97FD575621848E3FC0C72ACF836F39EA89F5A01B2F16F22B8C54C7B9467EB4B5DCF0F7612D89C2486EF98C5D453A87CCC91AB1E497E3FC2D371AD8C20D4B829A762E3B6AE60D560911F3A3341DD6B6BF725F3AE745766A6894635B010E38F01FAF5CEB27AF62DA87DF7FCC5B8D5E7EDB97638628A2CF0FDA161926514DEFBFA5D2D82F5A9FF5FECE5BCC7319A8C22F295F34D7BD4491E25967D4FCAAF88AEE093D2883517074C07DC66B596EE8077FDB7899684B528B025B5DD3FEBB3B66D131765E7F0322FAD59CC6232768CACC009E0701722126E53245B33973473241080169AB7FFD164529573F8DF49516598DF47C0E09750D4873A2AE1D1F05CDD1FA2DA438BEFBA1C5529FD49CEBEF2DE5BC289DBDC5B1E1402F79FC275E047ED9FBACC282FF9363F478380D77C90E78C2BEEC6698C971E4D77CE3F1C41B6FF8FC63120AE4BF4D3D824606D7F56C80F6A0A3ECBDAFEDB9BE602AF3178B2E773490F9C05057C87F9560489B1F815C9CBD708AD1BF179DFD7569D3D2F9CD957090CFF6FD1E6A0C49634A13223AE641098EAFCE7A072E; __csrf=f31c762f9047cb4efd42ce23eb02c267; JSESSIONID-WYYY=jgpQ6lFiNFQWk%2BxhvHlXVFWMp11MdPr3UNBfbejuoQblHZE7ZY8qDe9ZPsvPfde0Kz2J8njiVdCPeepdQVkHCN19RXzZ8za8%2FXbZ8VVjZhSiWNAbCvtdBeOb75GyJdSo7PaeJDl9Nkb%2BEmsAXaBTBplJfPPv3wjkDvWB6wKEx%5CMDFXVH%3A1774855020604; Hm_lvt_1483fb4774c02a30ffa6f0e2945e9b70=1774694449,1774697609,1774779899,1774853221; HMACCOUNT=7BD2AC601EA0EC1B; WM_NI=TyRsMMvSYyyUPXaxZD1it9GrzI1Br0hQJNHtkhJ6YA606fCwZPkMxJTVfwEhLGrsJxisFaD7V5fYObNMtD098iyQDVZ1g9RGpHrw3zYXX9XGeSZUdTgj%2BZkemnaUz2w3N1g%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eed5cf4a96bb8ab3ce5ba8b48ba2d14f929e8a87c234f3aea7b0f873ade788d2ca2af0fea7c3b92a98a79e94d047b68d979afc5f9488af99d950f3b7bcdac67aba97ffa3f13cac8f86afcb80a9b886d7dc4bf6f0fa87c27d9a90a5aefb42988aaa98c8649099be94c974abad8a82c73d96ebaabace6a8e93bca5b333fcb7b7b2c75e9aefa9dad14db498be98b2729b8898dadb4da78d96b6e760a5b6e5bbea6fafb2afb6f93ab5ed82d2e637e2a3; Hm_lpvt_1483fb4774c02a30ffa6f0e2945e9b70=1774853240',
}

params = {
    'csrf_token': 'f31c762f9047cb4efd42ce23eb02c267',
}
cursor = "-1"  # 初始游标

# 循环 5 页（1~5页）
for page in range(1, 6):
    result = subprocess.run(
        ["node", "4.js", str(cursor), str(page)],
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    result = result.stdout.strip()
    data = json.loads(result)

    response = requests.post(
        'https://music.163.com/weapi/comment/resource/comments/get',
        params=params,
        cookies=cookies,
        headers=headers,
        data=data,
    )
    r = response.json()

    # 安全判断
    if "data" not in r:
        print(f"❌ 第{page}页 请求失败")
        break

    comments = r['data']['comments']
    cursor = str(r['data']['cursor'])

    print('=' * 55, f'第 {page} 页', '=' * 55, 'START!')
    for comment in comments:
        print('用户：', comment['user']['nickname'])
        print('内容：', comment['content'])
        print('日期：', comment['time'])
        print('-' * 30)
    print('=' * 10, f'第 {page} 页', '=' * 10, 'END!\n')
# cursor = "-1"  # 固定
# page = 1       # 固定为1，你之前写成-1，接口不认
#
# result = subprocess.run(
#     ["node", "4.js", str(cursor), str(page)],  # 参数顺序：cursor, page
#     capture_output=True,
#     text=True,
#     encoding="utf-8"
# )
# result = result.stdout.strip()
# data = json.loads(result)
#
# response = requests.post(
#     'https://music.163.com/weapi/comment/resource/comments/get',
#     params=params,
#     cookies=cookies,
#     headers=headers,
#     data=data,
# )
#
# r = response.json()
#
# # 👇 必加：防止 KeyError: 'data'
# if "data" not in r:
#     print("❌ 请求失败，接口返回：", r)
# else:
#     comments = r['data']['comments']
#     print('=' * 55, '第 1 页', '=' * 55, 'START!')
#     for comment in comments:
#         print('用户：', comment['user']['nickname'])
#         print('内容：', comment['content'])
#         print('日期：', comment['time'])
#         print('-' * 30)
#     print('=' * 10, '第 1 页', '=' * 10, 'END!')
