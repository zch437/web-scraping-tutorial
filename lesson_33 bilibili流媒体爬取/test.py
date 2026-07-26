import requests

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'if-range': 'Fri, 17 Apr 2026 11:04:53 GMT',
    'origin': 'https://www.bilibili.com',
    'priority': 'u=1, i',
    'referer': 'https://www.bilibili.com/video/BV1gwQ3BGEjV/?spm_id_from=333.1007.tianma.4-2-12.click',
    'sec-ch-ua': '"Google Chrome";v="147", "Not.A/Brand";v="8", "Chromium";v="147"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'cross-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36',
}

response = requests.get(
    'https://b-baaa41hxj621cbm4cgw1bs90e7cts.edge.mountaintoys.cn:4483/upgcxcode/98/22/37497472298/37497472298-1-30216.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&deadline=1776453940&uipk=5&os=mcdn&og=ali&mid=0&oi=0x2409875ea0301001001f000000000679&trid=00002eb6fb4a775a492d818ac3ba85abbf3u&gen=playurlv3&nbs=1&platform=pc&upsig=d007cd09b889e34e3e0c7c04d520d826&uparams=e,deadline,uipk,os,og,mid,oi,trid,gen,nbs,platform&mcdnid=50051323&bvc=vod&nettype=0&bw=67366&lrs=46&prs=0&f=u_0_0&qn_dyeid=ab726c6b94465f140088553769e26d14&agrr=0&buvid=56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc&build=0&dl=0&orderid=0,3',
    headers=headers,
)
with open('1.mp4', 'wb') as f:
    f.write(response.content)

