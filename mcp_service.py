from flask import Flask, request, jsonify
import traceback
from verification_playwright import verify_captcha_with_playwright

app = Flask(__name__)
# 配置JSON编码器，确保中文正确显示
app.json.ensure_ascii = False

@app.route('/verify-captcha', methods=['POST'])
def verify_captcha():
    """
    MCP服务端点：验证学信网验证码
    请求参数：
        - vcode: 验证码字符串
    响应：
        - 成功：{"success": true, "result": "验证报告内容", "file_path": "响应文件路径"}
        - 失败：{"success": false, "error": "错误信息"}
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
        result = verify_captcha_with_playwright(vcode)
        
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
    健康检查端点
    """
    return jsonify({"status": "healthy", "service": "MCP Captcha Verification Service"})

if __name__ == "__main__":
    # 启动Flask应用
    app.run(host='0.0.0.0', port=5001, debug=False)