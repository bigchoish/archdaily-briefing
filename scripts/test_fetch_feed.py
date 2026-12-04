"""python3 scripts/test_fetch_feed.py — 실패하면 AssertionError로 멈춘다."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from fetch_feed import parse

SAMPLE = '''<?xml version="1.0"?>
<rss version="2.0" xmlns:feedburner="http://rssnamespace.org/feedburner/ext/1.0"><channel>
<item><title>Cacos Apartment / Mana &amp; Co</title><link>https://feedproxy.example/x</link>
<feedburner:origLink>https://www.archdaily.com/1189479/cacos</feedburner:origLink>
<category>Apartment Interiors</category><category>Brazil</category>
<pubDate>Wed, 03 Dec 2026 22:00:00 +0000</pubDate>
<description>&lt;p&gt;Renovation &lt;b&gt;opened&lt;/b&gt; the kitchen.&lt;/p&gt;</description>
<enclosure url="https://images.adsttc.com/a.jpg" type="image/jpeg"/></item>
<item><title>News</title><link>https://www.archdaily.com/2/news</link><pubDate>Thu, 04 Dec 2026 09:00:00 +0900</pubDate><description>x</description></item>
</channel></rss>'''

a, b = parse(SAMPLE)
assert a['title'] == 'Cacos Apartment / Mana & Co'
assert a['url'] == 'https://www.archdaily.com/1189479/cacos'      # origLink 우선
assert a['categories'] == ['Apartment Interiors', 'Brazil']
assert a['description'] == 'Renovation opened the kitchen.'        # HTML 제거
assert a['img'] == 'https://images.adsttc.com/a.jpg'
assert b['url'] == 'https://www.archdaily.com/2/news' and b['img'] == ''
assert b['pubDate'] == '2026-12-04T00:00:00+00:00'                 # UTC로 통일
try:
    parse('<rss><channel></channel></rss>'); raise AssertionError('빈 RSS를 통과시킴')
except SystemExit:
    pass
print('ok')
