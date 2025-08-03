#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
城市轨道交通应急处置知识图谱 - 本地服务器
支持本地和远程访问
"""

import http.server
import socketserver
import socket
import webbrowser
import os
import sys
from pathlib import Path

class CustomHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """自定义HTTP请求处理器，支持中文文件名"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)
    
    def end_headers(self):
        # 添加CORS头，允许跨域访问
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def log_message(self, format, *args):
        """自定义日志格式"""
        print(f"[{self.log_date_time_string()}] {format % args}")

def get_local_ip():
    """获取本机IP地址"""
    try:
        # 连接到一个远程地址来获取本机IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

def main():
    # 设置端口
    PORT = 8080
    
    # 检查端口是否被占用
    while True:
        try:
            with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
                break
        except OSError:
            PORT += 1
            if PORT > 8090:
                print("错误：无法找到可用端口")
                sys.exit(1)
    
    # 获取IP地址
    local_ip = get_local_ip()
    
    print("="*60)
    print("🚇 城市轨道交通应急处置知识图谱服务器")
    print("="*60)
    print(f"📍 服务器已启动，端口: {PORT}")
    print(f"🌐 本地访问地址: http://localhost:{PORT}")
    print(f"🌐 本地访问地址: http://127.0.0.1:{PORT}")
    print(f"🌍 远程访问地址: http://{local_ip}:{PORT}")
    print("="*60)
    print("📋 可用页面:")
    print(f"   • 主页: http://{local_ip}:{PORT}/index.html")
    print(f"   • 信号设备详解: http://{local_ip}:{PORT}/signal-equipment.html")
    print(f"   • 应急处置指南: http://{local_ip}:{PORT}/emergency-procedures.html")
    print("="*60)
    print("💡 提示:")
    print("   • 确保防火墙允许该端口的连接")
    print("   • 其他设备可通过远程访问地址访问")
    print("   • 按 Ctrl+C 停止服务器")
    print("="*60)
    
    # 自动打开浏览器
    try:
        webbrowser.open(f'http://localhost:{PORT}/index.html')
        print("✅ 已自动打开浏览器")
    except Exception:
        print("⚠️  无法自动打开浏览器，请手动访问上述地址")
    
    print("\n🚀 服务器运行中...\n")
    
    try:
        # 启动服务器
        with socketserver.TCPServer(("", PORT), CustomHTTPRequestHandler) as httpd:
            httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n\n🛑 服务器已停止")
        print("感谢使用城市轨道交通应急处置知识图谱！")

if __name__ == "__main__":
    main()