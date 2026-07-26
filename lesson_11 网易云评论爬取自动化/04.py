'''
1. 打完断点之后，调试是否成功的断住了

2. {"rid":"R_SO_4_479598964","threadId":"R_SO_4_479598964","pageNo":"3","pageSize":"20","cursor":"1760777340337","offset":"0","orderType":"1","csrf_token":"df9a3fb556b47931eeec5c5eb9faac9b"}
    json字符串
   {"rid": "R_SO_4_479598964", "threadId": "R_SO_4_479598964", "pageNo": "3", "pageSize": "20", "cursor": "1760777340337", "offset": "0", "orderType": "1", "csrf_token": "df9a3fb556b47931eeec5c5eb9faac9b"}

   "123456"
   "123 456"

# import json
#
# a = {
#     "rid":"R_SO_4_479598964",
#     "threadId":"R_SO_4_479598964",
#     "pageNo":"3",
#     "pageSize":"20",
#     "cursor":"1760777340337",
#     "offset":"0",
#     "orderType":"1",
#     "csrf_token":"df9a3fb556b47931eeec5c5eb9faac9b"
# }
# s = json.dumps(a)  # js中   s = JSON.stringify(a)
# print(s)
# # {"rid": "R_SO_4_479598964", "threadId": "R_SO_4_479598964", "pageNo": "3", "pageSize": "20", "cursor": "1760777340337", "offset": "0", "orderType": "1", "csrf_token": "df9a3fb556b47931eeec5c5eb9faac9b"}
'''
import json
import subprocess
import requests

