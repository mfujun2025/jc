import io, re, sys
p = r'C:\Users\Huawei\Doubao\chats\2026-10-06\new-chat-3\jc\20261203.html'
s = io.open(p, encoding='utf-8').read()
kw = '卷尺批发账期怎么谈'
m = re.search(r'<main>(.*)</main>', s, re.S)
body = m.group(1)
tbl = re.findall(r'<table.*?</table>', body, re.S)
tbltext = ''.join(re.sub(r'<[^>]+>', '', t) for t in tbl)
notbl = body
for t in tbl:
    notbl = notbl.replace(t, '')
text = re.sub(r'<[^>]+>', '', notbl) + tbltext
text = re.sub(r'\s', '', text)
total = len(text)
cjk = len(re.findall(r'[\u4e00-\u9fff]', text))
# keyword count excluding headings
noh = re.sub(r'<h[12][^>]*>.*?</h[12]>', '', s, flags=re.S)
nh = re.search(r'<main>(.*)</main>', noh, re.S).group(1)
nh = re.sub(r'<[^>]+>', '', nh)
nh = re.sub(r'\s', '', nh)
kwc = nh.count(kw)
dens = kwc * len(kw) / total * 100
h2 = len(re.findall(r'<h2', s))
h1 = len(re.findall(r'<h1', s))
title = re.search(r'<title>(.*?)</title>', s).group(1)
desc = re.search(r'<meta name="description" content="(.*?)">', s).group(1)
keys = re.search(r'<meta name="keywords" content="(.*?)">', s).group(1)
print('total', total, 'cjk', cjk, 'kw', kwc, 'dens %.2f%%' % dens, 'h2', h2, 'h1', h1)
print('title', len(title), title)
print('desc', len(desc), 'keywords', len(keys.split(',')))
print('bom', io.open(p, 'rb').read(3) == b'\xef\xbb\xbf', 'crlf', s.count('\r\n'), 'lf', s.count('\n'))
print('first100kw', kw in re.sub(r'<[^>]+>', '', body)[:120])
