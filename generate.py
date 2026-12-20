from pathlib import Path
from datetime import date
from html import escape
from collections import Counter
import subprocess, json
from base64 import b64encode

pink, blue, white, gray = '#ffbadb','#aabbff','#faf7ff','#c5c6e0'
def label(x,y,s,size=18,color=white,bold=False,mono=False):
    font = 'Consolas,monospace' if mono else 'Arial,Helvetica,sans-serif'
    return f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{color}">{escape(str(s))}</text>'

def box(x,y,w,h,c,r=3):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>'

def card(name,w,h,body):
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
    svg += box(5,5,w-10,h-10,'#141631',20) + body + '</svg>'
    Path('assets',name+'.svg').write_text(svg+'\n',encoding='utf8')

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
        art+=label(x,78,num,52,pink if i==0 else white,True)+label(x,112,desc,22,gray)
    for i,w in enumerate(cal['weeks']):
        for d in w['contributionDays']:
            n=d['contributionCount']
            color=['#282b4b','#444883','#786cb5',blue,pink][sum(n>=v for v in (1,3,6,10))]
            y=148+18*(date.fromisoformat(d['date']).isoweekday()%7)
            art+=box(44+i*18,y,15,15,color)
    art+=label(44,307,'CONTRIBUTIONS  /  LAST 12 MONTHS',17,gray,True,True)
    art+=label(749,307,days[-1]['date']+'  /  GITHUB',17,blue,True,True)
    card('activity',1040,338,art)
    counts=Counter(r['primaryLanguage']['name'] for r in owned if r['primaryLanguage'])
    items=counts.most_common(5)
    total=sum(counts.values())
    if total>sum(n for _,n in items):
        items.append(('Other',total-sum(n for _,n in items)))
    art=label(44,53,'Primary languages',28,white,True)+label(665,51,f'{total} ORIGINAL REPOS WITH CODE',17,gray,True,True)
    x=44
    for i,((name,n),c) in enumerate(zip(items,[pink,blue,'#85adff','#b99dfc','#ffa988','#94a39c'])):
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
        c=pink if i%2==0 else blue
        art=label(33,51,stack,17,c,True,True)
        art+='<path d="M302 54l18-18m-16 0h16v16" stroke="'+c+'" stroke-width="3" fill="none"/>'
        art+=label(31,110,name,35,white,True)
        art+=label(32,151,line1,20,gray)+label(32,179,line2,20,gray)
        card(name,360,216,art)

def arrow(x,y,c):
    return f'<path d="M{x} {y}l18-18m-16 0h16v16" stroke="{c}" stroke-width="3" fill="none"/>'

def section(key,title,num):
    sticker=b64encode(Path('stickers',key+'.png').read_bytes()).decode('ascii')
    art=f'<image x="20" y="10" width="112" height="112" href="data:image/png;base64,{sticker}"/>'
    art+=label(153,79,title,36,white,True)
    art+=label(937,74,'/ '+num,23,blue,True,True)
    card(key,1040,132,art)

research=[
('44518','liboqs','Verified','XMSS verification','Buffer overread'),
('5188','wolfSSL','Verified','X.509 name parsing','Integer underflow'),
('3229','wolfSSL','Verified','Certificate chain allocation','Integer overflow'),
('6325','wolfSSL','Attribution pending','Signature algorithm list','Out-of-bounds write'),
('104255','liboqs','Advisory only','LMS signing','LM-OTS key reuse')]
writing=[
    ('28 Aug 2026', 'The Bug Behind', 'the Bug', 'liboqs · Part 2', 'The Bug Behind the Bug: A Second Out-of-Bounds Read in liboqs’ LMS Verifier', 'https://medium.com/@FufuFaf1/the-bug-behind-the-bug-a-second-out-of-bounds-read-in-liboqs-lms-verifier-cf2dd57e55bd'),
    ('28 Aug 2026', 'Four Bytes', 'of Trust', 'liboqs · Part 1', 'Four Bytes of Trust: How a Length Check That Almost Existed Broke liboqs LMS Verifier', 'https://medium.com/@FufuFaf1/four-bytes-of-trust-how-a-length-check-that-almost-existed-broke-liboqs-lms-verifier-6705fdd68c7f'),
    ('18 Apr 2026', 'WolfSSL Hunting', 'Experience', 'Bahasa Indonesia', 'WolfSSL Hunting Experience: Cerita Dari Seorang Bug Hunter Pengangguran :V', 'https://medium.com/@FufuFaf1/wolfssl-hunting-experience-cerita-dari-seorang-bug-hunter-pengangguran-v-5b51cd55cefe'),
]
contacts=[
('HackerOne','https://hackerone.com/pelioro'),
('Bugcrowd','https://bugcrowd.com/JustAKids'),
('Intigriti','https://intigriti.com/zulfff'),
('XERJ','https://hub.xerj.org/contributors/zulfff'),
('LinkedIn','https://www.linkedin.com/in/muhammad-arya-arjuna-habibulah/'),
('X / Twitter','https://twitter.com/XDevTools'),
('Email','mailto:arjunaajalahla100@gmail.com'),
('Snake','https://raw.githubusercontent.com/zulfff/zulfff/output/github-contribution-grid-snake-dark.svg')]

