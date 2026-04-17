#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
寒山对话代理服务器（云端部署版）
适配 Railway / Render / 云服务器 等部署平台
"""

from flask import Flask, request, jsonify, Response
from flask_cors import CORS
import requests
import json
import os
import sys

app = Flask(__name__)
CORS(app)  # 允许跨域访问

# API 配置 - 从环境变量读取，更安全
API_CONFIG = {
    'url': os.environ.get('COZE_API_URL', 'https://p7jrjd2pzy.coze.site/stream_run'),
    'token': os.environ.get('COZE_API_TOKEN', 'eyJhbGciOiJSUzI1NiIsImtpZCI6ImNiNTg2ZTdkLTE4NDAtNDc1Yy05MjdmLTQ1Yjk4MGIyMGI5MCJ9.eyJpc3MiOiJodHRwczovL2FwaS5jb3plLmNuIiwiYXVkIjpbIklPUHhNS3lXYTVpcG9VbVVvb2NUSlpLczlEN0hsTWFkIl0sImV4cCI6ODIxMDI2Njg3Njc5OSwiaWF0IjoxNzc1OTEzMzE3LCJzdWIiOiJzcGlmZmU6Ly9hcGkuY296ZS5jbi93b3JrbG9hZF9pZGVudGl0eS9pZDo3NjI3NDg3OTE1NjIyMjY4OTcxIiwic3JjIjoiaW5ib3VuZF9hdXRoX2FjY2Vzc190b2tlbl9pZDo3NjI3NDg5NjE5OTQ4MzM5MjQwIn0.oqf3RSMWoBU6RTpOte2OSGpXr1IGGKB9g33hdYCWBTHCxE8hqQeBEPSg4nK6nOW2M2O1bdFtIwbgio0rvQfCTrfa7Hg-Dhrb6LPfeeJo6IhMgbNeSdurQvlJPGS12saxYtRiCEUqfHBwGcXC9U7qr5HJQmgJvekzsssz_zcXs0lExd-V0FXxVsGsUFMmuinA9rxtE0oZadWSURUJaXCcnvF0eD3Dm4cbqKTCYMbye3G_G0337gIxdvgynAY853BZjbtZyj8RQyTB4kaaTJ5RzOrxOCTemNe_wAal2T4SyxAa7U5NMV69Nt3wCEmPHhOYam9MsoHpbmcIT3FIZP57gg'),
    'project_id': os.environ.get('COZE_PROJECT_ID', '7627480452558946358'),
    'session_id': os.environ.get('COZE_SESSION_ID', 'U55LXBZwjmO55v_bL1O3z')
}

# 获取当前脚本所在目录
SCRIPT_DIR = os.path.dirname(os.path.realpath(__file__))
HTML_FILE = os.path.join(SCRIPT_DIR, 'hanshan_chat.html')


@app.route('/')
def index():
    """主页"""
    return """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>寒山对话代理服务器</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }
            body {
                font-family: 'Microsoft YaHei', 'SimSun', '宋体', serif;
                background: linear-gradient(180deg, #1a1a1a 0%, #4a5a6a 100%);
                color: #d4c5b0;
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container { text-align: center; padding: 40px; max-width: 900px; background: rgba(0, 0, 0, 0.3); border-radius: 8px; border: 1px solid rgba(212, 197, 176, 0.2); }
            h1 { font-size: 3rem; margin-bottom: 20px; color: #f0e6d3; font-family: 'KaiTi', '楷体', serif; }
            .link { display: inline-block; margin-top: 30px; padding: 15px 40px; background: linear-gradient(135deg, #4a5a6a 0%, #3a4a5a 100%); border: 1px solid rgba(212, 197, 176, 0.4); color: #d4c5b0; text-decoration: none; border-radius: 4px; font-size: 1.2rem; transition: all 0.3s ease; margin-right: 15px; }
            .link:hover { background: linear-gradient(135deg, #5a6a7a 0%, #4a5a6a 100%); box-shadow: 0 0 20px rgba(212, 197, 176, 0.3); }
            .info { margin-top: 40px; font-size: 0.9rem; color: #8a7860; line-height: 1.8; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>寒山对话代理服务器</h1>
            <div style="margin: 30px 0;">
                <a href="/chat" class="link">进入寒山禅室</a>
            </div>
            <div class="info">
                <p><strong>服务状态：</strong>运行中</p>
                <p><strong>版本：</strong>云端部署版 v1.0</p>
            </div>
        </div>
    </body>
    </html>
    """


@app.route('/chat')
def chat_page():
    """聊天页面"""
    request_script_dir = os.path.dirname(os.path.realpath(__file__))
    request_html_file = os.path.join(request_script_dir, 'hanshan_chat.html')

    print(f"\n[请求] /chat")
    print(f"  工作目录: {os.getcwd()}")
    print(f"  脚本目录: {request_script_dir}")
    print(f"  HTML文件: {request_html_file}")
    print(f"  文件存在: {os.path.exists(request_html_file)}")

    if not os.path.exists(request_html_file):
        return f"""
        <!DOCTYPE html>
        <html lang="zh-CN">
        <head><meta charset="UTF-8"><title>错误 - 寒山禅室</title>
        <style>body {{ font-family: 'Microsoft YaHei'; background: #1a1a1a; color: #d4c5b0; display: flex; align-items: center; justify-content: center; min-height: 100vh; }}
        .error {{ text-align: center; padding: 40px; }}</style></head>
        <body><div class="error"><h1>页面未找到</h1><p>聊天页面文件未找到，请检查部署配置。</p></div></body></html>
        """, 404

    try:
        with open(request_html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()

        # 替换API地址为本地代理
        html_content = html_content.replace(
            "url: 'https://p7jrjd2pzy.coze.site/stream_run',",
            "url: '/api/chat',"
        )

        print(f"  [成功] 已加载聊天页面")
        return Response(html_content, mimetype='text/html')

    except Exception as e:
        print(f"  [错误] 读取文件失败: {e}")
        return f"读取文件失败: {str(e)}", 500


@app.route('/api/chat', methods=['POST'])
def proxy_chat():
    """代理 API 请求"""
    print(f"\n[API 请求] /api/chat")

    try:
        request_data = request.json
        print(f"[请求数据] {json.dumps(request_data, ensure_ascii=False, indent=2)}")

        headers = {
            'Authorization': f"Bearer {API_CONFIG['token']}",
            'Content-Type': 'application/json'
        }

        print(f"[发送请求] {API_CONFIG['url']}")
        response = requests.post(
            API_CONFIG['url'],
            json=request_data,
            headers=headers,
            stream=True,
            timeout=60
        )

        print(f"[响应状态] {response.status_code}")

        if response.status_code != 200:
            print(f"[错误] 请求失败: {response.status_code}")
            return jsonify({
                'error': '请求失败',
                'status_code': response.status_code,
                'message': response.text[:500]
            }), response.status_code

        print(f"[开始流式响应]")

        def generate():
            for chunk in response.iter_content(chunk_size=1024):
                if chunk:
                    yield chunk

        return Response(
            generate(),
            content_type=response.headers.get('content-type', 'text/plain'),
            status=response.status_code
        )

    except requests.exceptions.Timeout:
        print(f"[错误] 请求超时")
        return jsonify({'error': '请求超时', 'message': '服务器响应超时'}), 504

    except requests.exceptions.ConnectionError as e:
        print(f"[错误] 连接错误: {e}")
        return jsonify({'error': '连接失败', 'message': str(e)}), 503

    except Exception as e:
        print(f"[错误] 服务器错误: {e}")
        return jsonify({'error': '服务器错误', 'message': str(e)}), 500


@app.route('/api/health')
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'ok',
        'service': '寒山对话代理',
        'version': '1.0.0-cloud',
        'html_exists': os.path.exists(os.path.join(SCRIPT_DIR, 'hanshan_chat.html'))
    })


if __name__ == '__main__':
    # 云端部署时使用环境变量指定的端口
    port = int(os.environ.get('PORT', 5001))
    print(f"寒山对话代理服务器启动中...")
    print(f"端口: {port}")
    app.run(host='0.0.0.0', port=port, debug=False)
