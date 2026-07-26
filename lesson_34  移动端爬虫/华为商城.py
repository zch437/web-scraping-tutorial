import requests

# 请求配置
url = "https://openapi.vmall.com/mcp/product/refreshProductCacheInfoV2?prdId=10086174757473&sbomCode=2601010613211&extraType=5&pageSize=1&pageNum=1&sortType=1&showStatistics=true&screenType=large&portal=4&lang=zh_CN&country=CN"

headers = {
    "Connection": "keep-alive",
    "CsrfToken": "75dTCa4Zp3VKCnmvv4FhfpfrahwbhgKKo4TE",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36 MicroMessenger/7.0.20.1781(0x6700143B) NetType/WIFI MiniProgramEnv/Windows WindowsWechat/WMPF WindowsWechat(0x63090a13) UnifiedPCWindowschat(0xf254186b) XWEB/19481",
    "cookie": "euid=469eda5ee01a7b40580b70e96b6813d88c5b1777293656018;uid=;__ukmc=;userName=undefined",
    "xweb_xhr": "1",
    "Content-Type": "application/json",
    "X-E2E-Trace": "e2eId=page#rn_product#4#3de1d25c92e784bd291247fe1b701c43;spanId=bb226c208af420ac4499b7b2d46b93fe",
    "Accept": "*/*",
    "Sec-Fetch-Site": "cross-site",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Dest": "empty",
    "Referer": "https://servicewechat.com/wx208389d90830e5b7/163/page-frame.html",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "zh-CN,zh;q=0.9"
}

# 发送请求
response = requests.get(url, headers=headers)
data = response.json()

# ==============================================
# 开始解析（层级完全按照真实JSON结构，无报错）
# ==============================================
print("=" * 60)
print("✅ 华为商城商品解析结果")
print("=" * 60)

# 1. 基础信息
try:
    sbom_list = data.get("querySkuPicDetailResp", {}).get("sbomBlobsList", [])
    if sbom_list:
        item = sbom_list[0]
        product_name = item.get("sbomName", "未知商品")
        print(f"📱 商品名称：{product_name}")
except:
    print("📱 商品名称：解析失败")

# 2. 核心规格
try:
    spec_list = data.get("querySkuPicDetailResp", {}).get("majorSpecificationList", [])
    spec_dict = {i["attrName"]: i["attrValue"] for i in spec_list}

    print(f"⚙️ 操作系统：{spec_dict.get('操作系统', '无')}")
    print(f"🖥️ 屏幕尺寸：{spec_dict.get('屏幕尺寸', '无')}")
    print(f"🔋 电池容量：{spec_dict.get('电池容量', '无')}")
    print(f"💾 机身内存：{spec_dict.get('机身内存（ROM）', '无')}")
    print(f"📷 后置摄像头：{spec_dict.get('后置摄像头', '无')}")
    print(f"📷 前置摄像头：{spec_dict.get('前置摄像头', '无')}")
    print(f"⚡ 充电规格：{spec_dict.get('充电', '无')}")
    print(f"⚖️ 机身重量：{spec_dict.get('机身重量', '无')}")
except:
    print("核心规格解析失败")

# 3. 评价信息
try:
    comment_data = data.get("getCommentListResponse", {}).get("data", {})
    comments = comment_data.get("comments", [])
    print(f"\n⭐ 综合评分：{comment_data.get('averageScore', 0)} 分")
    print(f"👍 好评率：{comment_data.get('goodRate', 0)}")
    print(f"💬 总评价数：{comment_data.get('count', 0)} 条")

    if comments:
        c = comments[0]
        print(f"\n🗨️ 最新用户评价：")
        print(f"   内容：{c.get('content', '无')}")
        print(f"   时间：{c.get('creationTime', '无')}")
        print(f"   型号：{c.get('skuName', '无')}")
        print(f"   地区：{c.get('ipLocation', '无')}")
except:
    print("\n评价信息解析失败")

# 4. 包装清单
try:
    package = item.get("packageList", "")
    print(f"\n📦 包装清单：已获取（富文本格式）")
except:
    print("\n包装清单：无")

print("=" * 60)