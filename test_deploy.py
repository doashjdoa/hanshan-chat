#!/usr/bin/env python3
"""测试 Flask 服务是否能够正常启动"""

import sys
import os

try:
    from flask import Flask
    print("✅ Flask 导入成功")
except ImportError as e:
    print(f"❌ Flask 导入失败: {e}")
    sys.exit(1)

try:
    from flask_cors import CORS
    print("✅ Flask-CORS 导入成功")
except ImportError as e:
    print(f"❌ Flask-CORS 导入失败: {e}")
    sys.exit(1)

try:
    import requests
    print("✅ Requests 导入成功")
except ImportError as e:
    print(f"❌ Requests 导入失败: {e}")
    sys.exit(1)

try:
    # 检查必要文件是否存在
    required_files = ['hanshan_proxy_cloud.py', 'hanshan_chat.html', 'Procfile']
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} 存在")
        else:
            print(f"❌ {file} 不存在")
            sys.exit(1)

    # 检查 requirements.txt
    if os.path.exists('requirements.txt'):
        print("✅ requirements.txt 存在")
    else:
        print("❌ requirements.txt 不存在")
        sys.exit(1)

except Exception as e:
    print(f"❌ 检查文件时出错: {e}")
    sys.exit(1)

print("\n" + "="*50)
print("✅ 所有依赖和文件检查通过！")
print("="*50)
print("\n可以执行以下命令启动服务：")
print("  python3 hanshan_proxy_cloud.py")
print("\n或使用 gunicorn：")
print("  gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port 5001")
