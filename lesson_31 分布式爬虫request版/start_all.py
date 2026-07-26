import subprocess
import time

# 一键自动：推任务 + 弹出4个爬虫窗口
if __name__ == "__main__":
    print("🔥 全自动分布式爬虫启动...")

    # 1. 自动把章节推入 Redis（运行你的 producer）
    subprocess.run(["python", "producer.py"], shell=True)
    time.sleep(1)

    print("🚀 正在打开 4 个分布式爬虫终端...")

    # --------------------------
    # 核心：自动弹出 4 个 CMD 窗口
    # --------------------------
    for i in range(4):
        # Windows 专用：打开新窗口 → 自动运行 worker.py
        subprocess.Popen(
            ["start", "cmd.exe", "/k", "python worker.py"],
            shell=True
        )
        time.sleep(0.5)

    print("✅ 4 个窗口已全部打开！开始分布式爬取！")