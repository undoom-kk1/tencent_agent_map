import os

from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()

# 读取环境变量
BAILIAN_API_KEY = os.getenv("BAILIAN_API_KEY")
APPCODE = os.getenv("APPCODE")

MCP_SERVER_CONFIG = {
    # 联网搜索
    "web_search": {
        "url": "https://dashscope.aliyuncs.com/api/v1/mcps/WebSearch/sse",
        "headers": {"Authorization": f"Bearer {BAILIAN_API_KEY}"},
        "transport": "sse"
    },
    # 腾讯地图
    "mcp-server-lbs": {
        "url": "https://mcp-api.tencent-cloud.com/sse/5c733fd294b47ab5",
        "transport": "sse"
    },
    # 12306
    "china_railway": {
        "url": "https://mcp.api-inference.modelscope.net/0e1ae5d77c6e4d/sse",
        "transport": "sse"
    },
    # 搜索图片
    "Image-search": {
        "url": "https://mcp.api-inference.modelscope.net/9a1d35f0a21a42/mcp",
        "transport": "streamable_http",
    },
}

# 保留原 client 供兼容已有引用
client = MultiServerMCPClient(MCP_SERVER_CONFIG)


async def get_available_tools():
    """Load MCP tools server-by-server so one bad endpoint doesn't break startup."""
    all_tools = []
    for server_name, config in MCP_SERVER_CONFIG.items():
        if server_name == "web_search" and not BAILIAN_API_KEY:
            print("跳过 web_search: BAILIAN_API_KEY 未配置")
            continue

        try:
            server_client = MultiServerMCPClient({server_name: config})
            tools = await server_client.get_tools()
            all_tools.extend(tools)
            print(f"MCP 服务可用: {server_name}, tools={len(tools)}")
        except Exception as err:
            print(f"MCP 服务不可用，已跳过: {server_name}, error={err}")

    return all_tools
