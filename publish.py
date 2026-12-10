from pathlib import Path
import json,html
ROOT=Path(__file__).resolve().parent
E=html.escape
def page(title,body,prefix=''):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} | The Dy-nasty Dispatch</title><link rel="stylesheet" href="{prefix}assets/style.css"></head><body><div class="paper"><div class="masthead"><a href="{prefix}index.html">The Dy-nasty Dispatch</a><p>All the scores. None of the sportsmanship.</p></div><nav><a href="{prefix}index.html">Front page</a><a href="{prefix}archive.html">Edition archive</a></nav><main>{body}</main></div></body></html>'
issues=[]
for f in ROOT.glob('[0-9][0-9][0-9][0-9]/week-*/edition.json'):
 m=json.loads(f.read_text()); folder=f.parent; rel=folder.relative_to(ROOT).as_posix()+'/'; m['path']=rel
 article=(folder/'article.html').read_text(); (folder/'index.html').write_text(page(m['headline'],article,'../../')); issues.append(m)
issues.sort(key=lambda m:(m['date'],m['season'],m['week']),reverse=True)
if not issues: raise SystemExit('No editions found')
def card(m):
 path=m['path']; return f'<article><p class="eyebrow">{m["season"]} · Week {m["week"]} · {E(m["date"])} · {E(m["status"])}</p><h2><a href="{path}">{E(m["headline"])}</a></h2><p>{E(m["teaser"])}</p><a href="{path}">Read edition →</a></article>'
m=issues[0]; hero=f'<img src="{m["path"]}{E(m["hero"])}" alt="{E(m["hero_alt"])}">' if m.get('hero') else ''
(ROOT/'index.html').write_text(page('Front page',f'<p class="eyebrow">Latest edition</p>{hero}{card(m)}<p><a href="archive.html">Browse all editions →</a></p>'))
(ROOT/'archive.html').write_text(page('Archive','<h1>Edition archive</h1>'+''.join(card(m) for m in issues)))
(ROOT/'editions.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2))
