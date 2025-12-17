# 学信网验证码验证服务

## 项目简介

本项目提供学信网验证码验证服务，支持HTTP API和MCP服务两种调用方式。通过Playwright浏览器自动化技术，实现学信网在线验证码的验证功能。

## 快速开始

### 1. 安装依赖

使用uv包管理器一行代码安装所有依赖：

```bash
uv install
```

### 2. 运行HTTP服务

```bash
python http_service.py
```

服务地址：http://localhost:5001

### 3. 运行MCP服务

```bash
python mcp_service_FastMCP.py
```

服务地址：http://localhost:8000
测试：npx -y @modelcontextprotocol/inspector@0.13
（inspector0.13为安全版本）

#### 配置MCP客户端

使用以下配置文件连接到MCP服务：

```json
{
    "mcpServers": {
        "default-server": {
            "type": "sse",
            "url": "http://localhost:8000/sse",
            "note": "For SSE connections, add this URL directly in Client"
        }
    }
}
```

## API说明

### HTTP服务端点

- **GET /health**：健康检查
- **POST /verify-captcha**：验证学信网验证码
  - 请求参数：`{"vcode": "验证码字符串"}`
  - 响应格式：`{"success": true/false, "result": "验证结果", "error": "错误信息"}`

### MCP服务工具

- **verify_chsi_captcha**：验证学信网验证码
  - 参数：`vcode`（验证码字符串）

## 测试示例

### HTTP服务测试

```bash
# 健康检查
curl http://localhost:5001/health

# 验证验证码
curl -X POST -H "Content-Type: application/json" -d '{"vcode": "AUXXXXXXXXXXXXUD"}' http://localhost:5001/verify-captcha
```

## 项目文件说明

- `http_service.py`：HTTP服务实现
- `mcp_service_FastMCP.py`：FastMCP服务实现
- `verification_playwright.py`：核心验证码验证逻辑
- `pyproject.toml`：项目依赖配置
- `.gitignore`：Git忽略文件配置
