"""Turns on each video on its planned day (Pacific time). approved = ok'd by the owner and release day reached."""
import json, datetime, zoneinfo
today = str(datetime.datetime.now(zoneinfo.ZoneInfo('America/Los_Angeles')).date())
q = json.load(open('uploads.json'))
for x in q:
    x['approved'] = bool(x.get('user_ok')) and x['release'] <= today
json.dump(q, open('uploads.json', 'w'), indent=1, ensure_ascii=False)
print(today, 'on:', [x['doc'] for x in q if x['approved']], 'next:', [(x['release'], x['doc']) for x in q if x['user_ok'] and not x['approved']][:5])
