import io, re
p = r'C:\Users\Huawei\Doubao\chats\2026-10-06\new-chat-3\jc\20261203.html'
s = io.open(p, encoding='utf-8').read()
checks = {
 'canonical': '<link rel="canonical" href="https://xn--3lru7r.cn/20261203.html">' in s,
 'baidu_d129': 'd129f1229dfff113638f741bc2eb0f08' in s,
 'no_old_id': 'b72b49dfd810d38b445d9b1ef63f81d4' not in s,
 'nav3_abs': all(('href="https://xn--3lru7r.cn/%s"' % u) in s for u in ['index.html','news.html','tape-generator.html']),
 'back_home': 'class="back-home-btn" href="https://xn--3lru7r.cn/index.html"' in s,
 'shop_card': 'onclick="return openTaobaoShop(event)"' in s and 'https://shop36021182.taobao.com' in s,
 'shop_css': '.shop-card' in s and 'linear-gradient' in s,
 'wx_cta': 'class="wx-cta"' in s and 'data-wx="mfujun"' in s and '/assets/wechat-cta.css' in s and '/assets/wechat-cta.js' in s,
 'wecom': 'openWecomKf' in s and 'wecom-kf-fab' in s,
 'taobao_fn': 'function openTaobaoShop' in s,
 'footer_no_taobao': 'taobao' not in re.search(r'<footer>.*?</footer>', s, re.S).group(0),
 'main_closed': '</main>' in s and '<main>' in s,
 'no_wrong_domain': 'xn--0psw40a' not in s,
 'wrong_date': '20261204' not in s,
 'kw_first_para': '卷尺批发账期怎么谈' in re.sub(r'<[^>]+>','', re.search(r'<p>.*?</p>', s, re.S).group(0)),
}
for k,v in checks.items(): print(k, v)
print('div_open', s.count('<div'), 'div_close', s.count('</div>'))
