import feedparser, os, json, re, sys
from win11toast import toast

LOCAL = os.path.dirname(os.path.abspath(__file__))
STORAGE = os.path.join(os.getenv('APPDATA'),'ReasonablySimpleSyndication')
if not os.path.exists(STORAGE):
    os.mkdir(STORAGE)
ACCEPTABLE_CHARACTERS = dict.fromkeys(range(0x10000, sys.maxunicode + 1), 0xfffd)
fnVal = lambda s: re.sub(r'[^-_\w.]','',str(s).strip().replace(' ', '_'))

with open(os.path.join(STORAGE, "sites.json")) as siteFile:
    siteList = json.load(siteFile)

for siteName,site in siteList.items():
    feed = feedparser.parse(site['link'])
    unseenItems = {}
    for entry in feed['entries']:
        title = entry['title'].translate(ACCEPTABLE_CHARACTERS)
        if title == site['latestEntry']: break #Tested. Works.
        unseenItems[title] = entry['link']
    if len(unseenItems) == 0: continue #Tested. Works.
    toast(title=f"{siteName}",body=f"{len(unseenItems)} new entries.",app_id="ReasonablySimpleSyndication")
    siteList[siteName]['latestEntry'] = feed['entries'][0]['title'].translate(ACCEPTABLE_CHARACTERS)

with open(os.path.join(STORAGE, "sites.json"),'w') as siteFile:
    json.dump(siteList,siteFile)
