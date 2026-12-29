from playwright.sync_api import sync_playwright
import subprocess,time,json,urllib.request as U,datetime as dt
sv=subprocess.Popen(['node','/tmp/srv2.js']);time.sleep(1);B='http://127.0.0.1:8130'
get=lambda q:U.urlopen(B+'/api/count'+q).read()
def post(e):U.urlopen(U.Request(B+'/api/count',json.dumps({'n':2,'end':e,'words':3,'hints':0,'tries':1}).encode(),{'Content-Type':'application/json'}))
H=open('/home/claude/yesntgame/index.html').read().replace('function dailyLabel(){','window.T=i=>!!D.f(D.ex[DS.xi][i]);function dailyLabel(){')
try:
  print(get('?n=2'));[post('won') for _ in range(6)];print(get('?n=2'));[post('lost') for _ in range(1)];print(get('?n=2'))
  for q in ['?n=99','?n=x','?n=0']:
    try:get(q);print('BAD')
    except U.HTTPError as e:print(q,e.code)
  with sync_playwright() as p:
    b=p.chromium.launch()
    def go(day,win,name,arc=None,url='/',down=False):
        g=b.new_context(viewport={'width':390,'height':900},timezone_id='America/New_York').new_page()
        g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort());g.route(lambda u:u.split('?')[0]==B+'/',lambda r:r.fulfill(body=H,content_type='text/html'))
        if down:g.route('**/api/**',lambda r:r.abort())
        g.clock.install(time=dt.datetime.fromisoformat(day+'T17:00:00+00:00'));g.goto(B+url);g.wait_for_timeout(200)
        if arc:g.click('#mPast');g.click(f'#plist [data-n="{arc}"]')
        else:g.click('#mDaily')
        if g.is_visible('#dplay'):g.click('#dplay')
        for t in range(2):
            if not g.is_visible('#dty'):
                if g.is_visible('#dcrack'):g.click('#dcrack')
                else:break
            for i in range(5):g.click('#dty' if g.evaluate(f'T({i})')==win else '#dtn')
        g.wait_for_timeout(250);print(name,'|',g.inner_text('#dbye').replace('\n',' / '));g.screenshot(path=f'/tmp/p_{name}.png')
    go('2026-12-28',True,'win');go('2026-12-28',False,'lose');go('2026-12-30',False,'arc',arc=2);go('2026-12-29',True,'few');go('2026-12-28',True,'down',down=True);go('2027-01-03',True,'sun')
    for d in range(30,32):go(f'2026-12-{d}',False,f'd{d}')
    go('2027-01-01',True,'j1');go('2027-01-02',False,'j2')
finally:sv.kill()
