from playwright.sync_api import sync_playwright
import subprocess,time,datetime as dt,json
sv=subprocess.Popen(['node','/tmp/srv2.js']);time.sleep(1);B='http://127.0.0.1:8130'
try:
  with sync_playwright() as p:
    b=p.chromium.launch();seen=set()
    for d in range(2,10):
      for used,fin in [(1,1),(4,1),(7,1),(10,1),(3,2)]:
        g=b.new_context(viewport={'width':390,'height':780},timezone_id='America/New_York').new_page();g.on('pageerror',lambda e:print('ERR',e));g.route('**/fonts.g*/**',lambda r:r.abort())
        day=dt.datetime(2026,12,26,17,tzinfo=dt.timezone.utc)+dt.timedelta(days=d);g.clock.install(time=day)
        s=json.dumps({'n':d,'of':['garden']*used,'xi':1,'xa':None,'fin':fin,'tr':2,'st':{'p':1,'w':1,'s':1,'m':1,'lw':d}})
        g.add_init_script(f"localStorage.yesnt={json.dumps(s)};localStorage.yesntseen='1'");g.goto(B+'/');g.click('#mDaily');t=g.inner_text('#dres .rank');seen.add(t);print(d,used,fin,t);g.context.close()
    print(len(seen))
finally:sv.kill()
