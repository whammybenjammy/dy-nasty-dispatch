from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parent
E=html.escape
def page(title,body,prefix=''):
 return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)} | The Dy-nasty Dispatch</title><link rel="stylesheet" href="{prefix}assets/style.css"></head><body><div class="paper"><header class="masthead"><a href="{prefix}index.html">The Dy-nasty Dispatch</a><p>All the scores. None of the sportsmanship.</p></header><nav aria-label="Main navigation"><a href="{prefix}index.html">🏈 Front page</a><a href="{prefix}archive.html">Edition archive</a></nav><main>{body}</main></div></body></html>'
issues=[]
for f in ROOT.glob('[0-9][0-9][0-9][0-9]/week-*/edition.json'):
 m=json.loads(f.read_text()); folder=f.parent; m['path']=folder.relative_to(ROOT).as_posix()+'/'
 article=(folder/'article.html').read_text(); (folder/'index.html').write_text(page(m['headline'],article,'../../')); issues.append(m)
issues.sort(key=lambda m:(m['date'],m['season'],m['week']),reverse=True)
if not issues: raise SystemExit('No editions found')
def label(m):return f'{m["season"]} • Week {m["week"]} • {E(m["date"])} • {E(m["status"])}'
def hero(m):return f'<img src="{m["path"]}{E(m["hero"])}" alt="{E(m.get("hero_alt",""))}">' if m.get('hero') else ''
def card(m):
 path=m['path'];return f'<article class="archive-card">{hero(m)}<div><p class="eyebrow">{label(m)}</p><h2><a href="{path}">{E(m["headline"])}</a></h2><p>{E(m["teaser"])}</p><a href="{path}">Read edition →</a></div></article>'
m=issues[0];path=m['path'];tiles=''.join(f'<article class="home-card"><a href="{path}#{E(t["id"])}"><img src="{path}{E(t["image"])}" alt="{E(t["alt"])}" loading="lazy"></a><div><h3><a href="{path}#{E(t["id"])}">{E(t["headline"])}</a></h3><p class="match">{E(t["score"])}</p></div></article>' for t in m.get('matchups',[]))
home=f'<section class="home-hero"><p class="eyebrow">Latest edition • {label(m)}</p><h1><a href="{path}">{E(m["headline"])}</a></h1><p class="deck">{E(m["deck"])}</p><a href="{path}">{hero(m)}</a><p>{E(m["teaser"])}</p><a class="cta" href="{path}">Read the full shitshow →</a></section>'
if tiles:home+='<h2>Week '+str(m['week'])+' matchup recaps</h2><div class="home-grid">'+tiles+'</div>'
home+='<h2>Past editions</h2>'+(''.join(card(i) for i in issues[1:4]) or '<p>The archive starts here. More carnage to come.</p>')+'<p><a href="archive.html">Browse all editions →</a></p>'
(ROOT/'index.html').write_text(page('Front page',home));(ROOT/'archive.html').write_text(page('Archive','<h1>Edition archive</h1>'+''.join(card(m) for m in issues)));(ROOT/'editions.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2))
