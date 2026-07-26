import json
import re
import requests
import os
import subprocess
import time

# -------------------------- 1. 基础配置 --------------------------
cookies = {
    '_uuid': '7E5CAE75-8A3E-886A-E7B4-CCAE7F2E108EC26447infoc',
    'buvid_fp': '3d7540e0cdfc97ba4824e944815e1e23',
    'buvid3': '56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc',
    'b_nut': '1767032826',
    'CURRENT_QUALITY': '0',
    'rpdid': '0zbfVGat9D|1hCcJEhFs|2S|3w1VSxOU',
    'bili_ticket': 'eyJhbGciOiJIUzI1NiIsImtpZCI6InMwMyIsInR5cCI6IkpXVCJ9.eyJleHAiOjE3NzQyNTk5NjIsImlhdCI6MTc3NDAwMDcwMiwicGx0IjotMX0.PzjYs_y2SjLQaMulDIcdhNdEKe3LiT4wJuW0Z0AAutY',
    'bili_ticket_expires': '1774259902',
    'buvid4': '4D43BC50-85F7-E23B-6A45-E062EFC62AFG64004-026032017-4JlOJ+1efY0zeChsk9PR6tXuaoKDKW22y5Q/W+e2Dmk%3D',
    'bmg_af_switch': '1',
    'bmg_src_def_domain': 'i0.hdslb.com',
    'home_feed_column': '4',
    'browser_resolution': '1315-932',
    'CURRENT_FNVAL': '4048',
    'sid': '4nippqdl',
    'b_lsid': '1663A9FE_19D0F33CBFF',
}

# 页面请求头
page_headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'accept-language': 'zh-CN,zh;q=0.9',
    'cache-control': 'max-age=0',
    'priority': 'u=0, i',
    'referer': 'https://www.bilibili.com/',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'document',
    'sec-fetch-mode': 'navigate',
    'sec-fetch-site': 'same-origin',
    'sec-fetch-user': '?1',
    'upgrade-insecure-requests': '1',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
}

# 下载请求头（关键优化：Referer匹配当前视频，添加更多必要字段）
download_headers = {
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Connection': 'keep-alive',
    'Origin': 'https://www.bilibili.com',
    'Referer': 'https://www.bilibili.com/video/BV1nXNczeEJg/',  # 严格匹配视频页面
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'cross-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Google Chrome";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'Range': 'bytes=0-',  # 初始Range头
}

# 分段下载配置
CHUNK_SIZE = 4 * 1024 * 1024  # 4MB每段
VIDEO_TMP = "temp_video.m4s"
AUDIO_TMP = "temp_audio.m4s"
FINAL_VIDEO = "final_video.mp4"


# -------------------------- 2. 解析视频页面获取音视频URL --------------------------
def get_video_audio_urls():
    params = {
        'spm_id_from': '333.1007.tianma.2-3-6.click',
    }
    response = requests.get('https://www.bilibili.com/video/BV1nXNczeEJg/', params=params, cookies=cookies,
                            headers=page_headers)
    html = response.text
    pattern = re.compile(r"window\.__playinfo__=(.+?)</script>")
    json_str = pattern.findall(html)[0]
    json_data = json.loads(json_str)

    # 提取最高分辨率视频URL
    video_streams = json_data["data"]["dash"]["video"]
    sorted_video_streams = sorted(video_streams, key=lambda x: x["height"], reverse=True)
    highest_res_video_url = sorted_video_streams[0]["baseUrl"]
    print(f"最高分辨率视频地址: {highest_res_video_url}")
    print(f"分辨率: {sorted_video_streams[0]['width']}x{sorted_video_streams[0]['height']}")

    # 提取音频URL
    audio_streams = json_data["data"]["dash"]["audio"]
    audio_url = audio_streams[0]["baseUrl"]
    print(f"音频地址: {audio_url}")

    return highest_res_video_url, audio_url


# -------------------------- 3. 优化的下载函数（增加重试+兜底） --------------------------
def download_file_fallback(url, save_path):
    """带重试的下载函数（分段失败则直接下载）"""
    # 先尝试分段下载
    try:
        return download_file_chunked(url, save_path)
    except Exception as e:
        print(f"分段下载失败: {e}，尝试直接下载...")
        # 兜底方案：直接整文件下载
        try:
            headers = download_headers.copy()
            headers.pop('Range', None)  # 移除Range头
            response = requests.get(
                url,
                headers=headers,
                cookies=cookies,
                stream=True,
                timeout=60
            )
            response.raise_for_status()

            with open(save_path, 'wb') as f:
                total_size = int(response.headers.get('content-length', 0))
                downloaded_size = 0
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded_size += len(chunk)
                        if total_size > 0:
                            progress = (downloaded_size / total_size) * 100
                            print(f"\r直接下载进度: {progress:.1f}%", end='')
            print(f"\n{save_path} 直接下载完成！")
            return True
        except Exception as e2:
            print(f"直接下载也失败: {e2}")
            return False


