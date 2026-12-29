from playwright.sync_api import sync_playwright
import subprocess,time,base64,datetime as dt,re
src=open('howto.py').read().split('sv=subprocess')[0];exec(src)
sv=subprocess.Popen(['node','/tmp/srv2.js']);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':390,'height':760},device_scale_factor=3,timezone_id='America/New_York',has_touch=True,is_mobile=True)
    for pre in (['salmon','tuna','crab'],):
        g=c.new_page();g.route('**/fonts.googleapis.com/**',lambda r:r.fulfill(body=GF,content_type='text/css'))
        g.clock.install(time=dt.datetime(2026,12,29,17,tzinfo=dt.timezone.utc));g.goto('http://127.0.0.1:8130/');g.evaluate("localStorage.clear();localStorage.yesntseen='1'");g.reload();g.wait_for_timeout(500);g.click('#mDaily')
        for w in pre+['mom']:g.fill('#din',w);g.click('#dgo');g.wait_for_timeout(450)
        m=g.inner_text('#dmsg');print(pre,m)
        break
    bx=lambda q:g.locator(q).bounding_box()
    def sh(y,z):return base64.b64encode(g.screenshot(clip={'x':0,'y':y,'width':390,'height':z-y})).decode()
    v=bx('#dv');s0=sh(v['y']-8,v['y']+v['height']);m=bx('#dmsg');s=sh(bx('#dcols')['y']-10,m['y']+m['height']+4)
    pg=b.new_page(viewport={'width':1080,'height':1350})
    pg.set_content(f'''<style>{GF}*{{box-sizing:border-box;margin:0;font-variant-ligatures:none!important}}body{{width:1080px;height:1350px;background:#fff;color:#111;font-family:Figtree;display:flex;flex-direction:column;justify-content:space-between}}p{{font:700 55px/1.32 Figtree;padding:34px 115px 16px}}p b{{font-weight:800;color:#b3213a}}img{{display:block;width:100%}}section{{width:850px;margin:0 auto;border:8px solid #2b1740;border-radius:18px;overflow:hidden;background:#ffcf4a}}div{{background:#2b1740;color:#ffcf4a;text-align:center;font:700 50px/1 "Pixelify Sans";padding:28px}}</style>
<p>me: so you sell fish. <br>salmon? tuna? crab?<br><b>fitz:</b> no. no. no.<br>me: fine. your mom?<br><b>fitz:</b></p><section><img src="data:image/png;base64,{s0}"><img src="data:image/png;base64,{s}"></section><div>play free: yesnt.org</div>''')
    pg.wait_for_timeout(250);print(pg.evaluate('document.documentElement.scrollHeight'));pg.screenshot(path='daily/fitz-meme.png')
finally:sv.kill()
