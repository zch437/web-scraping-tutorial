# 🕷️ 网络爬虫系统教程 (Web Scraping Tutorial)

从零到分布式爬虫的完整学习路径，34 课渐进式教程，覆盖 **requests → Playwright → Scrapy → 分布式** 全技术栈。

## 📚 课程索引

### 🟢 基础篇：HTTP 请求与流媒体

| 课程 | 主题 | 核心技术 | 目标网站 |
|------|------|----------|----------|
| Lesson 1 | 流媒体的爬取 | requests, 直接下载 | B站 |
| Lesson 2 | 流媒体爬取（长期有效） | 页面JSON解析, FFmpeg合成 | B站 |
| Lesson 3 | 流媒体分段爬取 | 分块下载, Range请求, 重试机制 | B站 |
| Lesson 4 | TS分段视频采集 | m3u8解析, FFmpeg流下载 | AcFun |

### 🟡 反爬对抗篇

| 课程 | 主题 | 核心技术 | 目标网站 |
|------|------|----------|----------|
| Lesson 5 | 字体反爬（一） | fontTools解析ttf, base64解码, ddddocr OCR | 58同城 |
| Lesson 6 | 字体反爬（二） | 动态字体URL处理, 内存解析 | 实习僧 |
| Lesson 7 | AES加密 | Python+Node.js协同解密, crypto-js | 住建部 |
| Lesson 12 | 反调试绕过 | 7种F12无限debugger绕过方法 | 通用 |

### 🟠 实战篇：热门网站数据采集

| 课程 | 主题 | 核心技术 | 目标网站 |
|------|------|----------|----------|
| Lesson 8 | 商品信息采集 | lxml XPath提取 | 1688 |
| Lesson 9 | 音频签名生成 | HMAC-MD5签名, Node.js加密 | 蜻蜓FM |
| Lesson 10 | 评论爬取 | weapi RSA+AES加密, Python+Node协同 | 网易云音乐 |
| Lesson 11 | 评论爬取自动化 | 自动翻页, 错误处理, 稳定版 | 网易云音乐 |

### 🔵 浏览器自动化篇（Playwright）

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 13 | Playwright入门 | 打开浏览器, 页面基本操作 |
| Lesson 14 | 猫眼电影爬取 | XPath定位, 翻页循环, 无头模式 |
| Lesson 15 | 建筑平台爬取 | 表格数据提取, 自动翻页 |
| Lesson 16 | Boss直聘实战 | 页面保存 |
| Lesson 17 | Playwright基本操作 | 截图, 鼠标拖拽 |
| Lesson 18 | 鼠标滑动页面 | 无限滚动, 百度图片采集 |
| Lesson 19 | 模拟键盘输入 | 键盘操作, iframe处理, 多种等待方式 |
| Lesson 20 | Boss直聘实战 | 页面请求与保存 |

### 🟣 验证码识别篇

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 21 | 验证码识别 | ddddocr OCR, ttshitu付费API, session保持 |
| Lesson 22 | 滑动验证 | 极验滑块破解, dddocr缺口识别, 运动轨迹模拟 |

### 🔴 小说爬虫三方案对比

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 23 | 笔趣阁爬虫 | 单线程 / ThreadPoolExecutor多线程 / asyncio+aiohttp异步 |

### 🟤 Scrapy 框架篇

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 24 | Scrapy概念 | 框架介绍, 5大模块, 项目创建 |
| Lesson 25 | SQLite数据库 | sqlite3读写操作 |
| Lesson 26 | 5sing音乐爬取 | Scrapy Spider + Pipeline + CSV导出 |
| Lesson 27 | 笔趣阁Scrapy版 | 目录解析, 章节详情请求, Pipeline |
| Lesson 28 | Scrapy二次请求 | meta传参, 列表→详情 |
| Lesson 29 | Scrapy多页爬取 | 翻页循环, 数据处理Pipeline |

### ⚫ 分布式爬虫篇

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 30 | 分布式模拟 | scrapy-redis, threading本地模拟, 多CMD启动 |
| Lesson 31 | request版分布式 | Redis队列, Worker模式, 多机协同 |
| Lesson 32 | 分布式基础 | scrapy-redis理论, 豆瓣Top250分布式实战 |