def profile():
    base='https://github.com/zulfff'
    rows=[]
    def tile(name,alt,url='',width='100'):
        file='hero.png' if name=='hero' else name+'.svg'
        img=f'<img src="assets/{file}" width="{width}%" alt="{escape(alt)}"/>'
        rows.append(f'<a href="{url}">{img}</a>' if url else img)
    def heading(key,title,num):
        section(key,title,num)
        tile(key,title,'https://medium.com/@FufuFaf1' if key=='writing' else '')
    tile('hero','Arya · Security researcher and Rust developer · Anna Yamada',base)
    heading('overview','GitHub activity','01')
    tile('activity','GitHub contributions, public repositories and stars',base+'?tab=overview')
    tile('languages','Primary languages by repository',base+'?tab=repositories')
    heading('projects','Featured projects','02')
    for name,stack,a,b in projects:
        owner='https://github.com/FortressCommunity' if name=='fortress-ws' else base
        tile(name,name+' · '+a+' '+b,owner+'/'+name,'33.33')
    heading('research','Security research','03')
    for n,lib,status,a,b in research:
        key='CVE-2026-'+n
        c=blue if status=='Verified' else pink
        art=label(30,48,status,18,c,True,True)+arrow(308,49,c)
        art+=label(29,95,key,29,white,True)
        art+=label(30,132,lib,21,c,True)+label(30,171,a,20,gray)+label(30,199,b,20,gray)
        card(key,360,232,art)
        tile(key,' · '.join([key,lib,status,a,b]),'disclosures.md#'+key.lower(),'33.33')
    art=label(30,48,'Research index',18,pink,True,True)+arrow(308,49,pink)
    art+=label(29,95,'Disclosure notes',30,white,True)+label(30,132,'3 verified',21,blue,True)
    art+=label(30,171,'1 attribution pending',20,gray)+label(30,199,'1 advisory only',20,gray)
    card('index',360,232,art)
    tile('index','All disclosure notes, sources and patches','disclosures.md','33.33')
    heading('writing','Latest writing','04')
    for i,(published,a,b,tag,title,url) in enumerate(writing):
        c=blue if i==1 else pink
        art=label(30,48,published,18,c,True,True)+arrow(308,49,c)
        art+=label(29,98,a,30,white,True)+label(29,134,b,30,white,True)
        art+=label(30,182,tag,20,gray)
        key='article'+str(i)
        card(key,360,216,art)
        tile(key,title,url,'33.33')
    heading('stack','Tools & languages','05')
    for i,(title,lines) in enumerate([
        ('Languages',['Rust · Go · C · C++','Python · TypeScript','JavaScript · Bash']),
        ('Development',['Linux · Docker · Kubernetes','Node.js · Redis','Git · GitHub · Neovim']),
        ('Research',['Ghidra · radare2 · Impacket','ffuf · Nuclei · Amass','BloodHound'])]):
        art=label(30,55,title,28,blue if i==1 else pink,True)
        for j,line in enumerate(lines):
            art+=label(30,98+j*32,line,20,gray)
        card('tools'+str(i),360,201,art)
        tile('tools'+str(i),title+' · '+' · '.join(lines),width='33.33')
    heading('links','Profile links','06')
    for i,(name,url) in enumerate(contacts):
        card('link'+str(i),270,90,label(26,54,name,24,white,True)+arrow(220,54,pink if i%2 else blue))
        tile('link'+str(i),name,url,'25')
    Path('README.md').write_text('<div align="center">\n'+''.join(rows)+'\n</div>\n',encoding='utf8')

if __name__=='__main__':
    stats()
    featured()
    profile()
