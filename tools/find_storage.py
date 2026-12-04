#!/usr/bin/env python3
import json, time, urllib.parse, urllib.request
UA = {'User-Agent': 'une-folia-audit/1.0'}

def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60))

facets = json.dumps([["categories:folia"], ["versions:1.20.1"]])
qs = ['storage network', 'storage', 'chest network', 'item network', 'applied energistics',
      'refined storage', 'drawers', 'warehouse', 'slimefun', 'cargo network', 'backpack',
      'storage system', 'inventory network', 'barrel', 'digital storage', 'vault']
seen = {}
for q in qs:
    try:
        for h in get('https://api.modrinth.com/v2/search?' + urllib.parse.urlencode({'query': q, 'limit': 6, 'facets': facets}))['hits']:
            seen.setdefault(h['slug'], h)
    except Exception as e:
        print('ERR', q, e)
    time.sleep(0.1)
out = []
q2 = urllib.parse.urlencode({'game_versions': json.dumps(['1.20.1'])})
for s, h in seen.items():
    try:
        fol = [v for v in get(f'https://api.modrinth.com/v2/project/{s}/version?{q2}') if 'folia' in v['loaders']]
    except Exception:
        fol = []
    time.sleep(0.08)
    if not fol:
        continue
    try:
        p = get(f'https://api.modrinth.com/v2/project/{s}')
        desc = p['description'].replace('\n', ' ')
    except Exception:
        desc = ''
    out.append({'downloads': h['downloads'], 'slug': s, 'title': h['title'],
                'version': fol[0]['version_number'], 'date': fol[0]['date_published'][:10],
                'file': fol[0]['files'][0]['filename'], 'desc': desc[:170],
                'url': f"https://modrinth.com/{h['project_type']}/{s}"})
out.sort(key=lambda c: -c['downloads'])
for c in out:
    print(f"{c['slug']:<28} {c['title'][:26]:<27} dl={c['downloads']:<9} {c['version']:<18} {c['date']}  {c['desc']}")
print('---', len(out))
json.dump(out, open('/workspace/data/storage_candidates.json', 'w'), indent=2)
