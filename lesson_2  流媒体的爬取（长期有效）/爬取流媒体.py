import json
import re
import subprocess
import os
import requests

# -------------------------- 1. 配置基础信息 --------------------------
# 请求头和Cookie（保留核心必要字段，删除冗余）
cookies = {
    '_uuid': '7E5CAE75-8A3E-886A-E7B4-CCAE7F2E108EC26447infoc',
    'buvid_fp': '3d7540e0cdfc97ba4824e944815e1e23',
    'buvid3': '56B99F77-2460-1DCF-9443-88CFE8C2D4CB14612infoc',
    'CURRENT_FNVAL': '4048',
    'sid': '4nippqdl',
}

headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8',
    'accept-language': 'zh-CN,zh;q=0.9',
    'referer': 'https://www.bilibili.com/',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36',
}

# 视频BV号（可自行替换）
BV_ID = 'BV1nXNczeEJg'
# 临时文件路径
VIDEO_TMP = 'video_tmp.mp4'
AUDIO_TMP = 'audio_tmp.mp3'
# 最终合成文件
FINAL_VIDEO = 'final_video.mp4'


# -------------------------- 2. 爬取音视频地址 --------------------------
def get_video_audio_url(bv_id):
    """获取最高分辨率视频和音频的baseUrl"""
    # 请求视频页面
    url = f'https://www.bilibili.com/video/{bv_id}/'
    response = requests.get(url, cookies=cookies, headers=headers)
    response.raise_for_status()  # 捕获请求异常

    # 提取playinfo的JSON数据
    pattern = re.compile(r"window\.__playinfo__=(.+?)</script>")
    match = pattern.search(response.text)
    if not match:
        raise ValueError("未找到视频播放信息")

    # 解析JSON
    json_data = json.loads(match.group(1))
    dash_data = json_data['data']['dash']

    # 提取最高分辨率视频地址
    video_streams = dash_data['video']
    sorted_video = sorted(video_streams, key=lambda x: x['height'], reverse=True)
    video_url = sorted_video[0]['baseUrl']
    video_res = f"{sorted_video[0]['width']}x{sorted_video[0]['height']}"

    # 提取音频地址
    audio_url = dash_data['audio'][0]['baseUrl']

    print(f"✅ 获取到最高分辨率: {video_res}")
    return video_url, audio_url


# -------------------------- 3. 下载音视频文件 --------------------------
def download_file(url, save_path):
    """下载文件（带进度提示）"""
    # 下载专用请求头（补充跨域必要字段）
    download_headers = {
        'User-Agent': headers['user-agent'],
        'Referer': f'https://www.bilibili.com/video/{BV_ID}/',
        'Origin': 'https://www.bilibili.com'
    }

    response = requests.get(url, headers=download_headers, stream=True)
    response.raise_for_status()

    # 写入文件（分块下载，避免内存溢出）
    total_size = int(response.headers.get('content-length', 0))
    downloaded_size = 0

    with open(save_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded_size += len(chunk)
                # 打印下载进度
                if total_size > 0:
                    progress = (downloaded_size / total_size) * 100
                    print(f"\r📥 下载中: {progress:.1f}%", end='')

    print(f"\n✅ {save_path} 下载完成")


# -------------------------- 4. FFmpeg合成音视频 --------------------------
def merge_video_audio(video_path, audio_path, output_path):
    """使用FFmpeg合成音视频（静音模式，覆盖已有文件）"""
    # 检查FFmpeg是否安装
    try:
        subprocess.run(['ffmpeg', '-version'], capture_output=True, check=True)
    except (subprocess.CalledProcessError, FileNotFoundError):
        raise RuntimeError("❌ 未找到FFmpeg，请先安装并添加到系统环境变量")

    # FFmpeg合成命令（核心：复制音视频流，不重新编码，速度最快）
    cmd = [
        'ffmpeg', '-y',  # -y：覆盖已有文件
        '-i', video_path,  # 输入视频
        '-i', audio_path,  # 输入音频
        '-c:v', 'copy',  # 复制视频流（不重新编码）
        '-c:a', 'copy',  # 复制音频流（不重新编码）
        '-shortest',  # 按最短的流时长截断
        output_path
    ]

    # 执行命令（隐藏FFmpeg输出）
    print("🔄 开始合成音视频...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"❌ 合成失败: {result.stderr}")

    print(f"✅ 合成完成！最终文件: {output_path}")


# -------------------------- 5. 主流程执行 --------------------------
if __name__ == '__main__':
    try:
        # 1. 获取音视频地址
        video_url, audio_url = get_video_audio_url(BV_ID)

        # 2. 下载音视频
        download_file(video_url, VIDEO_TMP)
        download_file(audio_url, AUDIO_TMP)

        # 3. 合成视频
        merge_video_audio(VIDEO_TMP, AUDIO_TMP, FINAL_VIDEO)

        # 4. 清理临时文件（可选）
        os.remove(VIDEO_TMP)
        os.remove(AUDIO_TMP)
        print("🗑️ 临时文件已清理")

    except Exception as e:
        print(f"\n❌ 执行失败: {str(e)}")