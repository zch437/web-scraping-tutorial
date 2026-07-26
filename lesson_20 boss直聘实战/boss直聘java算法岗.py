import requests

url = "https://www.zhipin.com/web/geek/jobs?query=&city=101310100&position=100101"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36"
}
response = requests.get(url,headers=headers)
with open("boss直聘java算法岗.html","w",encoding="utf-8") as f:
    f.write(response.text)