import os
import time
import subprocess
from pprint import pprint

import requests

# 创建保存视频文件的目录（如果不存在）
if not os.path.exists('video'):
    os.makedirs('video')

# 第一步：获取TS文件URL列表
headers = {
    'sec-ch-ua-platform': '"Windows"',
    'Referer': 'https://www.acfun.cn/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    'sec-ch-ua-mobile': '?0',
}

params = {
    'pkey': 'ABA8nz4W95y2s5PnpCWyAq3EJGFMoz0oF6zaAzjLd7DX02DDP6S8EoyaghTJhRIPGY2qZlO-UQkwqeZQPDyy3L7UFD2__LQXiRSw9tl-E1NnVAbVNX3Nm6ciJfwwYeJkamXfLcwNL6TmxTozhs-IoTaF6Qy_zfFCws17uaGnvAsABmKfArXkUrIqcqYJnF22tzPunJTX2ISB7wRdVFtl5rOs58ebUxtSxsr2S4C2Uxoxuj8S8-Bx41R_ZkCypvUeBME',
    'safety_id': 'AAKQ194mLDGWunTMLtEiUxep',
}

response = requests.get(
    'https://ali-safety-video.acfun.cn/mediacloud/acfun/acfun_video/c4c798bfde3794be-682d87584fad9053f409562aa800796a-hls_720p_2.m3u8',
    params=params,
    headers=headers,
)
r = response.text
lines = r.split('\n')
url = []
for line in lines:
    if line.strip() and not line.startswith('#'):
        url.append(line)
final_url = [f"https://ali-safety-video.acfun.cn/mediacloud/acfun/acfun_video/{each_url}" for each_url in url]
pprint(final_url)

# 第二步：下载所有TS文件
headers_download = {
    'Accept': '*/*',
    'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6',
    'Connection': 'keep-alive',
    'Origin': 'https://www.acfun.cn',
    'Referer': 'https://www.acfun.cn/',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-site',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
    'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}
params_download = {
    'pkey': 'ABDArfaYis_w1MNe75dv-tIfeWNHRzLx6pDY7K18Ec5lb3JcTC_hEPWRiHqI1qwMseV1Tbl_bs2FxpnlxyWuO2uSjRBlinlNExOLTFJh6rP0mGUUIZcvhNFdFOjTjClt39lTo-8S8WRrU7Dfnn8OJi69pWXqmga2raEUCumE9S6IxZbhsakt_m7jFX1BCCNkb7SjE2nfiQU4JXPinU9OiWqcXg7pAdnO30_Kpdiu05d2Qj2U6l4fJUXwDx0osTZ9eWE',
    'safety_id': 'AAKQ194mLDGWunTMLtEiUxep',
}

# 下载TS文件
for num, each in enumerate(final_url):
    try:
        response = requests.get(
            f'{each}',
            params=params_download,
            headers=headers_download,
            timeout=30  # 添加超时设置
        )
        response.raise_for_status()  # 检查请求是否成功
        with open(f'video/{num}.ts', 'wb') as f:
            f.write(response.content)
        print(f'{num + 1}/{len(final_url)} 下载完成！')
        time.sleep(1)
    except Exception as e:
        print(f'下载第{num + 1}个文件失败：{e}')


# 第三步：使用ffmpeg合并TS文件为MP4
def merge_ts_to_mp4():
    """
    使用ffmpeg将video目录下的TS文件按顺序合并为MP4文件
    """
    # 1. 生成文件列表txt（ffmpeg批量合并的最佳方式）
    list_file = 'video/ts_list.txt'
    with open(list_file, 'w', encoding='utf-8') as f:
        # 获取所有TS文件并按数字排序
        ts_files = sorted(
            [f for f in os.listdir('video') if f.endswith('.ts')],
            key=lambda x: int(x.split('.')[0])  # 按文件名中的数字排序
        )
        if not ts_files:
            print('没有找到TS文件，合并失败！')
            return

        # 写入文件列表（使用绝对路径避免路径问题）
        for ts_file in ts_files:
            ts_path = os.path.abspath(os.path.join('video', ts_file))
            f.write(f"file '{ts_path}'\n")

    # 2. 执行ffmpeg合并命令
    output_file = 'video/final_video.mp4'
    ffmpeg_cmd = [
        'ffmpeg',
        '-f', 'concat',  # 使用concat格式
        '-safe', '0',  # 允许使用绝对路径
        '-i', list_file,  # 输入文件列表
        '-c', 'copy',  # 直接复制流（不重新编码，速度快）
        '-y',  # 覆盖已有文件
        output_file  # 输出文件
    ]

    try:
        print('开始合并TS文件为MP4...')
        # 执行ffmpeg命令
        result = subprocess.run(
            ffmpeg_cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding='utf-8'
        )

        if result.returncode == 0:
            print(f'合并成功！文件保存至：{os.path.abspath(output_file)}')
            # 可选：删除临时文件
            # os.remove(list_file)
            # for ts_file in ts_files:
            #     os.remove(os.path.join('video', ts_file))
        else:
            print(f'合并失败！错误信息：{result.stderr}')
    except FileNotFoundError:
        print('错误：未找到ffmpeg！请先安装ffmpeg并添加到系统环境变量中')
    except Exception as e:
        print(f'合并过程出错：{e}')


# 执行合并函数
if __name__ == '__main__':
    merge_ts_to_mp4()