from mcp.server import FastMCP
from verification_playwright import verify_captcha_with_playwright  # 使用异步版本，适用于FastMCP的异步上下文
from typing import Dict, Any

# 创建FastMCP实例
app = FastMCP()

# 使用装饰器定义并添加验证码验证工具
@app.tool(
    name="verify_chsi_captcha",
    description="验证学信网在线验证码，返回验证报告"
)
async def verify_chsi_captcha(vcode: str) -> Dict[str, Any]:
    """
    验证学信网在线验证码，返回验证报告
    
    参数:
        vcode: 学信网在线验证码字符串
    
    返回:
        包含验证结果的字典，包括success、result和file_path字段
    """
    try:
        # 调用验证码验证函数
        result = await verify_captcha_with_playwright(vcode,save_result=False)
        
        # 构造响应
        response = {
            "success": True,
            "result": result,
            "file_path": f"response/response_playwright_{vcode}.html"
        }
        
        return response
        
    except Exception as e:
        # 返回错误响应
        return {
            "success": False,
            "error": f"验证码验证失败: {str(e)}"
        }

if __name__ == "__main__":
    # 启动FastMCP服务器，使用streamable-http传输协议
    app.run(transport="sse")