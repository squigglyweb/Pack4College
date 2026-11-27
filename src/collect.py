import re, json, os, io, contextlib
D = os.path.dirname(os.path.abspath(__file__))
ALL = []
for f in ['gen.py', 'gen_nc.py', 'gen_nc2.py', 'gen_chowan.py']:
    ns = {'__file__': D + '/' + f}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(open(D + '/' + f).read(), ns)
    if f == 'gen_chowan.py': ALL.append(ns['s'])
    else: ALL += ns['S']
h = open(D + '/jmu-packing-list.html').read()
m = re.search(r'var RULES = (\[.*?\]);\n', h, re.S)
banned = re.findall(r'<li>(.*?)</li>', re.search(r'<ul class="banned">(.*?)</ul>', h, re.S).group(1))
import subprocess
rules = json.loads(subprocess.check_output(['node', '-e', 'console.log(JSON.stringify(%s))' % m.group(1)]))
ALL.insert(0, dict(slug='jmu', short='JMU', rules=rules, banned=banned))
json.dump([dict(slug=s['slug'], short=s['short'], rules=s['rules'], banned=s['banned']) for s in ALL], open(D + '/all.json', 'w'))
ITEMS = {'Candles': ['candle'], 'Space heaters': ['heater'], 'Halogen lamps': ['halogen'], 'Extension cords': ['extension cord'],
 'Hot plates': ['hot plate'], 'Toasters': ['toaster'], 'Air fryers': ['air fryer'], 'Wi-Fi routers': ['router'], 'Pets other than fish': ['pet'],
 'Hoverboards': ['hoverboard'], 'Loft kits': ['loft'], 'Command strips': ['command'], 'Microwaves': ['microwave'], 'Bed risers': ['riser'],
 'LED strip lights': ['led', 'strip light'], 'Nails in walls': ['nail'], 'Incense': ['incense'], 'Electric blankets': ['electric blanket'],
 'Coffee makers': ['coffee'], 'Mini-fridges': ['fridge', 'refrigerator'], 'Weapons': ['weapon', 'firearm']}
print(len(ALL), [s['short'] for s in ALL])
for item, keys in ITEMS.items():
    print('\n##', item)
    for s in ALL:
        hit = None
        for r in s['rules']:
            if any(k in ' | '.join(r[0]).lower() or k in r[2].lower() for k in keys):
                hit = ('RULE', r[1], r[2], r[3][:90]); break
        if not hit:
            for b in s['banned']:
                if any(k in b.lower() for k in keys): hit = ('BANLIST', 'no', b[:70], ''); break
        print('  %-10s %s' % (s['short'], hit))
