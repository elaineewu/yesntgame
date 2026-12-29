from playwright.sync_api import sync_playwright
import subprocess,time,glob,base64,datetime as dt
fb=lambda n:base64.b64encode(open([x for x in glob.glob('/tmp/fo/**/*latin-wght-normal.woff2',recursive=True) if n in x and 'ext' not in x][0],'rb').read()).decode()
P,F=fb('pixelify'),fb('figtree')
GF=f'@font-face{{font-family:"Pixelify Sans";src:url(data:font/woff2;base64,{P});font-weight:400 700}}@font-face{{font-family:Figtree;src:url(data:font/woff2;base64,{F});font-weight:300 900}}'
GOAT=open('/home/claude/yesntgame/goat.svg').read().replace('<path fill="#ffcf4a" d="M0 0h16v16H0z"/>','')
sv=subprocess.Popen(['node','/tmp/srv2.js']);time.sleep(1);S=[]
try:
  with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':640},device_scale_factor=3,timezone_id='America/New_York',has_touch=True,is_mobile=True);g=c.new_page()
    g.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=GF,content_type='text/css'))
    g.clock.install(time=dt.datetime(2026,12,29,17,tzinfo=dt.timezone.utc));g.goto('http://127.0.0.1:8130/');g.wait_for_timeout(500);g.clock.run_for(1500);g.wait_for_timeout(200)
    def snap():g.wait_for_timeout(250);S.append(base64.b64encode(g.screenshot()).decode())
    snap();g.click('#mDaily');g.click('#dplay');snap()
    g.fill('#din','toilet');snap()
    def offer(w):g.fill('#din',w);g.click('#dgo');g.wait_for_timeout(400);print(w,g.inner_text('#dmsg'))
    offer('toilet');snap()
    for w in ['mermaid','crab','grandma','taxes','divorced']:offer(w)
    snap();g.click('#dcrack');snap()
    T=["Fitz has a secret rule. You have to guess it.","He likes banana.<br>He refuses apple.","Offer him any word you want","He says yes or no","Work out why","Then prove it.<br>Would he take this one?"]
    CSS=GF+'''*{box-sizing:border-box;margin:0;font-variant-ligatures:none!important}body{width:1080px;height:1350px;background:#2b1740;color:#fff4d6;font-family:Figtree;position:relative;overflow:hidden;text-align:center}
h1{position:absolute;left:64px;right:64px;top:56px;height:220px;display:grid;place-content:center;font:700 76px/1.12 "Pixelify Sans";text-wrap:balance}
.ph{position:absolute;left:210px;top:350px;width:660px;height:1100px;border:16px solid #fff4d6;border-radius:64px;overflow:hidden;background:#ffcf4a}.ph img{width:628px;display:block}
.pill{position:absolute;left:0;right:0;top:284px;font:800 36px/1 Figtree;color:#ffcf4a}'''
    pg=b.new_page(viewport={'width':1080,'height':1350});n=len(T)+1
    pill='<div class=pill>free online game · yesnt.org</div>'
    for i,(t,s) in enumerate(zip(T,S),1):
        pg.set_content(f'<style>{CSS}</style><h1>{t}</h1>{pill}<div class=ph><img src="data:image/png;base64,{s}"></div>');pg.wait_for_timeout(200);pg.screenshot(path=f'daily/fitz-play-{i}.png')
    pg.set_content(f'<style>{CSS}body{{background:#ffcf4a;color:#2b1740}}</style><h1 style="top:120px;height:330px;font-size:108px">Can you crack the rule?</h1><div style="position:absolute;left:72px;right:72px;top:510px;background:#d3223a;color:#fff;border:8px solid #2b1740;border-radius:14px;padding:44px;font:700 116px/1 Pixelify Sans">yesnt.org</div><div style="position:absolute;left:72px;right:72px;top:770px;font:700 52px/1.35 Figtree">Free. No download, no sign-up.<br>New shopkeeper every day.<br>Fitz is in the Archive.</div><div style="position:absolute;left:0;right:0;bottom:0;height:200px;background:#d3a472;border-top:26px solid #54723c"></div><div style="position:absolute;left:390px;bottom:70px;width:300px">{GOAT}</div>');pg.wait_for_timeout(200);pg.screenshot(path=f'daily/fitz-play-{n}.png')
finally:sv.kill()
