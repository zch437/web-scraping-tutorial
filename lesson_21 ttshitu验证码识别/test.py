import base64
import json
import time
import requests

API_URL = "http://api.ttshitu.com"  # 支持HTTPS

def predict_base64(username, password, typeid, image_path, imageback_path=None, timeout=60, retries=3):
    """
    使用 JSON + Base64 提交识别请求。
    - 当类型需要两张图时（如：18 缺口识别、1029/2029 背景匹配旋转、1033 拖动拼图），传入 imageback_path。
    - 注意：HTTP 超时时间建议设置为 60 秒（见文档要求）。
    """
    with open(image_path, "rb") as f:
        b64_image = base64.b64encode(f.read()).decode()
    data = {"username": username, "password": password, "typeid": str(typeid), "image": b64_image}

    if imageback_path:
        with open(imageback_path, "rb") as fb:
            data["imageback"] = base64.b64encode(fb.read()).decode()

    for attempt in range(retries):
        resp = requests.post(f"{API_URL}/predict", json=data, timeout=timeout)
        result = resp.json()
        if result.get("success"):
            # 返回示例：{"result": "AXSZ", "id": "..."}
            return result["data"]
        msg = str(result.get("message", ""))
        # 人工不足/超时等情况重试，避免脚本卡死
        if any(x in msg for x in ["人工不足", "超时", "timeout", "请延长超时时间"]):
            time.sleep(2)
            continue
        return {"error": msg}
    return {"error": "重试仍失败"}


if __name__ == "__main__":
    # 直接用你本地现成的图片路径测试
    r1 = predict_base64(
        username="zch",
        password="Ff507813zc",
        typeid=3,
        image_path="下载 (1).png"  # 直接填你本地文件名，和脚本同目录直接跑
    )
    print("识别结果:", r1)