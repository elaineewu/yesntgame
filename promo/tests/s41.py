from playwright.sync_api import sync_playwright
import subprocess,time,json,datetime as dt,urllib.parse as up
sv=subprocess.Popen(['node','/tmp/srv.js']);time.sleep(1);B='http://127.0.0.1:8130'
H=open('/home/claude/yesntgame/index.html').read().replace('function dailyLabel(){','window.T=i=>!!D.f(D.ex[DS.xi][i]);window.G=()=>({D:D.n,DS,PAST});function dailyLabel(){')
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    def ctx(tz,when,vp=(390,780),store=None,url='/'):
        c=b.new_context(viewport={'width':vp[0],'height':vp[1]},timezone_id=tz,permissions=['clipboard-read','clipboard-write']);g=c.new_page();g.sent=[]
        g.on('pageerror',lambda e:print('ERR',e));g.on('request',lambda r:'api/count' in r.url and g.sent.append(r.post_data));g.route('**/fonts.g*/**',lambda r:r.abort())
        g.route(lambda u:u.split('?')[0].split('#')[0]==B+'/',lambda r:r.fulfill(body=H,content_type='text/html'))
        g.clock.install(time=dt.datetime.fromisoformat(when));g.add_init_script('window.countTest=1')
        if store:g.add_init_script('if(!localStorage.yesntseen){'+''.join(f"localStorage[{json.dumps(k)}]={json.dumps(v)};" for k,v in store.items())+'localStorage.yesntseen="1"}')
        g.goto(B+url);g.wait_for_timeout(300);return c,g
    def crack(g,win=True):
        for t in range(2):
            if not g.is_visible('#dty'):
                if g.is_visible('#dcrack'):g.click('#dcrack')
                else:break
            for i in range(5):g.click('#dty' if g.evaluate(f'T({i})')==win else '#dtn')
    rows=lambda g:g.locator('#plist li').all_inner_texts()
    # time zones at one instant: 10 PM ET Dec 30 = Dec 31 in Tokyo
    for tz in ['America/New_York','Asia/Tokyo','Pacific/Honolulu']:
        c,g=ctx(tz,'2026-12-31T03:00:00+00:00');g.click('#mPast');print(tz,rows(g));c.close()
    st={'p':2,'w':2,'s':2,'m':2,'lw':3}
    old={'n':3,'of':['garden'],'xi':1,'xa':None,'fin':1,'tr':2,'st':st}
    c,g=ctx('America/New_York','2026-12-30T17:00:00+00:00',store={'yesnt':json.dumps(old)})
    g.screenshot(path='/tmp/h1.png');g.click('#mPast');print('yesterday kept',rows(g));g.screenshot(path='/tmp/h2.png')
    g.click('#plist [data-n="2"]');g.fill('#din','garden');g.keyboard.press('Enter')
    g.click('#dq');g.click('#dtale');
    while g.is_visible('#snext'):g.click('#snext')
    print('story btn',g.inner_text('#splay'));g.click('#splay');
    if g.evaluate('document.getElementById("dhelp").open'):g.click('#dplay')
    print(g.evaluate('G()'));g.click('#dback');g.wait_for_timeout(150);print('half',rows(g),'focus',g.evaluate('document.activeElement.dataset.n'))
    g.click('#plist [data-n="2"]');crack(g);g.wait_for_timeout(100);g.screenshot(path='/tmp/h3.png',full_page=False);g.evaluate("document.getElementById('daily').scrollTop=0");g.click('#dshare');g.wait_for_timeout(100);print(g.evaluate('navigator.clipboard.readText()'));print(g.inner_text('#dnext'))
    g.click('#dback');g.click('#plist [data-n="1"]');crack(g,False);g.click('#dback');g.wait_for_timeout(150);print(rows(g));print('sent in archive',g.sent)
    g.click('#pback');print('home',g.inner_text('#mDaily'));g.click('#mDaily');print(g.evaluate('G()'));crack(g);print('streak',g.evaluate('G().DS.st'),g.sent[1:]);g.click('#dback');g.wait_for_timeout(150);print('after finish',g.inner_text('#mDaily'));g.reload();g.wait_for_timeout(200);g.click('#mPast');print('after reload',rows(g));pst=g.evaluate('localStorage.yesntpast');c.close()
    # past sundays + all 80 days open
    c,g=ctx('America/New_York','2027-03-20T17:00:00+00:00');g.click('#mPast');print(len(rows(g)),rows(g)[:3],[x for x in rows(g) if ' and ' in x][-1])
    for n in range(1,84):
        g.click(f'#plist [data-n="{n}"]')
        if g.is_visible('#dplay'):g.click('#dplay')
        crack(g);assert 'archive' in g.inner_text('#dnext');g.click('#dback')
    g.wait_for_timeout(150);print('cracked',sum('Cracked' in x for x in rows(g)),'overflow',g.evaluate('document.getElementById("past").scrollWidth'));g.click('#pback');print(g.evaluate('localStorage.yesnt'));c.close()
    # move
    c,g=ctx('America/New_York','2026-12-30T17:00:00+00:00',url='/#save='+up.quote(json.dumps({'yesntseen':'1','d':old,'p':json.loads(pst)|{'x':1,'9':None}})));print('moved',g.evaluate('localStorage.yesntpast'));c.close()
    c,g=ctx('America/New_York','2026-12-30T17:00:00+00:00',url='/?sunday');print('sunday hidden',not g.is_visible('#mPast'));c.close()
    c,g=ctx('America/New_York','2026-12-30T17:00:00+00:00',vp=(1200,800));g.screenshot(path='/tmp/h4.png');c.close()
    c,g=ctx('America/New_York','2026-12-30T17:00:00+00:00',vp=(320,600));g.screenshot(path='/tmp/h5.png');print('320 overflow',g.evaluate('document.getElementById("intro").scrollWidth'));c.close()
finally:sv.kill()
