#!/bin/bash
# 寒山禅室快速部署脚本

echo "========================================"
echo "  寒山禅室 - 部署助手"
echo "========================================"
echo ""

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误：未找到 Python3"
    echo "请先安装 Python3"
    exit 1
fi

echo "✅ Python3 已安装"

# 检查依赖
echo ""
echo "📦 检查依赖..."
if [ -f "requirements.txt" ]; then
    echo "📋 找到 requirements.txt"
    echo "💡 提示：部署前请确保已安装依赖："
    echo "   pip install -r requirements.txt"
else
    echo "❌ 未找到 requirements.txt"
    exit 1
fi

# 检查必要文件
echo ""
echo "📁 检查必要文件..."
files=("hanshan_proxy_cloud.py" "hanshan_chat.html" "Procfile")
for file in "${files[@]}"; do
    if [ -f "$file" ]; then
        echo "✅ $file"
    else
        echo "❌ 缺少 $file"
        exit 1
    fi
done

echo ""
echo "========================================"
echo "  选择部署平台："
echo "========================================"
echo "1) Railway（推荐，快速部署）"
echo "2) Render（免费额度）"
echo "3) 云服务器（完全控制）"
echo "4) 本地测试"
echo ""
read -p "请输入选项 (1-4): " choice

case $choice in
    1)
        echo ""
        echo "========================================"
        echo "  Railway 部署指南"
        echo "========================================"
        echo ""
        echo "步骤 1：初始化 Git 仓库"
        echo "  git init"
        echo "  git add ."
        echo "  git commit -m '初始化寒山禅室'"
        echo ""
        echo "步骤 2：推送到 GitHub"
        echo "  # 在 GitHub 创建新仓库后"
        echo "  git remote add origin https://github.com/你的用户名/hanshan-chat.git"
        echo "  git branch -M main"
        echo "  git push -u origin main"
        echo ""
        echo "步骤 3：在 Railway 部署"
        echo "  1. 访问 https://railway.app"
        echo "  2. 点击 'New Project' → 'Deploy from GitHub repo'"
        echo "  3. 选择你的仓库"
        echo "  4. 在环境变量中配置："
        echo "     - COZE_API_TOKEN"
        echo "     - COZE_PROJECT_ID"
        echo "     - COZE_SESSION_ID"
        echo ""
        echo "📖 详细文档请参考 README.md"
        ;;
    2)
        echo ""
        echo "========================================"
        echo "  Render 部署指南"
        echo "========================================"
        echo ""
        echo "步骤 1：推送到 GitHub"
        echo "  # 同 Railway 步骤 1-2"
        echo ""
        echo "步骤 2：在 Render 创建服务"
        echo "  1. 访问 https://render.com"
        echo "  2. 点击 'New' → 'Web Service'"
        echo "  3. 连接你的 GitHub 仓库"
        echo "  4. 配置："
        echo "     - Name: hanshan-chat"
        echo "     - Environment: Python 3"
        echo "     - Build Command: pip install -r requirements.txt"
        echo "     - Start Command: gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port \$PORT"
        echo "  5. 在环境变量中配置："
        echo "     - COZE_API_TOKEN"
        echo "     - COZE_PROJECT_ID"
        echo "     - COZE_SESSION_ID"
        echo ""
        echo "📖 详细文档请参考 README.md"
        ;;
    3)
        echo ""
        echo "========================================"
        echo "  云服务器部署指南"
        echo "========================================"
        echo ""
        echo "步骤 1：连接服务器"
        echo "  ssh root@你的服务器IP"
        echo ""
        echo "步骤 2：上传文件"
        echo "  # 在本地执行"
        echo "  scp -r * root@你的服务器IP:/root/hanshan/"
        echo ""
        echo "步骤 3：在服务器上执行"
        echo "  cd /root/hanshan"
        echo "  pip3 install -r requirements.txt"
        echo "  gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port 5001 --daemon"
        echo ""
        echo "步骤 4：开放端口"
        echo "  # 在云服务器控制台开放 5001 端口"
        echo ""
        echo "📖 详细文档请参考 README.md"
        ;;
    4)
        echo ""
        echo "========================================"
        echo "  本地测试"
        echo "========================================"
        echo ""
        echo "安装依赖："
        echo "  pip install -r requirements.txt"
        echo ""
        echo "启动服务："
        echo "  python3 hanshan_proxy_cloud.py"
        echo ""
        echo "访问地址："
        echo "  主页: http://localhost:5001"
        echo "  聊天: http://localhost:5001/chat"
        echo ""
        echo "健康检查："
        echo "  curl http://localhost:5001/api/health"
        ;;
    *)
        echo "❌ 无效选项"
        exit 1
        ;;
esac

echo ""
echo "========================================"
echo "  部署准备完成！"
echo "========================================"
