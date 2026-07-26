import requests

headers = {
    'accept': '*/*',
    'accept-language': 'zh-CN,zh;q=0.9',
    'if-range': 'Thu, 19 Mar 2026 15:55:09 GMT',
    'origin': 'https://www.bilibili.com',
    'priority': 'u=1, i',

    'referer': 'https://www.bilibili.com/video/BV1G5wQzQEtQ/?spm_id_from=333.1007.tianma.3-3-9.click',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'cross-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
}

response = requests.get(
    'https://b-baaac10nxz3a75cr81cljvml1d.edge.mountaintoys.cn:4483/upgcxcode/02/03/36758620302/36758620302-1-30016.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=&platform=pc&mid=0&deadline=1774007977&gen=playurlv3&uipk=5&trid=0000e4e1b166412b4c6095b0a49cf54ea43u&nbs=1&os=mcdn&og=cos&oi=0x2409875ea0301001001f000000000679&upsig=b59c050bfb887f22b7f11ca96314e22f&uparams=e,platform,mid,deadline,gen,uipk,trid,nbs,os,og,oi&mcdnid=50046093&bvc=vod&nettype=0&bw=376845&lrs=65&dl=0&f=u_0_0&qn_dyeid=b1503f91b13bd6de0066685969bd1a89&agrr=1&buvid=56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc&build=0&orderid=0,3',
    headers=headers,
)
with open("video_test.mp4", "wb") as f:
    f.write(response.content)