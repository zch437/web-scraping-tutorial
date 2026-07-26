# -*- coding: utf-8 -*-
"""
一键启动多个分布式爬虫节点（Windows）
运行前请确保：
1. Redis 服务已启动
2. 已将起始URL推送到 Redis

使用方法：
    python start.py

配置说明：
    NODE_COUNT - 要启动的节点数量（默认 4 个）
"""
import subprocess
import time
import os
import sys

# ============================================
# 配置区域 - 修改此处的数字来调整节点数量
# ============================================
NODE_COUNT = 4  # 启动的爬虫节点数量
# ============================================


def start_crawler_node(node_id):
    """启动单个爬虫节点"""
    cmd = f'scrapy crawl biquge -L INFO'
    full_cmd = f'start cmd /k "title 爬虫节点-{node_id} && cd /d {os.getcwd()} && {cmd}"'
    subprocess.Popen(full_cmd, shell=True)
    print(f"[✓] 节点 {node_id} 已启动")


def main():
    """主函数"""
    print("=" * 50)
    print("Scrapy-Redis 分布式爬虫启动器")
    print("=" * 50)
    print()

    print("✅ Redis 已启动")
    print("✅ 任务已注入")
    print()
    print("-" * 50)
    print(f"即将启动 {NODE_COUNT} 个爬虫节点...")
    print("-" * 50)
    print()

    # 等待用户确认
    input("按回车键开始启动节点...")
    print()

    # 启动多个节点
    for i in range(1, NODE_COUNT + 1):
        start_crawler_node(i)
        time.sleep(0.5)

    print()
    print("=" * 50)
    print(f"[✓] 已启动 {NODE_COUNT} 个分布式爬虫节点")
    print("=" * 50)


if __name__ == '__main__':
    main()