cookies = {
    'vinfo_n_f_l_n3': '3916ff44beb0c078.1.0.1757143646311.0.1757143808916',
    '_ga': 'GA1.1.303110697.1757770466',
    '_clck': '1l10bbd%5E2%5Efza%5E0%5E2082',
    '_ga_C6TGHFPQ1H': 'GS2.1.s1757770465$o1$g1$t1757770693$j60$l0$h0',
    '_iuqxldmzr_': '32',
    '_ntes_nnid': '1ee47c1a495259c0598a10bf662afb17,1757998978281',
    '_ntes_nuid': '1ee47c1a495259c0598a10bf662afb17',
    'NMTID': '00Onmu3maG4d-bidkIqvMR7jmYMoK0AAAGZUOeSwA',
    'WEVNSM': '1.0.0',
    'WNMCID': 'ixgtne.1757998979571.01.0',
    'WM_TID': 'xSejT%2BxV169FUVUARFLC0mdBuTqCwgVE',
    'sDeviceId': 'YD-QZLe%2FrgGqQ1ARxURVUaHgnYMn5zRcAzJ',
    'ntes_utid': 'tid._.GaFvf4nQEeZFB1EBBAKSwiZYi9jUcF2I._.0',
    '__snaker__id': 'QPd9674UKVC6UyD0',
    'ntes_kaola_ad': '1',
    '__csrf': 'df9a3fb556b47931eeec5c5eb9faac9b',
    'gdxidpyhxdE': 'Lr%5Cm7yjN0baYEslbOj70BUDx%2BaSZjyognN6TZ1qp4uNlg%2B7uwWfuXHxCZQ0koz%5CM6QC8Z87kvmw7Vq23kZMRAGPjo3tT0Za37oGUh6v95wvQOX8d9k9dPeixk7XVIMVownl8i2VoBNvmZKk2%2F4HeHBBnUv%2B5X5Qhd5gsHVfq52vpWnTA%3A1761309901295',
    '__csrf': '2e43ce8440e8205e4ff136f3bee8a999',
    'MUSIC_U': '00A6A69BA388EFF9FF603463A34052FA657123138702A5775E8A75E2BBE8E49E0814AACC357E7005C3F6BE0B9B8CCE2F34FA0F52FF11F21A892879D4B86B204FF69C20FEAA5239B90F3688D110A90F195A07B6432F29A3FD654CD91A34291DEE2DF4304B30FE2620A8E985679290983FD5F10427790F8AF4D8A6B515D20B37FB4BAFAC033F3D1F4CC49E66AA60E38F4C52704336694DB87DAAA5AAB16077972A982A24FE077C5C7CCE452DEB5BFFB3B267B4D5F5CD5414B3B14FAC60DA9EF8FEC0FF31B19D04F09263BF9BF643A46A14354CEEADEA26BB1C12CDEE4C4E9B6279BE90B82A2AD96682386EABA636B26A7CF1802D226CC46DA59C41F65C836BEE9D930B229DCC8CE609BCFF50DD0D52E40E89829B5D8AC419CDD30FD7A046422D0F16BD8DE34455B8D0DA9A369DD41E6C6394EDB2AF078FBBE219C9659033549885544E0F77B51B64AEE79965065357C4FE7222DC8CC181E7602CBF88AD2760EC257045DA826950875488D84B8CB45F3173C694A5314567ACD1353A3290C9C979E9BF30B78FC78F5577F1F3CCDBF79B9823A6',
    'WM_NI': '0%2Fqh5Zr05FWZOBbYWHnGavPVTEWByHTGF5kG6B7ZiDBNYQLgdqbJHNdpaoyxaG%2B%2FiCo%2FJ%2FKId96xu2l5ZmkE4nuWVD0rFl5a2pyyMGqU5qW99Dpf9RvvjqwvTDTFSrJxaEk%3D',
    'WM_NIKE': '9ca17ae2e6ffcda170e2e6eed6ef33f2969fd2f63bf4ef8eb6d14b929b8badd77393b8a8b7b56ae9abc0b3dc2af0fea7c3b92af4f1bf89b852b2f0fba7d6528d9eaebad644ae99af97d35e989b99a3fc4498998ad6ea4df69ef9bbec50829297b2cf6da8afaeabcb46a8b0af90fc74a399e5d0ec49adf186d0ca43a8e7fa99f83ab0eb968eea4ff8b2bbb8d550f4ae8a8db86bf2b0b79ad04db38bfb92d633fb9cc087bc5ab6aaa692f67e989c9ca7d27a8aa8afa6ea37e2a3',
    'JSESSIONID-WYYY': 'E9tVXgCZkBIzumU3MUSEAqvvWgwl05Ge64udhyVyESlIP9TsxYuO%2F3MbCqmMzSPdVj%2B6K8%2FZqtkVNTT5tibBXjE%2B%2FgqvOK%5Cn8Oig2K99SizwWnIm%5CV6esKwm%2Bli9%5ChkWnTz28IjrJlZvWwqQeog%5CSKn%5CJ%2FxXENjt0Y4HjXsOMKV%5C5441%3A1761570156119',
}

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'no-cache',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://music.163.com',
    'pragma': 'no-cache',
    'priority': 'u=1, i',
    'referer': 'https://music.163.com/song?id=479598964',
    'sec-ch-ua': '"Google Chrome";v="141", "Not?A_Brand";v="8", "Chromium";v="141"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36',
    # 'cookie': 'vinfo_n_f_l_n3=3916ff44beb0c078.1.0.1757143646311.0.1757143808916; _ga=GA1.1.303110697.1757770466; _clck=1l10bbd%5E2%5Efza%5E0%5E2082; _ga_C6TGHFPQ1H=GS2.1.s1757770465$o1$g1$t1757770693$j60$l0$h0; _iuqxldmzr_=32; _ntes_nnid=1ee47c1a495259c0598a10bf662afb17,1757998978281; _ntes_nuid=1ee47c1a495259c0598a10bf662afb17; NMTID=00Onmu3maG4d-bidkIqvMR7jmYMoK0AAAGZUOeSwA; WEVNSM=1.0.0; WNMCID=ixgtne.1757998979571.01.0; WM_TID=xSejT%2BxV169FUVUARFLC0mdBuTqCwgVE; sDeviceId=YD-QZLe%2FrgGqQ1ARxURVUaHgnYMn5zRcAzJ; ntes_utid=tid._.GaFvf4nQEeZFB1EBBAKSwiZYi9jUcF2I._.0; __snaker__id=QPd9674UKVC6UyD0; ntes_kaola_ad=1; __csrf=df9a3fb556b47931eeec5c5eb9faac9b; gdxidpyhxdE=Lr%5Cm7yjN0baYEslbOj70BUDx%2BaSZjyognN6TZ1qp4uNlg%2B7uwWfuXHxCZQ0koz%5CM6QC8Z87kvmw7Vq23kZMRAGPjo3tT0Za37oGUh6v95wvQOX8d9k9dPeixk7XVIMVownl8i2VoBNvmZKk2%2F4HeHBBnUv%2B5X5Qhd5gsHVfq52vpWnTA%3A1761309901295; __csrf=2e43ce8440e8205e4ff136f3bee8a999; MUSIC_U=00A6A69BA388EFF9FF603463A34052FA657123138702A5775E8A75E2BBE8E49E0814AACC357E7005C3F6BE0B9B8CCE2F34FA0F52FF11F21A892879D4B86B204FF69C20FEAA5239B90F3688D110A90F195A07B6432F29A3FD654CD91A34291DEE2DF4304B30FE2620A8E985679290983FD5F10427790F8AF4D8A6B515D20B37FB4BAFAC033F3D1F4CC49E66AA60E38F4C52704336694DB87DAAA5AAB16077972A982A24FE077C5C7CCE452DEB5BFFB3B267B4D5F5CD5414B3B14FAC60DA9EF8FEC0FF31B19D04F09263BF9BF643A46A14354CEEADEA26BB1C12CDEE4C4E9B6279BE90B82A2AD96682386EABA636B26A7CF1802D226CC46DA59C41F65C836BEE9D930B229DCC8CE609BCFF50DD0D52E40E89829B5D8AC419CDD30FD7A046422D0F16BD8DE34455B8D0DA9A369DD41E6C6394EDB2AF078FBBE219C9659033549885544E0F77B51B64AEE79965065357C4FE7222DC8CC181E7602CBF88AD2760EC257045DA826950875488D84B8CB45F3173C694A5314567ACD1353A3290C9C979E9BF30B78FC78F5577F1F3CCDBF79B9823A6; WM_NI=0%2Fqh5Zr05FWZOBbYWHnGavPVTEWByHTGF5kG6B7ZiDBNYQLgdqbJHNdpaoyxaG%2B%2FiCo%2FJ%2FKId96xu2l5ZmkE4nuWVD0rFl5a2pyyMGqU5qW99Dpf9RvvjqwvTDTFSrJxaEk%3D; WM_NIKE=9ca17ae2e6ffcda170e2e6eed6ef33f2969fd2f63bf4ef8eb6d14b929b8badd77393b8a8b7b56ae9abc0b3dc2af0fea7c3b92af4f1bf89b852b2f0fba7d6528d9eaebad644ae99af97d35e989b99a3fc4498998ad6ea4df69ef9bbec50829297b2cf6da8afaeabcb46a8b0af90fc74a399e5d0ec49adf186d0ca43a8e7fa99f83ab0eb968eea4ff8b2bbb8d550f4ae8a8db86bf2b0b79ad04db38bfb92d633fb9cc087bc5ab6aaa692f67e989c9ca7d27a8aa8afa6ea37e2a3; JSESSIONID-WYYY=E9tVXgCZkBIzumU3MUSEAqvvWgwl05Ge64udhyVyESlIP9TsxYuO%2F3MbCqmMzSPdVj%2B6K8%2FZqtkVNTT5tibBXjE%2B%2FgqvOK%5Cn8Oig2K99SizwWnIm%5CV6esKwm%2Bli9%5ChkWnTz28IjrJlZvWwqQeog%5CSKn%5CJ%2FxXENjt0Y4HjXsOMKV%5C5441%3A1761570156119',
}

