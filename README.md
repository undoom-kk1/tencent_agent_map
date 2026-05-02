# ✈️ AI智能旅行规划助手

这是一个前端基于 Uniapp、Vue3、TS、Pinia、uview-plus、Websocket，后端基于 Python、FastAPI、SQLite 等框架及语言并结合 LangGraph、LangChain 大模型框架以及阿里云百炼 MCP、腾讯地图 LBS MCP、腾讯云语音识别等技术实现的 AI 智能旅行规划助手。

能根据用户的关于旅行规划方面的提问（例如旅行攻略、天气预报、高铁车票等）进行 MCP 工具调用，最后结合大模型的总结能力为用户提供一份详细周全的攻略和回答。若用户提问的是某地的旅游攻略，智能助手还会自动生成腾讯地图路线规划，同时智能助手引入了腾讯云语音识别能力，用户可切换语音输入方式来对智能助手进行提问，从而获得更便捷的使用体验。

## ✨ 主要功能

### 🔐 登陆退出

- 登陆/点击头像退出账号
- 新用户自动注册
- 保留和区分每个账号的对话记录

<div align="center">
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E7%99%BB%E9%99%86.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E9%80%80%E5%87%BA.png?raw=true" width="250"/>
</div>

### 💬 流式输出回复

- 基于 Websocket 流式输出回复问题
- MD 格式展示
- 模板式输出，图文并茂，内容详尽
- 工具调用列表展示
- 自动生成腾讯地图路线规划
- 骨架屏优化体验
- 发送消息自动滚动到底部

<div align="center">
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E5%9B%BE%E6%96%87%E5%B9%B6%E8%8C%82.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E5%9C%B0%E5%9B%BE.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E6%B5%81%E5%BC%8F%E8%BE%93%E5%87%BA.gif?raw=true" width="250"/>
</div>

### 🗂️ 历史对话管理

- 点击对话 item 显示历史对话内容
- 点击按钮创建新对话
- 左滑 item 点击删除对话

<div align="center">
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E5%8E%86%E5%8F%B2%E5%AF%B9%E8%AF%9D%E7%AE%A1%E7%90%86.png?raw=true" width="250"/>
</div>

### 🌈 新对话页面提问推荐卡片

- 新建对话页面根据历史提问生成用户可能感兴趣的提问
- 点击"换一换"调用大模型生成新的推荐提问
- 点击提问推荐卡片，快速问答

<div align="center">
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E6%96%B0%E5%AF%B9%E8%AF%9D.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E6%96%B0%E5%AF%B9%E8%AF%9D.gif?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E5%BF%AB%E9%80%9F%E6%8F%90%E9%97%AE.gif?raw=true" width="250"/>
</div>

### 🎤 实时语音识别

- 点击输入框右侧语音/键盘按钮切换语音/键盘输入
- 长按进行语音输入+松手发送消息
- 长按+移出按钮范围+松手取消本次语音

<div align="center">
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E8%AF%AD%E9%9F%B3.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E6%9D%BE%E6%89%8B%E5%8F%96%E6%B6%88.png?raw=true" width="250"/>
    <img src="https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/images/%E8%AF%AD%E9%9F%B3.gif?raw=true" width="250"/>
</div>

## 🛠️ 技术架构

### 前端
- **框架**: Uniapp + Vue3 + TypeScript
- **状态管理**: Pinia
- **UI组件库**: uview-plus
- **通信**: WebSocket

### 后端
- **框架**: Python + FastAPI
- **数据库**: SQLite
- **大模型框架**: LangGraph + LangChain
- **大模型**: ModelScope Qwen3.5-35B-A3B

### MCP 服务
| 服务名称 | 功能 | 来源 |
|---------|------|------|
| web_search | 联网搜索 | 阿里云百炼 MCP |
| mcp-server-lbs | 地图/位置服务 | 腾讯地图 LBS MCP |
| china_railway | 12306 高铁票查询 | ModelScope MCP |
| Image-search | 图片搜索 | ModelScope MCP |

### 其他服务
- **语音识别**: 腾讯云实时语音识别
- **地图展示**: 腾讯地图小程序 SDK

## 🕹️ 运行环境

- **Node.js**: v20.18.0+
- **Python**: 3.12+
- **UV**: 0.9.18+
- **pnpm**: 最新版

## 🚀 项目运行

### 目录介绍

- **agent-user**: 项目前端（Uniapp 微信小程序）
- **agent-server**: 项目后端

### 使用的 IDE

- **前端**: 微信开发者工具、VSCode
- **后端**: PyCharm / VSCode

### 项目运行准备

- 安装 uv（Python 包管理器）
- 安装 pnpm（前端包管理器）
- 注册微信开发者，获取自己的小程序 ID 和小程序密钥
- 获取 ModelScope API Key（或阿里云百炼 API Key）
- 获取腾讯地图 Key
- 获取腾讯云 APPID、SECRET_ID、SECRET_KEY，并开通实时语音识别服务

### 运行项目

#### 1. 克隆项目

```bash
git clone https://github.com/Jevon-Zhong/agent-trip-planner.git
cd agent-trip-planner
```

#### 2. 运行 agent-server

在 `agent-server` 根目录创建 `.env` 文件，填入以下配置：

```bash
# SQLite 数据库配置
DB_PATH=data.db

# 小程序账号密钥
APPID=自己的小程序ID
SECRET=自己的小程序密钥

# 身份认证 JWT
SECRET_KEY=agent123
ALGORITHM=HS256
TOKEN_EXPIRE=120

# AI 模型配置 (ModelScope)
API_KEY=自己的ModelScope API Key
MODEL=Qwen/Qwen3.5-35B-A3B
BASE_URL=https://api-inference.modelscope.cn/v1

# 阿里云百炼 MCP API Key（用于联网搜索）
BAILIAN_API_KEY=自己的阿里云百炼API Key

# 腾讯地图 Key
QQ_MAP_KEY=自己的腾讯地图Key

# 腾讯云语音识别
TENCENT_APPID=自己的腾讯云APPID
TENCENT_SECRET_ID=自己的腾讯云SECRET_ID
TENCENT_SECRET_KEY=自己的腾讯云SECRET_KEY

# 服务器配置
HOST=127.0.0.1
PORT=8000
```

启动后端服务：

```bash
cd agent-server
uv sync
uv run main.py
```

#### 3. 运行 agent-user

安装前端依赖：

```bash
cd agent-user
pnpm i
```

替换小程序 ID，编辑 `src/manifest.json`：

```json
"mp-weixin": {
    "appid": "写自己的APPID",
    "setting": {
        "urlCheck": false
    },
    "usingComponents": true,
    "mergeVirtualHostAttributes": true
}
```

运行前端：

```bash
pnpm run dev:mp-weixin
```

将 `dist/dev/mp-weixin` 目录在微信开发者工具中导入即可预览。

## 📝 注意事项

- 可修改后端 `.env` 文件的 HOST 为本机 IP 或 WiFi IP，同时修改前端 `request.ts` 的 `baseUrl` 和 `baseWsUrl`，即可在手机上真机调试
- 后端 `.env` 文件的 MODEL 可修改为其他大模型，推荐使用 qwen 系列模型
- 数据库使用 SQLite，无需额外安装数据库服务，数据存储在 `agent-server/data.db`

## 🔑 License

本项目采用 [MIT License](https://github.com/Jevon-Zhong/agent-trip-planner/blob/main/LICENSE) 开源协议。

你可以自由地使用、修改、分发本项目，但是禁止商业化。

"# tencent_map_agent"  
