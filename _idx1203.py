import io, re, xml.etree.ElementTree as ET

base = r'C:\Users\Huawei\Doubao\chats\2026-10-06\new-chat-3\jc'

# ---------- news.html ----------
np = base + r'\news.html'
s = io.open(np, encoding='utf-8', newline='').read()
card = (
'<div class="article-card">\r\n'
'    <h3><a href="./20261203.html">卷尺批发账期怎么谈？月结、预付与对账口径</a></h3>\r\n'
'    <div class="pub-time">发布时间：2026-12-03</div>\r\n'
'    <div class="desc-text">账期是卖方的无息贷款：年供百万、账期六十天，资金占用约十六点四万元。本文给出预付、货到付款、月结三十、六十、九十天的口径对照，算清报价里该加的几个点，列明合同五句必写条款、月度对账规则与逾期催收节奏。</div>\r\n'
'    <div class="read-more"><a href="./20261203.html">查看全文 →</a></div>\r\n'
'</div>\r\n\r\n'
)
anchor = '<div id="article-list">'
assert anchor in s
assert '20261203.html' not in s
s = s.replace(anchor, anchor + card, 1)
io.open(np, 'w', encoding='utf-8', newline='').write(s)
print('news inserted; CRLF', s.count('\r\n'), 'loneLF', s.count('\n') - s.count('\r\n'), 'refs1203', s.count('20261203.html'))

# ---------- sitemap.xml ----------
sp = base + r'\sitemap.xml'
x = io.open(sp, encoding='utf-8', newline='').read()
assert '20261203.html' not in x
pos = x.rfind('<url>', 0, x.find('20261202.html'))
assert pos > 0
head, tail = x[:pos], x[pos:]
head = head.replace('<lastmod>2026-12-02</lastmod>', '<lastmod>2026-12-03</lastmod>')
newblock = (
'<url>\r\n'
'    <loc>https://xn--3lru7r.cn/20261203.html</loc>\r\n'
'    <lastmod>2026-12-03</lastmod>\r\n'
'    <changefreq>monthly</changefreq>\r\n'
'    <priority>0.8</priority>\r\n'
'  </url>\r\n'
)
x2 = head + newblock + tail
ET.fromstring(x2)
io.open(sp, 'w', encoding='utf-8', newline='').write(x2)
print('sitemap locs', x2.count('<loc>'), '1203', x2.count('20261203.html'), '1202', x2.count('20261202.html'),
      'loneLF', x2.count('\n') - x2.count('\r\n'), 'fixed_lastmod_1203', x2.count('<lastmod>2026-12-03</lastmod>'))
