import requests

cookies = {
    'sl-session': 'KnwoWozQ2WnAl0asRw39Rw==',
    'kg_mid': '94ae5cb0ff9fda8bd1e89ea8c46853a4',
    'kg_dfid': '3MqGF81g2Tq64cy0SV3kT5pr',
    'kg_dfid_collect': 'd41d8cd98f00b204e9800998ecf8427e',
    'ACK_SERVER_10015': '%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D',
    'cct': 'b149131f',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'if-modified-since': '2026-04-09 07:30:14',
    'priority': 'u=0, i',
    'referer': 'https://www.google.com.hk/',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'cross-site',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    # 'cookie': 'sl-session=KnwoWozQ2WnAl0asRw39Rw==; kg_mid=94ae5cb0ff9fda8bd1e89ea8c46853a4; kg_dfid=3MqGF81g2Tq64cy0SV3kT5pr; kg_dfid_collect=d41d8cd98f00b204e9800998ecf8427e; ACK_SERVER_10015=%7B%22list%22%3A%5B%5B%22bjlogin-user.kugou.com%22%5D%5D%7D; cct=b149131f',
}

response = requests.get('https://5sing.kugou.com/index.html', cookies=cookies, headers=headers)
print(response.text)