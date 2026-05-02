# tencent_map_agent

# ✈️ AI智能旅行规划助手

一个基于大模型 + MCP 的智能旅行规划微信小程序，支持联网搜索、地图路线规划、高铁票查询、语音识别等功能。

## 功能特性

- **智能问答**：基于大模型和 MCP 工具调用，提供旅行攻略、天气预报、高铁车票等信息查询
- **地图规划**：自动生成腾讯地图路线规划，可视化展示旅游路线
- **语音识别**：支持语音输入提问，使用腾讯云实时语音识别技术
- **流式输出**：基于 WebSocket 的流式回复，Markdown 格式展示
- **历史对话**：支持多轮对话管理和历史记录查看
- **智能推荐**：根据历史提问生成个性化问题推荐

## 技术架构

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

## 运行环境

- **Node.js**: v20.18.0+
- **Python**: 3.12+
- **UV**: 0.9.18+
- **pnpm**: 最新版

## 项目结构

```
tencent_map_agent/
├── agent-user/          # 前端项目（Uniapp 微信小程序）
│   ├── src/
│   │   ├── pages/       # 页面
│   │   ├── api/         # API 请求
│   │   ├── store/       # Pinia 状态管理
│   │   └── ...
│   └── ...
└── agent-server/        # 后端项目（FastAPI）
    ├── controllers/     # 控制器
    ├── services/        # 业务逻辑
    ├── models/          # 数据模型
    └── ...
```

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/kk520879/tencent_map_agent.git
cd tencent_map_agent
```

### 2. 配置后端

在 `agent-server` 目录创建 `.env` 文件：

```bash
# SQLite 数据库配置
DB_PATH=data.db

# 小程序账号密钥
APPID=your_appid_here
SECRET=your_secret_here

# 身份认证 JWT
SECRET_KEY=your_jwt_secret_key_here
ALGORITHM=HS256
TOKEN_EXPIRE=120

# AI 模型配置 (ModelScope)
API_KEY=your_modelscope_api_key_here
MODEL=Qwen/Qwen3.5-35B-A3B
BASE_URL=https://api-inference.modelscope.cn/v1

# 阿里云百炼 MCP API Key（用于联网搜索）
BAILIAN_API_KEY=your_bailian_api_key_here

# 腾讯地图 Key
QQ_MAP_KEY=your_qq_map_key_here

# 腾讯云语音识别
TENCENT_APPID=your_tencent_appid_here
TENCENT_SECRET_ID=your_tencent_secret_id_here
TENCENT_SECRET_KEY=your_tencent_secret_key_here

# 服务器配置
HOST=127.0.0.1
PORT=8000
```

启动后端：

```bash
cd agent-server
uv sync
uv run main.py
```

### 3. 配置前端

安装依赖：

```bash
cd agent-user
pnpm i
```

修改 `src/manifest.json` 中的小程序 appid：

```json
{
  "mp-weixin": {
    "appid": "your_appid_here",
    "setting": {
      "urlCheck": false
    }
  }
}
```

运行：

```bash
pnpm run dev:mp-weixin
```

然后在微信开发者工具中导入 `dist/dev/mp-weixin` 目录。

## 配置说明

### 需要申请的密钥

1. **微信小程序**: 获取 `APPID` 和 `SECRET`
2. **ModelScope**: 获取 API Key（用于大模型调用）
3. **阿里云百炼**: 获取 API Key（用于联网搜索 MCP）
4. **腾讯地图**: 获取 Key（用于地图服务）
5. **腾讯云**: 获取 `APPID`、`SECRET_ID`、`SECRET_KEY`（用于语音识别）

### 后端配置

- 修改 `HOST` 为本机 IP 或 WiFi IP 可实现手机真机调试
- 支持更换其他大模型（推荐 qwen 系列）

### 前端配置

- 修改 `src/api/request.ts` 中的 `baseUrl` 和 `baseWsUrl` 以连接后端服务

## 注意事项

- 本项目使用 SQLite 数据库，无需额外安装数据库服务
- 数据库文件存储在 `agent-server/data.db`
- 首次运行会自动创建数据库表

## License

本项目采用 [MIT License](LICENSE) 开源协议。

你可以自由地使用、修改、分发本项目，但是禁止商业化。
