import requests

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

params = {
    'agrr': '1',
    'build': '0',
    'buvid': '56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc',
    'bvc': 'vod',
    'bw': '65674',
    'deadline': '1774007977',
    'dl': '0',
    'e': 'ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=',
    'f': 'u_0_0',
    'gen': 'playurlv3',
    'lrs': '65',
    'mcdnid': '50046172',
    'mid': '0',
    'nbs': '1',
    'nettype': '0',
    'og': 'hw',
    'oi': '0x2409875ea0301001001f000000000679',
    'orderid': '0,3',
    'os': 'mcdn',
    'platform': 'pc',
    'qn_dyeid': 'b1503f91b13bd6de0066685969bd1a89',
    'sign': '5aa649',
    'traceid': 'trdsiOfnMrnnhE_0_e_N',
    'uipk': '5',
    'uparams': 'e,oi,trid,os,og,nbs,platform,gen,mid,deadline,uipk',
    'upsig': '3704e9c08314935660250016e10e54ef',
}

response = requests.get(
    'https://xy123x184x54x141xy.mcdn.bilivideo.cn:8082/v1/resource/36758620302-1-30216.m4s',
    params=params,
    headers=headers,
)
with open("test.mp4", "wb") as f:
    f.write(response.content)