def get_total_size(url):
    """获取文件总大小（增加重试）"""
    headers = download_headers.copy()
    headers.pop('Range', None)
    retry = 3
    while retry > 0:
        try:
            response = requests.head(
                url,
                headers=headers,
                cookies=cookies,
                timeout=30,
                allow_redirects=True
            )
            response.raise_for_status()
            if "Content-Range" in response.headers:
                return int(response.headers["Content-Range"].split("/")[1])
            elif "Content-Length" in response.headers:
                return int(response.headers["Content-Length"])
            else:
                raise ValueError("无法获取文件大小")
        except:
            retry -= 1
            time.sleep(1)
    raise Exception("获取文件大小失败")


def download_chunk(url, start, end, chunk_num):
    """下载单个分片（增加重试）"""
    headers = download_headers.copy()
    headers['range'] = f'bytes={start}-{end}'

    retry = 2
    while retry > 0:
        try:
            response = requests.get(
                url,
                headers=headers,
                cookies=cookies,
                stream=True,
                timeout=30,
                allow_redirects=True
            )
            response.raise_for_status()
            return response.content
        except Exception as e:
            retry -= 1
            time.sleep(1)
            print(f"分片 {chunk_num} 重试({2 - retry}/2)失败: {e}")
    return None


def download_file_chunked(url, save_path):
    """分段下载文件"""
    try:
        total_size = get_total_size(url)
        print(f"\n开始分段下载 {save_path} (总大小: {total_size / 1024 / 1024:.2f} MB)")

        if os.path.exists(save_path):
            os.remove(save_path)

        start = 0
        chunk_num = 1
        with open(save_path, 'ab') as f:
            while start < total_size:
                end = min(start + CHUNK_SIZE - 1, total_size - 1)
                print(f"正在下载分片 {chunk_num}: {start} - {end} 字节")

                chunk_data = download_chunk(url, start, end, chunk_num)
                if chunk_data:
                    f.write(chunk_data)
                    print(f"分片 {chunk_num} 下载完成，大小: {len(chunk_data) / 1024:.2f} KB")
                else:
                    raise Exception(f"分片 {chunk_num} 下载失败")

                start = end + 1
                chunk_num += 1

        print(f"{save_path} 分段下载完成！最终大小: {os.path.getsize(save_path) / 1024 / 1024:.2f} MB")
        return True

    except Exception as e:
        # 清理不完整文件
        if os.path.exists(save_path):
            os.remove(save_path)
        raise e


# -------------------------- 4. FFmpeg合成（增加文件检查） --------------------------
def merge_video_audio():
    """使用FFmpeg合成音视频（先检查文件）"""
    # 检查临时文件是否存在
    if not os.path.exists(VIDEO_TMP):
        raise Exception(f"视频临时文件 {VIDEO_TMP} 不存在")
    if not os.path.exists(AUDIO_TMP):
        raise Exception(f"音频临时文件 {AUDIO_TMP} 不存在")

    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise RuntimeError("未找到FFmpeg，请先安装并添加到系统环境变量")

    cmd = [
        'ffmpeg', '-y', '-loglevel', 'error',
        '-i', VIDEO_TMP,
        '-i', AUDIO_TMP,
        '-c:v', 'copy',
        '-c:a', 'copy',
        '-shortest',
        FINAL_VIDEO
    ]

    print("\n开始合成音视频...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"合成失败: {result.stderr}")

    print(f"合成完成！最终文件: {FINAL_VIDEO}")


# -------------------------- 5. 主流程 --------------------------
if __name__ == "__main__":
    try:
        # 1. 获取音视频URL
        video_url, audio_url = get_video_audio_urls()

        # 2. 下载音视频（带兜底）
        video_ok = download_file_fallback(video_url, VIDEO_TMP)
        audio_ok = download_file_fallback(audio_url, AUDIO_TMP)

        # 检查下载结果
        if not video_ok or not audio_ok:
            raise Exception("音视频下载失败，终止合成")

        # 3. 合成音视频
        merge_video_audio()

        # 4. 清理临时文件
        os.remove(VIDEO_TMP)
        os.remove(AUDIO_TMP)
        print("临时文件已清理")

        print(f"\n✅ 全部完成！最终视频文件: {FINAL_VIDEO}")

    except Exception as e:
        print(f"\n❌ 执行失败: {str(e)}")
        # 异常时清理临时文件
        try:
            if os.path.exists(VIDEO_TMP):
                os.remove(VIDEO_TMP)
            if os.path.exists(AUDIO_TMP):
                os.remove(AUDIO_TMP)
        except:
            pass