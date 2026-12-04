"""ArchDaily RSS(XML)를 읽어 요약에 필요한 항목만 JSON으로 저장한다.
사용: python3 scripts/fetch_feed.py rss.xml feed/latest.json
"""
import html, json, re, sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime

ORIG = '{http://rssnamespace.org/feedburner/ext/1.0}origLink'
MEDIA = '{http://search.yahoo.com/mrss/}content'


def text(s):
    """소개문의 HTML 태그를 걷어 내고 평문만 남긴다."""
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s or ''))).strip()


def parse(xml):
    items = []
    for it in ET.fromstring(xml).iter('item'):
        link = (it.findtext(ORIG) or it.findtext('link') or '').strip()
        enc = it.find('enclosure')
        media = it.find(MEDIA)
        img = (enc.get('url') if enc is not None else None) or (media.get('url') if media is not None else '')
        pub = it.findtext('pubDate') or ''
        items.append({
            'title': text(it.findtext('title')),
            'url': link,
            'categories': [text(c.text) for c in it.findall('category') if c.text],
            'pubDate': parsedate_to_datetime(pub).astimezone(timezone.utc).isoformat() if pub else '',
            'description': text(it.findtext('description')),
            'img': img or '',
        })
    if not items:
        raise SystemExit('RSS에 게시물이 없습니다: 형식이 바뀌었거나 차단 페이지일 수 있습니다.')
    return items


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    items = parse(open(src, encoding='utf-8').read())
    out = {'fetched_at': datetime.now(timezone.utc).isoformat(timespec='seconds'), 'items': items}
    with open(dst, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f'{len(items)}건 저장')
