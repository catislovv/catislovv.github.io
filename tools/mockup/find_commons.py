import json, sys, time, urllib.request, urllib.parse
op = urllib.request.build_opener(); op.addheaders = [('User-Agent', 'catrun-proto/0.1 (prototype)')]
out = json.load(open(sys.argv[1])) if len(sys.argv) > 1 and __import__('os').path.exists(sys.argv[1]) else {}
allc = {}
for cat in sys.argv[2:]:
    cont = {}
    while True:
        q = {'action': 'query', 'format': 'json', 'generator': 'categorymembers', 'gcmtitle': cat, 'gcmtype': 'file', 'gcmlimit': 100,
             'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size', 'iiurlwidth': 500, 'iiextmetadatafilter': 'LicenseShortName|Artist'}
        q.update(cont)
        for k in range(4):
            try: d = json.load(op.open('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(q))); break
            except Exception as e: time.sleep(8)
        else: break
        for p in d.get('query', {}).get('pages', {}).values():
            if 'imageinfo' not in p: continue
            ii = p['imageinfo'][0]; lic = ii.get('extmetadata', {}).get('LicenseShortName', {}).get('value', '')
            allc[p['title']] = lic
            if (any(x in lic for x in ['CC0', 'Public domain', 'No restrictions']) or lic.startswith('CC BY ') or lic == 'CC BY') and p['title'].lower().endswith(('.jpg', '.jpeg', '.png')):
                out[p['title']] = {'lic': lic, 'thumb': ii['thumburl'], 'url': ii['url'], 'w': ii['width'], 'h': ii['height'], 'cat': cat,
                                   'artist': ii.get('extmetadata', {}).get('Artist', {}).get('value', '')}
        if 'continue' not in d: break
        cont = d['continue']; time.sleep(2)
    print(cat, 'files', sum(1 for _ in allc), 'free', sum(1 for v in out.values() if v['cat'] == cat)); time.sleep(2)
json.dump(out, open(sys.argv[1], 'w'), ensure_ascii=False)
from collections import Counter
print(Counter(allc.values()).most_common(8))
