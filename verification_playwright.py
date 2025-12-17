from playwright.sync_api import sync_playwright
from playwright.async_api import async_playwright
import os

# 创建响应保存目录
response_dir = 'response'
os.makedirs(response_dir, exist_ok=True)

def verify_captcha_with_playwright_sync(vcode,save_result=False):
    """
    使用Playwright同步API验证学信网验证码，返回完整验证报告
    :param vcode: 验证码字符串
    :param save_result: 是否保存验证报告为HTML文件
    :return: 完整验证报告内容
    """
    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(
            headless=True,  # 设置为False可以看到浏览器操作，调试时方便
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-setuid-sandbox'
            ]
        )
        
        # 创建新页面
        page = browser.new_page(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
            viewport={'width': 1280, 'height': 720}
        )
        
        # 设置cookie
        cookies = [
            {'name': 'aliyungf_tc', 'value': 'f5b56c04b27ba1c94ca88e732a5b6a4f72173f79016ecf2a84bd5564a65d4b03', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'goaYXsyEWlxdO', 'value': '60EamYhn5XdM6I424VcgEf0Pt2gAWNagcSVxi5UpadZx5Ejybb9.NiwJGT44zd3_fFwohVzaRm.R.y6P9V.nkLpq', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'CHSICC_CLIENTFLAGCHSI', 'value': '24fe9b9be3f495f0aa25d9da88582eae', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'CHSICC01', 'value': '!Txy+wEGDg/bMyeUnVPBkiJOoJxwY2mQwAKYUc9A85VNFMhtiMFU1/havrRRGZocayAU/DUyJ9J5c/Q==', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'Hm_lvt_9c8767bf2ffaff9d16e0e409bd28017b', 'value': '1764925044', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'HMACCOUNT', 'value': '053CF76E14868C34', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_gid', 'value': 'GA1.3.2024773241.1765248654', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'acw_tc', 'value': 'ac11000117652489496397552e005c6bfd903c629ddd8b8fb7b73d2cbfce35', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga_RNH4PZV76K', 'value': 'GS2.1.s1765248654$o1$g1$t1765248950$j55$l0$h0', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'JSESSIONID', 'value': '630BF99215CD43CFCFD1DAC9630D3A88', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'Hm_lpvt_9c8767bf2ffaff9d16e0e409bd28017b', 'value': '1765249015', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_gat_gtag_UA_100524_1', 'value': '1', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga_8YMQD1TE48', 'value': 'GS2.1.s1765248954$o6$g1$t1765249017$j57$l0$h0', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga', 'value': 'GA1.1.469841032.1764057033', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'goaYXsyEWlxdP', 'value': '0LPPJPX..07w0RVRgw7kI0odXlJrykakgOi.iMZapTttHDvQE4hqPAZYDrnDtv6zmu4Ho26Zk4rDz52NhEXNmnbgq87BBG3i25QtHhMmSI6iPb7NbusLh2nvk6ilrzpKSH.ixqaB.UAw1WfcuyQ_dND5GEn7TXdU2PwQV9JZhasMpD82LPEAhUrB8_xu_VpNb1j2tHGGuAvwWshnl5bVfM5g583_ejESb8P92RNzsRGnItrTbmzeIkJCaURXvZk_v_EL66R_Q1bu.GwNoo1F9xoW78eKO6ytQX2mnbC7NjAwIqCZMf9OjJ4Ra3KwWqvWSMILMVtUPEAP82lixqqcDm3xxjFvCG62Cmw7nM1u3kDnxMtYvejeBhTnodNoL6ZjnzPV28H4M.KsTb6RCGOkv4c3gkza99gLSBlwLBYEVCC0GiDUi1Qeb4xYTak2vHV2LemMVlPqg5HLm_5NbEc6ok..3ptDGqEV4lcEjnOgWaeq', 'domain': 'www.chsi.com.cn', 'path': '/'},
        ]
        
        for cookie in cookies:
            page.context.add_cookies([cookie])
        
        try:
            # 构造验证URL
            verify_url = f'https://www.chsi.com.cn/xlcx/bg.do?vcode={vcode}&srcid=bgcx'
            
            # 导航到验证页面，等待网络空闲
            page.goto(verify_url, wait_until='networkidle')
            
            # 等待页面加载完成，增加延迟确保JavaScript执行完毕
            page.wait_for_timeout(3000)
            
            # 获取完整的页面内容
            page_content = page.content()
            
            # 保存响应内容到子文件夹
            if save_result:
                response_path = os.path.join(response_dir, f'response_playwright_{vcode}.html')
                with open(response_path, 'w', encoding='utf-8') as f:
                    f.write(page_content)
                print(f"Playwright响应内容已保存到: {response_path}")
            else:
                response_path = "未保存"
            
            # 尝试获取可见文本内容，查看是否有实际验证信息
            visible_text = page.inner_text('body')
            print(f"\n可见文本内容长度: {len(visible_text)} 字符")
            # print(f"可见文本前500字符: {visible_text[:500]}...")
            print(f"可见文本前500字符: \n {visible_text[:500]} \n")

            
            return visible_text 
            
        finally:
            # 关闭浏览器
            browser.close()

async def verify_captcha_with_playwright(vcode,save_result=False):
    """
    使用Playwright异步API验证学信网验证码，返回完整验证报告
    :param vcode: 验证码字符串
    :param save_result: 是否保存验证报告为HTML文件
    :return: 完整验证报告内容
    """
    async with async_playwright() as p:
        # 启动浏览器
        browser = await p.chromium.launch(
            headless=True,  # 设置为False可以看到浏览器操作，调试时方便
            args=[
                '--disable-blink-features=AutomationControlled',
                '--disable-dev-shm-usage',
                '--no-sandbox',
                '--disable-setuid-sandbox'
            ]
        )
        
        # 创建新页面
        page = await browser.new_page(
            user_agent='Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
            viewport={'width': 1280, 'height': 720}
        )
        
        # 设置cookie
        cookies = [
            {'name': 'aliyungf_tc', 'value': 'f5b56c04b27ba1c94ca88e732a5b6a4f72173f79016ecf2a84bd5564a65d4b03', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'goaYXsyEWlxdO', 'value': '60EamYhn5XdM6I424VcgEf0Pt2gAWNagcSVxi5UpadZx5Ejybb9.NiwJGT44zd3_fFwohVzaRm.R.y6P9V.nkLpq', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'CHSICC_CLIENTFLAGCHSI', 'value': '24fe9b9be3f495f0aa25d9da88582eae', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'CHSICC01', 'value': '!Txy+wEGDg/bMyeUnVPBkiJOoJxwY2mQwAKYUc9A85VNFMhtiMFU1/havrRRGZocayAU/DUyJ9J5c/Q==', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'Hm_lvt_9c8767bf2ffaff9d16e0e409bd28017b', 'value': '1764925044', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'HMACCOUNT', 'value': '053CF76E14868C34', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_gid', 'value': 'GA1.3.2024773241.1765248654', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'acw_tc', 'value': 'ac11000117652489496397552e005c6bfd903c629ddd8b8fb7b73d2cbfce35', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga_RNH4PZV76K', 'value': 'GS2.1.s1765248654$o1$g1$t1765248950$j55$l0$h0', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'JSESSIONID', 'value': '630BF99215CD43CFCFD1DAC9630D3A88', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'Hm_lpvt_9c8767bf2ffaff9d16e0e409bd28017b', 'value': '1765249015', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_gat_gtag_UA_100524_1', 'value': '1', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga_8YMQD1TE48', 'value': 'GS2.1.s1765248954$o6$g1$t1765249017$j57$l0$h0', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': '_ga', 'value': 'GA1.1.469841032.1764057033', 'domain': 'www.chsi.com.cn', 'path': '/'},
            {'name': 'goaYXsyEWlxdP', 'value': '0LPPJPX..07w0RVRgw7kI0odXlJrykakgOi.iMZapTttHDvQE4hqPAZYDrnDtv6zmu4Ho26Zk4rDz52NhEXNmnbgq87BBG3i25QtHhMmSI6iPb7NbusLh2nvk6ilrzpKSH.ixqaB.UAw1WfcuyQ_dND5GEn7TXdU2PwQV9JZhasMpD82LPEAhUrB8_xu_VpNb1j2tHGGuAvwWshnl5bVfM5g583_ejESb8P92RNzsRGnItrTbmzeIkJCaURXvZk_v_EL66R_Q1bu.GwNoo1F9xoW78eKO6ytQX2mnbC7NjAwIqCZMf9OjJ4Ra3KwWqvWSMILMVtUPEAP82lixqqcDm3xxjFvCG62Cmw7nM1u3kDnxMtYvejeBhTnodNoL6ZjnzPV28H4M.KsTb6RCGOkv4c3gkza99gLSBlwLBYEVCC0GiDUi1Qeb4xYTak2vHV2LemMVlPqg5HLm_5NbEc6ok..3ptDGqEV4lcEjnOgWaeq', 'domain': 'www.chsi.com.cn', 'path': '/'},
        ]
        
        for cookie in cookies:
            await page.context.add_cookies([cookie])
        
        try:
            # 构造验证URL
            verify_url = f'https://www.chsi.com.cn/xlcx/bg.do?vcode={vcode}&srcid=bgcx'
            
            # 导航到验证页面，等待网络空闲
            await page.goto(verify_url, wait_until='networkidle')
            
            # 等待页面加载完成，增加延迟确保JavaScript执行完毕
            await page.wait_for_timeout(3000)
            
            # 获取完整的页面内容
            page_content = await page.content()
            
            # 保存响应内容到子文件夹
            if save_result:
                response_path = os.path.join(response_dir, f'response_playwright_{vcode}.html')
                with open(response_path, 'w', encoding='utf-8') as f:
                    f.write(page_content)
                print(f"Playwright响应内容已保存到: {response_path}")
            else:
                response_path = "未保存"
            
            # 尝试获取可见文本内容，查看是否有实际验证信息
            visible_text = await page.inner_text('body')
            print(f"\n可见文本内容长度: {len(visible_text)} 字符")
            # print(f"可见文本前500字符: {visible_text[:500]}...")
            print(f"可见文本前500字符: \n {visible_text[:500]} \n")

            
            return visible_text 
            
        finally:
            # 关闭浏览器
            await browser.close()

if __name__ == "__main__":
    # 示例用法
    vcode = 'AUXXXXXXXXXXXXUD' # input("请输入验证码: ")
    
    # 使用同步版本调用
    # print("使用同步版本调用...")
    # visible_text = verify_captcha_with_playwright_sync(vcode,save_result=True)
    # print("\n完整验证报告内容已保存到文件")
    
    # 使用异步版本调用（可选）
    import asyncio
    print("\n使用异步版本调用...")
    visible_text = asyncio.run(verify_captcha_with_playwright(vcode,save_result=False))