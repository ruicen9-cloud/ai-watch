"""无 API 密钥的 RSS 更新器。
抓取来源后写入 inbox.json，默认不直接发布，先通过人工审核状态。
"""
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
from pathlib import Path
import json, re, urllib.request, xml.etree.ElementTree as ET

ROOT = Path(__file__).parent
def clean(s):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
def parse_date(s):
    try: return parsedate_to_datetime(s).isoformat()
    except Exception: return s or ""
def fetch(src):
    req=urllib.request.Request(src["url"],headers={"User-Agent":"AI-Watch/1.0"})
    raw=urllib.request.urlopen(req,timeout=20).read()
    root=ET.fromstring(raw); rows=[]
    for item in root.findall('.//item')[:12]:
        title=clean(item.findtext('title')); link=clean(item.findtext('link')); desc=clean(item.findtext('description'))
        date=parse_date(item.findtext('pubDate'))
        if title and link: rows.append({"title":title,"url":link,"summary":desc[:500],"date":date,"source":src["name"],"kind":src["kind"],"status":"待审核"})
    return rows
def main():
    sources=json.loads((ROOT/'sources.json').read_text(encoding='utf-8')); old={}
    inbox=ROOT/'inbox.json'
    if inbox.exists(): old={x['url']:x for x in json.loads(inbox.read_text(encoding='utf-8'))}
    errors=[]
    for src in sources:
        try:
            for item in fetch(src): old[item['url']]=item
        except Exception as e: errors.append({"source":src['name'],"error":str(e)})
    items=sorted(old.values(),key=lambda x:x.get('date',''),reverse=True)[:100]
    inbox.write_text(json.dumps(items,ensure_ascii=False,indent=2),encoding='utf-8')
    (ROOT/'update-log.json').write_text(json.dumps({"updated":datetime.now(timezone.utc).isoformat(),"items":len(items),"errors":errors},ensure_ascii=False,indent=2),encoding='utf-8')
    print(f"抓取完成：{len(items)} 条，待审核；失败来源：{len(errors)}")
if __name__=='__main__': main()
