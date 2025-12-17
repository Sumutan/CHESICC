# 需求文档
## 需求1（已完成）：
### 需求描述
我想通过学信网在线验证码验证学籍信息。

我发出一个请求（https://www.chsi.com.cn/xlcx/bg.do?vcode=AUXXXXXXXXXXXXUD&srcid=bgcx）后，浏览器将会返回在线验证报告。其中“vcode=AUXXXXXXXXXXXXUD”是验证码参数。基于此特性，我想实现一个验证码验证器。请为我尝试实现，输入为验证码，输出为浏览器返回的验证报告。

请在子文件夹中保存浏览器返回内容，方便我检查中间过程正确。

基于以下线索进行实现，注意该网站具有反爬虫机制，需要在请求中包含以下cookie。

```
import requests

cookies = {
    'aliyungf_tc': 'f5b56c04b27ba1c94ca88e732a5b6a4f72173f79016ecf2a84bd5564a65d4b03',
    'goaYXsyEWlxdO': '60EamYhn5XdM6I424VcgEf0Pt2gAWNagcSVxi5UpadZx5Ejybb9.NiwJGT44zd3_fFwohVzaRm.R.y6P9V.nkLpq',
    'CHSICC_CLIENTFLAGCHSI': '24fe9b9be3f495f0aa25d9da88582eae',
    'CHSICC01': '!Txy+wEGDg/bMyeUnVPBkiJOoJxwY2mQwAKYUc9A85VNFMhtiMFU1/havrRRGZocayAU/DUyJ9J5c/Q==',
    'Hm_lvt_9c8767bf2ffaff9d16e0e409bd28017b': '1764925044',
    'HMACCOUNT': '053CF76E14868C34',
    '_gid': 'GA1.3.2024773241.1765248654',
    'acw_tc': 'ac11000117652489496397552e005c6bfd903c629ddd8b8fb7b73d2cbfce35',
    '_ga_RNH4PZV76K': 'GS2.1.s1765248654$o1$g1$t1765248950$j55$l0$h0',
    'JSESSIONID': '630BF99215CD43CFCFD1DAC9630D3A88',
    'Hm_lpvt_9c8767bf2ffaff9d16e0e409bd28017b': '1765249015',
    '_gat_gtag_UA_100524_1': '1',
    '_ga_8YMQD1TE48': 'GS2.1.s1765248954$o6$g1$t1765249017$j57$l0$h0',
    '_ga': 'GA1.1.469841032.1764057033',
    'goaYXsyEWlxdP': '0LPPJPX..07w0RVRgw7kI0odXlJrykakgOi.iMZapTttHDvQE4hqPAZYDrnDtv6zmu4Ho26Zk4rDz52NhEXNmnbgq87BBG3i25QtHhMmSI6iPb7NbusLh2nvk6ilrzpKSH.ixqaB.UAw1WfcuyQ_dND5GEn7TXdU2PwQV9JZhasMpD82LPEAhUrB8_xu_VpNb1j2tHGGuAvwWshnl5bVfM5g583_ejESb8P92RNzsRGnItrTbmzeIkJCaURXvZk_v_EL66R_Q1bu.GwNoo1F9xoW78eKO6ytQX2mnbC7NjAwIqCZMf9OjJ4Ra3KwWqvWSMILMVtUPEAP82lixqqcDm3xxjFvCG62Cmw7nM1u3kDnxMtYvejeBhTnodNoL6ZjnzPV28H4M.KsTb6RCGOkv4c3gkza99gLSBlwLBYEVCC0GiDUi1Qeb4xYTak2vHV2LemMVlPqg5HLm_5NbEc6ok..3ptDGqEV4lcEjnOgWaeq',
}

headers = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'Accept-Language': 'zh-CN,zh;q=0.9',
    'Cache-Control': 'no-cache',
    'Connection': 'keep-alive',
    # 'Content-Length': '0',
    'Content-Type': 'application/x-www-form-urlencoded',
    'Origin': 'https://www.chsi.com.cn',
    'Pragma': 'no-cache',
    'Referer': 'https://www.chsi.com.cn/xlcx/bgcx.jsp',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'same-origin',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36',
    'ecloud-lakehouse': 'true',
    'sec-ch-ua': '"Google Chrome";v="143", "Chromium";v="143", "Not A(Brand";v="24"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    # 'Cookie': 'aliyungf_tc=f5b56c04b27ba1c94ca88e732a5b6a4f72173f79016ecf2a84bd5564a65d4b03; goaYXsyEWlxdO=60EamYhn5XdM6I424VcgEf0Pt2gAWNagcSVxi5UpadZx5Ejybb9.NiwJGT44zd3_fFwohVzaRm.R.y6P9V.nkLpq; CHSICC_CLIENTFLAGCHSI=24fe9b9be3f495f0aa25d9da88582eae; CHSICC01=!Txy+wEGDg/bMyeUnVPBkiJOoJxwY2mQwAKYUc9A85VNFMhtiMFU1/havrRRGZocayAU/DUyJ9J5c/Q==; Hm_lvt_9c8767bf2ffaff9d16e0e409bd28017b=1764925044; HMACCOUNT=053CF76E14868C34; _gid=GA1.3.2024773241.1765248654; acw_tc=ac11000117652489496397552e005c6bfd903c629ddd8b8fb7b73d2cbfce35; _ga_RNH4PZV76K=GS2.1.s1765248654$o1$g1$t1765248950$j55$l0$h0; JSESSIONID=630BF99215CD43CFCFD1DAC9630D3A88; Hm_lpvt_9c8767bf2ffaff9d16e0e409bd28017b=1765249015; _gat_gtag_UA_100524_1=1; _ga_8YMQD1TE48=GS2.1.s1765248954$o6$g1$t1765249017$j57$l0$h0; _ga=GA1.1.469841032.1764057033; goaYXsyEWlxdP=0LPPJPX..07w0RVRgw7kI0odXlJrykakgOi.iMZapTttHDvQE4hqPAZYDrnDtv6zmu4Ho26Zk4rDz52NhEXNmnbgq87BBG3i25QtHhMmSI6iPb7NbusLh2nvk6ilrzpKSH.ixqaB.UAw1WfcuyQ_dND5GEn7TXdU2PwQV9JZhasMpD82LPEAhUrB8_xu_VpNb1j2tHGGuAvwWshnl5bVfM5g583_ejESb8P92RNzsRGnItrTbmzeIkJCaURXvZk_v_EL66R_Q1bu.GwNoo1F9xoW78eKO6ytQX2mnbC7NjAwIqCZMf9OjJ4Ra3KwWqvWSMILMVtUPEAP82lixqqcDm3xxjFvCG62Cmw7nM1u3kDnxMtYvejeBhTnodNoL6ZjnzPV28H4M.KsTb6RCGOkv4c3gkza99gLSBlwLBYEVCC0GiDUi1Qeb4xYTak2vHV2LemMVlPqg5HLm_5NbEc6ok..3ptDGqEV4lcEjnOgWaeq',
}

params = {
    'vcode': 'AUXXXXXXXXXXXXUD',
    'srcid': 'bgcx',
}

response = requests.post('https://www.chsi.com.cn/xlcx/bg.do', params=params, cookies=cookies, headers=headers)
```

### 状态
    已完成,于 http_service.py中实现.

## 需求2：
### 需求描述
将需求 1 中实现的验证码验证器封装为一个 MCP 服务，输入为验证码，输出为验证报告。
### 状态
    已完成，于 mcp_service_FastMCP.py中实现。
    测试：npx -y @modelcontextprotocol/inspector@0.13