params = {
    'csrf_token': 'df9a3fb556b47931eeec5c5eb9faac9b',
}

cursor = "-1"
for i in range(1, 5):
    result = subprocess.run(
        ["node", '04.js', str(i), cursor],
        capture_output=True,
        text=True,
        encoding='utf-8'
    )
    result = result.stdout.strip()
    data = json.loads(result)

    # data = {
    #     'params': 'XxqIX0lFb3ImGw5UipcwhJsGmbv9iTLrxPmfQxnHY4tbKKnO5u136gr1UTaoDlfSiXpjup5hMl817LickcF28JwmvRnpHqkTw8wOErySw/mju0OSpGYdEQEUXgXME7pvcijeHemPApIGW9N5Q6gtK3hjE6z/5QM7q5yD5LWaccBxSS8dbyjGqYUFn+QbrLmNLQYIz7E1EcrzNR3/90SY7847fWQLGdJcdMhs6uJWTC6vzgwXFWWN4I9VTQJF0+6R9wwcDESI9hY8QPzpnyaFEeb9RQrqe1pWyBk6HWwWXbx8NwOp3TfyV0mjuKV1FEn4oAdnEs37vu0LvnjjX68wbeX4899JsUKwlJJou0tiaPk=',
    #     'encSecKey': 'b7528fd2d6107947c7fe78819306ddc3d81e521ff1b660d6353501bafc5663e7ed1945e04b29829e1094b35f7e51e8fa7d84eaefbc72616f1810f1338b94234ff32105b50d53d0b82d4fe5f459a9f9b482c11a3af2fee7ae791cb6accd66f106e1982be34d90037e47275f0034c5776a371052dd621f449eb14b8fd142538e3a',
    # }

    response = requests.post(
        'https://music.163.com/weapi/comment/resource/comments/get',
        params=params,
        cookies=cookies,
        headers=headers,
        data=data,
    )
    r = response.json()
    comments = r['data']['comments']
    cursor = str(r['data']['cursor'])

    print('='*55,'第',i,'页','='*55,'START!')
    for comment in comments:
        print('用户：',comment['user']['nickname'])
        print('内容：',comment['content'])
        print('日期：',comment['time'])
        print('-'*30)
    print('=' * 10, '第', i, '页', '=' * 10, 'END!')
