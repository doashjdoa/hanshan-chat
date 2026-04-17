# 📤 完整部署指南（包含修复）

## 🎯 快速开始

你的部署问题已修复！现在按照以下步骤完成部署。

---

## 步骤 1：推送到 GitHub

### 1.1 创建 GitHub 仓库

1. 访问 https://github.com/new
2. 仓库名称：`hanshan-chat`
3. 描述：`寒山禅室 - 智能聊天应用`
4. 选择 Public 或 Private
5. **不要**勾选 "Initialize this repository with a README"
6. 点击 "Create repository"

### 1.2 推送代码

```bash
cd /workspace/projects

# 添加远程仓库（替换下面的用户名）
git remote add origin https://github.com/你的用户名/hanshan-chat.git

# 推送代码
git branch -M main
git push -u origin main
```

**注意：** 将 `你的用户名` 替换为你的 GitHub 用户名。

---

## 步骤 2：在 Railway 部署（推荐）

### 2.1 登录 Railway

1. 访问 https://railway.app
2. 使用 GitHub 账号登录

### 2.2 创建新项目

1. 点击 "New Project"
2. 点击 "Deploy from GitHub repo"
3. 选择 `hanshan-chat` 仓库
4. Railway 会自动检测到 Python 项目
5. 点击 "Deploy Now"

### 2.3 配置环境变量

部署过程中或部署完成后，配置环境变量：

1. 进入项目页面
2. 点击 "Variables" (或 Settings → Variables)
3. 添加以下变量：

| 变量名 | 值 |
|--------|---|
| COZE_API_URL | https://p7jrjd2pzy.coze.site/stream_run |
| COZE_API_TOKEN | eyJhbGciOiJSUzI1NiIsImtpZCI6ImNiNTg2ZTdkLTE4NDAtNDc1Yy05MjdmLTQ1Yjk4MGIyMGI5MCJ9.eyJpc3MiOiJodHRwczovL2FwaS5jb3plLmNuIiwiYXVkIjpbIklPUHhNS3lXYTVpcG9VbVVvb2NUSlpLczlEN0hsTWFkIl0sImV4cCI6ODIxMDI2Njg3Njc5OSwiaWF0IjoxNzc1OTEzMzE3LCJzdWIiOiJzcGlmZmU6Ly9hcGkuY296ZS5jbi93b3JrbG9hZF9pZGVudGl0eS9pZDo3NjI3NDg3OTE1NjIyMjY4OTcxIiwic3JjIjoiaW5ib3VuZF9hdXRoX2FjY2Vzc190b2tlbl9pZDo3NjI3NDg5NjE5OTQ4MzM5MjQwIn0.oqf3RSMWoBU6RTpOte2OSGpXr1IGGKB9g33hdYCWBTHCxE8hqQeBEPSg4nK6nOW2M2O1bdFtIwbgio0rvQfCTrfa7Hg-Dhrb6LPfeeJo6IhMgbNeSdurQvlJPGS12saxYtRiCEUqfHBwGcXC9U7qr5HJQmgJvekzsssz_zcXs0lExd-V0FXxVsGsUFMmuinA9rxtE0oZadWSURUJaXCcnvF0eD3Dm4cbqKTCYMbye3G_G0337gIxdvgynAY853BZjbtZyj8RQyTB4kaaTJ5RzOrxOCTemNe_wAal2T4SyxAa7U5NMV69Nt3wCEmPHhOYam9MsoHpbmcIT3FIZP57gg |
| COZE_PROJECT_ID | 7627480452558946358 |
| COZE_SESSION_ID | U55LXBZwjmO55v_bL1O3z |

4. 点击 "Save" 保存

### 2.4 等待部署完成

- 部署通常需要 2-3 分钟
- 可以在 "Deployments" 页面查看进度
- 状态显示 "Active" 表示部署成功

### 2.5 获取访问地址

部署成功后，Railway 会提供一个 URL：

- 例如：`https://hanshan-chat-production-xxxx.up.railway.app`

---

## 步骤 3：验证部署

### 3.1 健康检查

访问健康检查端点：
```
https://你的域名/api/health
```

应该返回：
```json
{
  "status": "ok",
  "service": "寒山对话代理",
  "version": "1.0.0-cloud",
  "html_exists": true
}
```

### 3.2 访问聊天页面

访问：
```
https://你的域名/chat
```

应该看到寒山禅室的聊天界面。

### 3.3 测试聊天功能

在聊天界面发送一条消息，测试是否能正常回复。

---

## 🔄 如果需要重新部署

### 方式 1：推送新代码

```bash
cd /workspace/projects
git add .
git commit -m "更新描述"
git push
```

Railway 会自动检测到推送并重新部署。

### 方式 2：手动触发重新部署

1. 访问 Railway 项目页面
2. 点击 "Deployments"
3. 找到最新的部署
4. 点击 "Redeploy" 按钮

---

## 📚 其他部署方案

### Render（免费额度）

如果不想用 Railway，可以使用 Render：

1. 访问 https://render.com
2. 使用 GitHub 账号登录
3. 点击 "New" → "Web Service"
4. 连接 `hanshan-chat` 仓库
5. 配置：
   - Name: `hanshan-chat`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn hanshan_proxy_cloud:app --host 0.0.0.0 --port $PORT`
6. 添加环境变量（同 Railway）
7. 点击 "Create Web Service"

---

## ❓ 常见问题

### Q: 如何查看部署日志？

**Railway:**
- 访问项目页面
- 点击 "Deployments"
- 点击最新部署
- 查看 "Build Logs" 和 "Runtime Logs"

### Q: 部署失败怎么办？

1. 查看部署日志，找到错误信息
2. 参考文档 `FIX_DEPLOYMENT.md` 排查
3. 确认环境变量已配置
4. 修复后重新推送代码

### Q: 如何配置自定义域名？

**Railway:**
1. 访问项目页面
2. 点击 "Settings" → "Networking"
3. 点击 "Add Custom Domain"
4. 输入你的域名
5. 按照提示配置 DNS

### Q: 如何更新代码？

```bash
cd /workspace/projects
git add .
git commit -m "更新描述"
git push
```

Railway 会自动重新部署。

---

## 📞 需要帮助？

- 详细修复文档：`FIX_DEPLOYMENT.md`
- 部署总结：`DEPLOYMENT_FIX_SUMMARY.md`
- Railway 官方文档：https://docs.railway.app

---

## 🎉 完成！

按照以上步骤，你的寒山禅室聊天应用就可以成功部署到云端，供其他用户通过浏览器访问了！

**分享你的聊天页面地址给朋友吧！** 🎊
