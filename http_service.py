"""
HTTP服务端：学信网验证码验证服务

使用说明：
1. 启动服务：python http_service.py
2. 服务地址：http://localhost:5001
3. 端点说明：
   - GET /health：健康检查
   - POST /verify-captcha：验证学信网验证码

curl测试命令：
# 健康检查
curl http://localhost:5001/health

# 验证验证码
curl -X POST -H "Content-Type: application/json" -d '{"vcode": "AUXXXXXXXXXXXXUD"}' http://localhost:5001/verify-captcha
"""
from flask import Flask, request, jsonify
import traceback
from verification_playwright import verify_captcha_with_playwright_sync

app = Flask(__name__)
# 配置JSON编码器，确保中文正确显示
app.json.ensure_ascii = False

@app.route('/verify-captcha', methods=['POST'])
def verify_captcha():
    """
    HTTP服务端点：验证学信网验证码
    请求参数：
        - vcode: 验证码字符串
    响应：
        - 成功：{"success": true, "result": "验证报告内容", "file_path": "响应文件路径"}
        - 失败：{"success": false, "error": "错误信息"}
    
    curl测试命令：
    curl -X POST -H "Content-Type: application/json" -d '{"vcode": "AUXXXXXXXXXXXXUD"}' http://localhost:5001/verify-captcha
    """
    try:
        # 获取请求参数
        data = request.get_json()
        if not data or 'vcode' not in data:
            return jsonify({"success": False, "error": "缺少必要参数vcode"}), 400
        
        vcode = data['vcode']
        if not isinstance(vcode, str) or len(vcode) == 0:
            return jsonify({"success": False, "error": "vcode必须是非空字符串"}), 400
        
        # 调用验证码验证函数
        result = verify_captcha_with_playwright_sync(vcode)
        
        # 构造响应
        response = {
            "success": True,
            "result": result,
            "file_path": f"response/response_playwright_{vcode}.html"
        }
        
        # 返回成功响应
        return jsonify(response)
        
    except Exception as e:
        # 记录错误日志
        error_msg = f"验证码验证失败: {str(e)}"
        app.logger.error(f"{error_msg}\n{traceback.format_exc()}")
        
        # 返回错误响应
        return jsonify({"success": False, "error": error_msg}), 500

@app.route('/health', methods=['GET'])
def health_check():
    """
    HTTP服务端点：健康检查
    
    curl测试命令：
    curl http://localhost:5001/health
    """
    return jsonify({"status": "healthy", "service": "MCP Captcha Verification Service"})

if __name__ == "__main__":
    # 启动Flask应用
    app.run(host='0.0.0.0', port=5001, debug=False)