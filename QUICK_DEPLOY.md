# 寒山禅室 - 快速部署指南

## 🚀 3分钟快速部署

### 方式一：Railway（最推荐，最快）

1. **准备文件** ✓ 已完成
   - hanshan_proxy_cloud.py
   - hanshan_chat.html
   - requirements.txt
   - Procfile

2. **推送到 GitHub**
   ```bash
   git init
   git add .
   git commit -m "初始化寒山禅室"
   # 在 GitHub 创建仓库后执行：
   git remote add origin https://github.com/你的用户名/hanshan-chat.git
   git branch -M main
   git push -u origin main
   ```

3. **在 Railway 部署**
   - 访问 https://railway.app
   - 点击 "New Project" → "Deploy from GitHub repo"
   - 选择你的仓库
   - Railway 会自动检测并部署

4. **配置环境变量**（重要！）
   - 在 Railway 项目设置中添加：
     - `COZE_API_TOKEN`: 你的 API Token
     - `COZE_PROJECT_ID`: 你的项目ID
     - `COZE_SESSION_ID`: 你的 Session ID

5. **获取访问地址**
   - 部署完成后，Railway 会提供一个 URL，例如：
     `https://hanshan-chat-production-xxx.up.railway.app`
   - 访问 `https://你的域名/chat` 即可使用

---

### 方式二：Render（免费额度）

1. **推送到 GitHub**（同上）

2. **在 Render 创建服务**
   - 访问 https://render.com
   - 点击 "New" → "Web Service"
   - 连接你的 GitHub 仓库
   - 配置：
     - Name: `hanshan-chat`
     - Environment: `Python 3`
     - Build Command: `pip install -r requirements.txt`
     - Start Command: `gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port $PORT`

3. **配置环境变量**
   - 在 Environment 部分添加：
     - `COZE_API_TOKEN`
     - `COZE_PROJECT_ID`
     - `COZE_SESSION_ID`

4. **获取访问地址**
   - 部署完成后访问：`https://hanshan-chat.onrender.com/chat`

---

### 方式三：云服务器（阿里云/腾讯云）

```bash
# 1. 上传文件到服务器
scp -r * root@你的服务器IP:/root/hanshan/

# 2. 连接服务器
ssh root@你的服务器IP

# 3. 安装依赖
cd /root/hanshan
pip3 install -r requirements.txt

# 4. 启动服务
gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port 5001 --daemon

# 5. 在云服务器控制台开放 5001 端口

# 6. 访问：http://你的服务器IP:5001/chat
```

---

## 🔧 环境变量说明

在 `.env.example` 中查看所有需要配置的环境变量：

```bash
COZE_API_URL=https://p7jrjd2pzy.coze.site/stream_run
COZE_API_TOKEN=your_token_here
COZE_PROJECT_ID=your_project_id_here
COZE_SESSION_ID=your_session_id_here
```

**安全提示：** 不要将 `.env` 文件提交到 Git 仓库，`.gitignore` 已自动忽略。

---

## 🧪 本地测试

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务
python3 hanshan_proxy_cloud.py

# 访问地址
# 主页: http://localhost:5001
# 聊天: http://localhost:5001/chat
# 健康检查: http://localhost:5001/api/health
```

---

## 📝 项目结构

```
.
├── hanshan_proxy_cloud.py   # Flask 后端服务
├── hanshan_chat.html        # 聊天界面
├── requirements.txt         # Python 依赖
├── Procfile                # 部署配置
├── .env.example            # 环境变量示例
├── .gitignore              # Git 忽略规则
├── deploy.sh               # 部署助手脚本
└── QUICK_DEPLOY.md         # 本文件
```

---

## ❓ 常见问题

**Q: 部署后页面无法访问？**
- 检查环境变量是否配置正确
- 查看 Railway/Render 的部署日志
- 确认 Procfile 文件存在且格式正确

**Q: 聊天功能不工作？**
- 检查 API Token 是否有效
- 确认网络可以访问 Coze API
- 查看服务器日志

**Q: 如何更新代码？**
```bash
git add .
git commit -m "更新描述"
git push
# Railway/Render 会自动重新部署
```

---

## 📞 需要帮助？

详细文档请参考 `README.md`

或者运行部署助手：
```bash
chmod +x deploy.sh
./deploy.sh
```
