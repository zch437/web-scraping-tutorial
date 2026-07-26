import requests
import json
import os
import subprocess

# 1. 准备工作：创建文件夹
if not os.path.exists('json_box'):
    os.makedirs('json_box')


# ===================== 调用 Node.js 加密 =====================
def get_encrypted_data(pageNo, cursor, csrf_token):
    js_path = os.path.join(os.path.dirname(__file__), "网易云.js")

    result = subprocess.check_output(
        [
            "node", js_path,
            str(pageNo), str(cursor), csrf_token
        ],
        text=True,
        encoding="utf-8"
    )
    return json.loads(result.strip())


# 你的原有配置 (完全不动)
cookies = {
    'NMTID': '00Onmu3maG4d-bidkIqvMR7jmYMoK0AAAGZUOeSwA',
    'MUSIC_U': '00A6A69BA388EFF9FF603463A34052FA657123138702A5775E8A75E2BBE8E49E0814AACC357E7005C3F6BE0B9B8CCE2F34FA0F52FF11F21A892879D4B86B204FF69C20FEAA5239B90F3688D110A90F195A07B6432F29A3FD654CD91A34291DEE2DF4304B30FE2620A8E985679290983FD5F10427790F8AF4D8A6B515D20B37FB4BAFAC033F3D1F4CC49E66AA60E38F4C52704336694DB87DAAA5AAB16077972A982A24FE077C5C7CCE452DEB5BFFB3B267B4D5F5CD5414B3B14FAC60DA9EF8FEC0FF31B19D04F09263BF9BF643A46A14354CEEADEA26BB1C12CDEE4C4E9B6279BE90B82A2AD96682386EABA636B26A7CF1802D226CC46DA59C41F65C836BEE9D930B229DCC8CE609BCFF50DD0D52E40E89829B5D8AC419CDD30FD7A046422D0F16BD8DE34455B8D0DA9A369DD41E6C6394EDB2AF078FBBE219C9659033549885544E0F77B51B64AEE79965065357C4FE7222DC8CC181E7602CBF88AD2760EC257045DA826950875488D84B8CB45F3173C694A5314567ACD1353A3290C9C979E9BF30B78FC78F5577F1F3CCDBF79B9823A',
}

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36',
    'referer': 'https://music.163.com/song?id=2682113703',
}


# 2. 核心循环逻辑（完全不动）
def main():
    csrf_token = 'df9a3fb556b47931eeec5c5eb9faac9b'
    current_cursor = "-1"
    max_pages = 5

    for page in range(1, max_pages + 1):
        print(f"正在抓取第 {page} 页，Cursor: {current_cursor}")

        encrypted_result = get_encrypted_data(page, current_cursor, csrf_token)

        data = {
            "params": encrypted_result['params'],
            "encSecKey": encrypted_result['encSecKey']
        }

        params = {
            'csrf_token': csrf_token,
        }

        try:
            response = requests.post(
                'https://music.163.com/weapi/comment/resource/comments/get',
                params=params,
                cookies=cookies,
                headers=headers,
                data=data,
            )

            res_json = response.json()
            filename = f'json_box/page_{page}.json'
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(res_json, f, ensure_ascii=False, indent=4)
            print(f"第 {page} 页数据已保存至 {filename}")

            if 'data' in res_json and 'cursor' in res_json['data']:
                current_cursor = res_json['data']['cursor']
            else:
                print("警告：未找到 cursor，可能已到最后一页或结构变化")
                break

        except Exception as e:
            print(f"第 {page} 页抓取出错: {e}")


if __name__ == "__main__":
    main()