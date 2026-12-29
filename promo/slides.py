"""Slide posts: python3 slides.py posts/<name>.json -> daily/<name>-1.png ... (1080x1350)"""
from playwright.sync_api import sync_playwright
import glob,base64,json,sys,html
D=json.load(open(sys.argv[1]));name=sys.argv[1].split('/')[-1][:-5];K=D['keeper'];S=D['shop']
fb=lambda n:base64.b64encode(open([x for x in glob.glob('/tmp/fo/**/*latin-wght-normal.woff2',recursive=True) if n in x and 'ext' not in x][0],'rb').read()).decode()
GOAT=open('/home/claude/yesntgame/goat.svg').read().replace('<path fill="#ffcf4a" d="M0 0h16v16H0z"/>','')
CSS=f'''@font-face{{font-family:PX;src:url(data:font/woff2;base64,{fb("pixelify")});font-weight:400 700}}@font-face{{font-family:FG;src:url(data:font/woff2;base64,{fb("figtree")});font-weight:300 900}}
*{{box-sizing:border-box;margin:0;font-variant-ligatures:none!important}}body{{width:1080px;height:1350px;background:#ffcf4a;color:#2b1740;font-family:FG;position:relative;overflow:hidden}}
.top,.bot{{position:absolute;left:72px;right:72px;display:flex;justify-content:space-between;font:700 40px/1 PX}}.top{{top:64px}}.bot{{bottom:52px;color:#fff4d6;z-index:3}}
.gr{{position:absolute;left:0;right:0;bottom:0;height:250px;background:#d3a472;border-top:26px solid #54723c}}.gr:after{{content:"";position:absolute;inset:auto 0 0;height:140px;background:#2b1740}}
img{{image-rendering:pixelated;position:absolute;z-index:2}}
h1{{position:absolute;left:72px;right:72px;top:190px;font:700 104px/1.08 PX;text-wrap:balance}}
.w{{position:absolute;left:72px;right:72px;top:180px;height:250px;display:grid;place-items:center;border-radius:14px;color:#fff;font:900 150px/1 FG}}.y{{background:#1f7a52}}.n{{background:#b3213a}}
.b{{position:absolute;left:72px;right:72px;top:500px;background:#fffdf6;border:7px solid #2b1740;border-radius:14px;padding:44px 48px 50px;font:700 66px/1.2 FG;text-wrap:balance}}.b:after{{content:"";position:absolute;left:200px;bottom:-41px;width:34px;height:34px;background:#fffdf6;border:7px solid #2b1740;border-top:0;border-left:0}}.b:after{{border-left:7px solid #2b1740;height:41px}}
.goat{{position:absolute;z-index:2}}.sub{{position:absolute;left:72px;right:72px;font:700 58px/1.25 FG;text-wrap:balance}}.go{{position:absolute;left:72px;right:72px;background:#d3223a;color:#fff;border:7px solid #2b1740;border-radius:14px;text-align:center;padding:34px;font:700 84px/1 PX}}'''
e=html.escape
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/fonts.g*/**',lambda r:r.abort())
    H=open('/home/claude/yesntgame/index.html').read();k='function menu(){';assert H.count(k)==1
    open('/tmp/spr.html','w').write(H.replace(k,'window.MAN=man;window.SHOPF=shop;window.O=()=>o;'+k));g.goto('file:///tmp/spr.html')
    man=g.evaluate("""([i])=>[0,.5,-.5].map(m=>{const c=document.createElement('canvas');c.width=28;c.height=40;MAN(c.getContext('2d'),i,14,38,1,0,0,m);return c.toDataURL()})""",[K])
    shop=g.evaluate(D['shopjs']) if 'shopjs' in D else None
    pg=b.new_page(viewport={'width':1080,'height':1350});n=len(D['words'])+2
    def out(i,body,mood=0,who=True,ex=''):
        pg.set_content(f'<style>{CSS}</style><div class=top><span>Yesn\'t</span><span style="font:800 34px/1.1 FG">{i}/{n}</span></div>{body}<div class=gr></div>{ex}'+(f'<img src="{man[mood]}" style="left:44px;bottom:104px;height:680px">' if who else '')+f'<div class=bot><span>yesnt.org</span><span>{"swipe >" if i<n else ""}</span></div>')
        pg.wait_for_timeout(200);pg.screenshot(path=f'/home/claude/promo/daily/{name}-{i}.png')
    G=lambda s:f'<div class=goat style="{s}">{GOAT}</div>'
    out(1,f'<h1>{D["hook"]}</h1>',0,ex=G('right:80px;bottom:112px;width:400px;transform:scaleX(-1)'))
    for i,(w,ok,q) in enumerate(D['words'],2):
        out(i,f'<div class="w {"y" if ok else "n"}" style="font-size:{min(150,1180//len(w))}px">{e(w)}</div><div class=b>{e(q)}</div>',1 if ok else 2,ex=f'<div style="position:absolute;right:72px;bottom:300px;font:700 210px/1 PX;color:{"#1f7a52" if ok else "#b3213a"}">{"yes" if ok else "no"}</div>')
    out(n,f'<h1 style="top:180px;font-size:104px">{D["end"]}</h1><div class=sub style="top:350px">{D["cta"]}</div><div class=go style="top:540px">yesnt.org</div>',0,ex=G('right:80px;bottom:112px;width:400px;transform:scaleX(-1)'))
