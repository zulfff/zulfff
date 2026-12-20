from pathlib import Path
from datetime import date
from html import escape
from math import sin, cos
from collections import Counter
import subprocess, json

lime, mint, white, gray = '#cdf96a','#69dfc5','#f5f7ee','#adb7b1'
def label(x,y,s,size=18,color=white,bold=False,mono=False):
    font = 'Consolas,monospace' if mono else 'Arial,Helvetica,sans-serif'
    return f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{color}">{escape(str(s))}</text>'

def box(x,y,w,h,c,r=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>'

def card(name,w,h,body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
    svg += box(5,5,w-10,h-10,'#131816',20) + body + '</svg>'
    Path('assets',name+'.svg').write_text(svg+'\n',encoding='utf8')

def hero():
    art=''
    for i in range(41):
        pts=[]
        for j in range(121):
            a=j*6.283185/120
            r=96+17*cos(3*a+i*.065)+9*sin(5*a-i*.07)
            pts.append(f'{803+i*1.6+r*cos(a):.1f},{143+i*.85+r*sin(a):.1f}')
        art+=f'<polygon points="{" ".join(pts)}" fill="none" stroke="{mint if i<20 else lime}" stroke-width="1.2" opacity="{.35+i*.015:.2f}"/>'
    art+='<path fill="#cdf96a" d="M795 120h96l-66 66h55l-9 18h-92l66-66h-59z"/>'
    art+=label(46,59,'@zulfff   /   GITHUB SINCE 2024',18,lime,True,True)
    art+=label(42,147,"Hi, I’m Arya.",82,white,True)
    art+=label(46,200,'Security researcher  /  Rust developer',29,mint,True)
    art+=label(46,253,'I build network defenses and tools for developers.',23)
    card('hero',1040,310,art)

def stats():
    query = """query {user(login:"zulfff"){
      repositories(first:100,privacy:PUBLIC,ownerAffiliations:OWNER){
        totalCount nodes{isFork stargazerCount primaryLanguage{name}}}
      contributionsCollection{contributionCalendar{totalContributions
        weeks{contributionDays{date contributionCount}}}}}}"""
    result=json.loads(subprocess.check_output(['gh','api','graphql','-f','query='+query]))
    user=result['data']['user']
    repos=user['repositories']
    owned=[r for r in repos['nodes'] if not r['isFork']]
    assert len(repos['nodes'])==repos['totalCount'], 'Add pagination for more than 100 repositories'
    cal=user['contributionsCollection']['contributionCalendar']
    days=[d for w in cal['weeks'] for d in w['contributionDays']]
    art=''
    for i,(num,desc) in enumerate([(cal['totalContributions'],'Contributions'),(sum(d['contributionCount']>0 for d in days),'Active days'),(repos['totalCount'],'Public repos'),(sum(r['stargazerCount'] for r in owned),'Stars earned')]):
        x=43+i*250
        art+=label(x,78,num,52,lime if i==0 else white,True)+label(x,112,desc,22,gray)
    for i,w in enumerate(cal['weeks']):
        for d in w['contributionDays']:
            n=d['contributionCount']
            color=['#29322f','#35594b','#48957a',mint,lime][sum(n>=v for v in (1,3,6,10))]
            y=148+18*(date.fromisoformat(d['date']).isoweekday()%7)
            art+=box(44+i*18,y,15,15,color)
    art+=label(44,307,'CONTRIBUTIONS  /  LAST 12 MONTHS',17,gray,True,True)
    art+=label(749,307,days[-1]['date']+'  /  GITHUB',17,mint,True,True)
    card('activity',1040,338,art)
    counts=Counter(r['primaryLanguage']['name'] for r in owned if r['primaryLanguage'])
    items=counts.most_common(5)
    total=sum(counts.values())
    if total>sum(n for _,n in items):
        items.append(('Other',total-sum(n for _,n in items)))
    art=label(44,53,'Primary languages',28,white,True)+label(665,51,f'{total} ORIGINAL REPOS WITH CODE',17,gray,True,True)
    x=44
    for i,((name,n),c) in enumerate(zip(items,[lime,mint,'#85adff','#b99dfc','#ffa988','#94a39c'])):
        width=952*n/total
        art+=box(round(x),78,round(width)-3,18,c,4)
        x+=width
        left=44+i*159
        art+=box(left,125,11,11,c,5)+label(left+17,137,name,19,white,True)+label(left+17,165,f'{n/total:.0%}',18,gray,False,True)
    card('languages',1040,195,art)

projects=[
('argus','Rust / eBPF','Filters packets with XDP and','syncs router configuration.'),
('aegis-waf','Rust / HTTP','Detects suspicious traffic and','limits floods of web requests.'),
('fortress-ws','Rust / Redis','Checks WebSocket connections','and enforces rate limits.'),
('SubHost-demo','Rust / Infrastructure','Combines distributed storage','with edge computing.'),
('lelouch','JavaScript / AI','Shrinks tool output before it','reaches a coding assistant.'),
('envforge','TypeScript / CLI','Validates config, masks secrets','and reloads settings on change.')]
def featured():
    for i,(name,stack,line1,line2) in enumerate(projects):
        c=lime if i%2==0 else mint
        art=label(33,51,stack,17,c,True,True)
        art+='<path d="M302 54l18-18m-16 0h16v16" stroke="'+c+'" stroke-width="3" fill="none"/>'
        art+=label(31,110,name,35,white,True)
        art+=label(32,151,line1,20,gray)+label(32,179,line2,20,gray)
        card(name,360,216,art)

if __name__=='__main__':
    stats()
    hero()
    featured()
