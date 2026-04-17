# 寒山禅室 - 云端部署指南

## 文件清单

```
部署文件/
├── hanshan_proxy_cloud.py   # 主程序（云端版）
├── hanshan_chat.html         # 聊天界面
├── requirements.txt          # Python依赖
├── Procfile                  # Railway/Render启动配置
├── runtime.txt               # Python版本
└── README.md                 # 本文件
```

## 部署方案一：Railway（推荐）

### 步骤1：准备工作
1. 注册 GitHub 账号
2. 注册 Railway 账号：https://railway.app
3. 安装 Railway CLI：`npm install -g @railway/cli`

### 步骤2：创建GitHub仓库
```bash
# 初始化Git仓库
git init
git add .
git commit -m "初始化寒山禅室项目"
git remote add origin https://github.com/你的用户名/hanshan-chat.git
git push -u origin main
```

### 步骤3：在Railway部署
1. 登录 Railway：https://railway.app
2. 点击 "New Project" → "Deploy from GitHub repo"
3. 选择你的仓库
4. Railway会自动检测到Python项目并部署
5. 部署完成后，Railway会提供一个访问地址，如：
   - `https://hanshan-chat-xxx.up.railway.app`

### 步骤4：访问你的服务
- 主页：`https://你的域名/`
- 聊天：`https://你的域名/chat`

---

## 部署方案二：Render（免费）

### 步骤1：推送代码到GitHub
同上

### 步骤2：在Render创建服务
1. 登录 https://render.com
2. 点击 "New" → "Web Service"
3. 连接你的GitHub仓库
4. 配置：
   - Name: hanshan-chat
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port $PORT`
5. 点击 "Create Web Service"

### 步骤3：等待部署完成
- Render会自动构建和部署
- 完成后可访问：`https://hanshan-chat.onrender.com`

---

## 部署方案三：云服务器（阿里云/腾讯云）

### 步骤1：购买服务器
- 选择轻量应用服务器（最便宜）
- 系统选择 Ubuntu 20.04

### 步骤2：连接服务器
```bash
ssh root@你的服务器IP
```

### 步骤3：安装环境
```bash
# 更新系统
apt update && apt upgrade -y

# 安装Python和pip
apt install python3 python3-pip -y

# 安装依赖
pip3 install flask flask-cors requests gunicorn
```

### 步骤4：上传文件
```bash
# 使用scp上传
scp -r 部署文件/* root@你的服务器IP:/root/hanshan/
```

### 步骤5：启动服务
```bash
cd /root/hanshan
gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port 5001 --daemon
```

### 步骤6：开放端口
在云服务器控制台开放5001端口

---

## 安全建议

### 环境变量配置（推荐）
为了保护API Token，建议使用环境变量：

**Railway/Render**:
在项目设置中添加环境变量：
- `COZE_API_TOKEN`: 你的API Token
- `COZE_PROJECT_ID`: 你的项目ID
- `COZE_SESSION_ID`: 你的Session ID

然后修改代码中的 `API_CONFIG`，使用 `os.environ.get()` 读取。

---

## 常见问题

### Q: 部署后页面无法访问？
A: 检查：
1. 文件是否完整上传
2. requirements.txt是否正确
3. 查看部署日志排查错误

### Q: 聊天功能不工作？
A: 检查：
1. API Token是否有效
2. 网络是否可访问Coze API
3. 查看服务日志

### Q: 如何更新代码？
A: 
1. 本地修改代码
2. `git add . && git commit -m "更新"`
3. `git push`
4. Railway/Render会自动重新部署

---

## 访问地址示例

部署成功后，你会获得类似这样的地址：
- Railway: `https://hanshan-chat-production-xxxx.up.railway.app`
- Render: `https://hanshan-chat.onrender.com`

分享这个地址给其他人即可访问！
