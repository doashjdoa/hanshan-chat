#!/bin/bash
# 快速推送脚本

echo "========================================"
echo "  快速推送脚本"
echo "========================================"
echo ""

# 检查是否已配置远程仓库
if git remote get-url origin > /dev/null 2>&1; then
    echo "✅ 已配置远程仓库: $(git remote get-url origin)"
    echo ""
    read -p "是否推送到现有仓库? (y/n): " push_existing
    if [ "$push_existing" = "y" ]; then
        echo ""
        echo "推送代码..."
        git push -u origin main
        echo ""
        echo "✅ 推送完成！"
        echo ""
        echo "下一步："
        echo "1. 访问 Railway 项目"
        echo "2. 点击 Redeploy 重新部署"
        exit 0
    fi
fi

echo "请按以下步骤操作："
echo ""
echo "1. 访问 https://github.com/new 创建新仓库"
echo "2. 仓库名称：hanshan-chat"
echo "3. 不要勾选任何初始化选项"
echo "4. 创建后，复制仓库 URL（类似：https://github.com/你的用户名/hanshan-chat.git）"
echo ""
read -p "请输入你的仓库 URL: " repo_url

if [ -z "$repo_url" ]; then
    echo "❌ 仓库 URL 不能为空"
    exit 1
fi

echo ""
echo "添加远程仓库..."
git remote add origin "$repo_url"

echo ""
echo "推送代码..."
git branch -M main
git push -u origin main

echo ""
echo "========================================"
echo "  ✅ 推送完成！"
echo "========================================"
echo ""
echo "下一步："
echo "1. 访问 Railway 控制台"
echo "2. 删除旧项目（或重新部署）"
echo "3. 选择 'Deploy from GitHub repo'"
echo "4. 选择 hanshan-chat 仓库"
echo "5. 配置环境变量后部署"
echo ""
echo "详细说明请查看: URGENT_FIX.md"