### ⚪ 进阶篇

| 课程 | 主题 | 核心技术 |
|------|------|----------|
| Lesson 33 | B站流媒体 | 视频流下载 |
| Lesson 34 | 移动端爬虫 | Fiddler抓包, APP API逆向, 微信小程序 |

---

## 🛠 技术栈全景图

```
                    ┌──────────────────────────────────────┐
                    │           Web Scraping 技术栈          │
                    └──────────────────────────────────────┘
                                      │
        ┌─────────────┬───────────────┼───────────────┬─────────────┐
        ▼             ▼               ▼               ▼             ▼
   HTTP 请求      数据解析        浏览器自动化    爬虫框架      分布式
   ─────────      ─────────       ───────────    ─────────     ───────
   requests       lxml+XPath      Playwright     Scrapy        scrapy-redis
   aiohttp        BeautifulSoup   截图/滚动      Spider        Redis 队列
   分块下载       fontTools       键盘/鼠标      Pipeline      Worker 模式
   m3u8/TS       正则表达式       iframe处理     Items         多机协同
   FFmpeg         JSON/正则       无头模式      二次请求
   Range请求                      翻页          多页爬取
```

```
    反爬对抗                          加密解密
    ─────────                        ─────────
    字体反爬 (fontTools)              AES-CBC (crypto-js)
    Base64编码/解码                   RSA (crypto-js)
    断点调试绕过                      HMAC-MD5 签名
    动态字体URL处理                   weapi 加密算法

    验证码识别                        移动端
    ─────────                        ─────────
    dddocr OCR                       Fiddler 抓包
    ttshitu 付费API                  微信小程序 API
    极验滑块破解                      APP Headers 模拟
    运动轨迹模拟                      HMAC 签名参数
```

---

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone git@github.com:zch437/web-scraping-tutorial.git
cd web-scraping-tutorial
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装 Playwright 浏览器

```bash
playwright install chromium
```

### 4. 安装 FFmpeg（用于视频下载课程）

- **Windows**: 下载 [FFmpeg](https://ffmpeg.org/download.html)，添加到 PATH
- **macOS**: `brew install ffmpeg`
- **Linux**: `sudo apt install ffmpeg`

### 5. 安装 Redis（用于分布式课程）

- **Windows**: 下载 [Redis for Windows](https://github.com/tporadowski/redis/releases)
- **macOS**: `brew install redis`
- **Linux**: `sudo apt install redis-server`

### 6. 按课程学习

从 Lesson 1 开始，每个课程目录独立运行：

```bash
cd "lesson_1 流媒体的爬取"
python test.py
```

---

## 📖 学习路线建议

```
                        建议学习顺序
                        ════════════

   Lesson 1-4           Lesson 5-7,12        Lesson 8-11
   ┌─────────┐          ┌──────────┐         ┌─────────┐
   │  基础    │ ──────▶ │  反爬    │ ──────▶ │  实战   │
   └─────────┘          └──────────┘         └─────────┘
                                 │
                                 ▼
   Lesson 13-20         Lesson 21-22         Lesson 23
   ┌───────────┐        ┌──────────┐         ┌───────────┐
   │Playwright  │ ────▶ │ 验证码   │ ──────▶ │ 三方案对比 │
   └───────────┘        └──────────┘         └───────────┘
                                 │
                                 ▼
   Lesson 24-29         Lesson 30-32         Lesson 33-34
   ┌───────────┐        ┌───────────┐        ┌───────────┐
   │  Scrapy   │ ─────▶ │ 分布式    │ ─────▶ │  进阶     │
   └───────────┘        └───────────┘        └───────────┘
```

---

## ⚠️ 免责声明

本仓库代码仅供**学习和技术研究**使用，请勿用于非法用途。爬取他人网站前请确保：
- 遵守目标网站的 robots.txt 协议
- 控制请求频率，不对目标服务器造成压力
- 不爬取涉及隐私的敏感数据

---

## 📄 许可证

MIT License

---

*34 课 · 65+ Python 脚本 · 6 JavaScript 配合文件*
