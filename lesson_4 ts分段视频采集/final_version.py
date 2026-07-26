import os
import time
import subprocess
from pprint import pprint
import json
import re

import requests

# ===================== 配置项 =====================
COOKIES = {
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

HEADERS = {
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

VIDEO_SAVE_DIR = 'video'
FINAL_VIDEO_NAME = 'final_video.mp4'
ACFUN_VIDEO_URL = 'https://www.acfun.cn/v/ac48364891'


# ===================== 核心函数 =====================
def get_best_m3u8_url():
    """获取最高清晰度的m3u8地址"""
    # 1. 获取视频页面
    response = requests.get(ACFUN_VIDEO_URL, cookies=COOKIES, headers=HEADERS, timeout=30)
    response.raise_for_status()
    html = response.text

    # 2. 提取并解析JSON
    pattern = re.compile(r'window\.pageInfo = window\.videoInfo = (.+?});')
    match_result = re.findall(pattern, html)
    if not match_result:
        raise Exception("未找到视频信息JSON")

    each_info = match_result[0]
    video_info = json.loads(each_info)

    # 3. 取出 ksPlayJson 并解析
    ks_play_json_str = video_info["currentVideoInfo"]["ksPlayJson"]
    ks_play_data = json.loads(ks_play_json_str)

    # 4. 取最高清晰度（按清晰度从高到低排序，第一个就是最高清）
    adaptation_set = ks_play_data["adaptationSet"][0]
    representations = adaptation_set["representation"]
    best_rep = representations[0]
    best_m3u8_url = best_rep["url"]

    print(f"✅ 获取到最高清晰度m3u8地址：\n{best_m3u8_url}")
    return best_m3u8_url


def download_and_merge_m3u8(m3u8_url):
    """
    直接通过ffmpeg下载并合并m3u8为MP4（跳过本地TS文件）
    核心优化：一步到位，无需临时文件
    """
    # 创建保存目录
    if not os.path.exists(VIDEO_SAVE_DIR):
        os.makedirs(VIDEO_SAVE_DIR)

    final_video_path = os.path.join(VIDEO_SAVE_DIR, FINAL_VIDEO_NAME)

    # 构建ffmpeg命令（直接处理m3u8流）
    ffmpeg_cmd = [
        'ffmpeg',
        '-headers', f"User-Agent: {HEADERS['user-agent']}\r\nReferer: {HEADERS['referer']}",  # 传递请求头
        '-i', m3u8_url,  # 直接输入m3u8地址
        '-c:v', 'copy',  # 视频流直接复制
        '-c:a', 'copy',  # 音频流直接复制
        '-bsf:a', 'aac_adtstoasc',  # 修复音频格式问题
        '-y',  # 覆盖已有文件
        '-hide_banner',  # 隐藏ffmpeg启动横幅
        '-loglevel', 'error',  # 只显示错误信息（精简输出）
        final_video_path  # 输出文件
    ]

    try:
        print(f"\n🚀 开始下载并合并视频，保存至：{final_video_path}")
        start_time = time.time()

        # 执行ffmpeg命令
        result = subprocess.run(
            ffmpeg_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding='utf-8'
        )

        if result.returncode == 0:
            cost_time = round(time.time() - start_time, 2)
            file_size = round(os.path.getsize(final_video_path) / 1024 / 1024, 2)
            print(f"\n🎉 视频下载合并完成！")
            print(f"📁 文件路径：{os.path.abspath(final_video_path)}")
            print(f"📊 文件大小：{file_size} MB")
            print(f"⏱️  耗时：{cost_time} 秒")
        else:
            raise Exception(f"ffmpeg执行失败：{result.stderr}")

    except FileNotFoundError:
        print("\n❌ 错误：未找到ffmpeg！")
        print("请先安装ffmpeg并添加到系统环境变量中，下载地址：https://ffmpeg.org/download.html")
    except Exception as e:
        print(f"\n❌ 处理失败：{str(e)}")


# ===================== 主程序 =====================
if __name__ == '__main__':
    try:
        # 1. 获取最高清m3u8地址
        best_m3u8_url = get_best_m3u8_url()

        # 2. 直接下载合并为MP4（一步到位）
        download_and_merge_m3u8(best_m3u8_url)

    except Exception as e:
        print(f"\n❌ 程序执行失败：{str(e)}")