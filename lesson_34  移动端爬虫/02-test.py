import requests

headers = {
    "Connection": "keep-alive",
    "CsrfToken": "t3pYR6o34mxmsMQBdjBQFBcIr2J5cFMeAYVv",
    "xweb_xhr": "1",
    "Cookie": "euid=a4cbc2cc26d4f34c696882e4803dab9143e51763556259641;uid=;__ukmc=;userName=hwsc;cartId=",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x63090a13) UnifiedPCWindowsWechat(0xf2541022) XWEB/16467",
    "userId": "",
    "Content-Type": "application/json",
    "X-E2E-Trace": "e2eId=page#rn_category#4#0528052323513e483f98bd04a408f5b9bc88;spanId=1231e223cb88234fb08a93bf828c0a8cd0c7",
    "CTX_UA": "VMall-WechatMP/1.25.9.300",
    "Accept": "*/*",
    "Sec-Fetch-Site": "cross-site",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Dest": "empty",
    "Referer": "https://servicewechat.com/wx208389d90830e5b7/155/page-frame.html",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "zh-CN,zh;q=0.9"
}
url = "https://openapi.vmall.com/mcp/content/getPageInfoListAsync?pageAlias=classifyPage&portal=4&lang=zh-CN&country=CN"

r = requests.get(url, headers=headers)
print(r.json())
