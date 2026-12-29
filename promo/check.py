"""python3 check.py word word ... : each word's yes or no under one day's rule (set the day in PZ(3) below)"""
import sys,json,subprocess,time
from playwright.sync_api import sync_playwright
sv=subprocess.Popen(['node','/tmp/srv2.js']);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.route('**/fonts.g*/**',lambda r:r.abort())
    H=open('/home/claude/yesntgame/index.html').read();k='function menu(){';assert H.count(k)==1
    g.route('http://127.0.0.1:8130/',lambda r:r.fulfill(body=H.replace(k,'window.PZ=puzzle;window.SETR=()=>REAL&&REAL.size;'+k),content_type='text/html'))
    g.goto('http://127.0.0.1:8130/');g.wait_for_timeout(1500)
    for n in (2,3,4):print(g.evaluate("n=>{const d=PZ(n);return JSON.stringify({n,t:d.t,p:d.p,rule:d.rule,pr:d.pr,ex:d.ex,dict:d.dict})}",n))
    print('real',g.evaluate('SETR()'))
    print(g.evaluate("ws=>{const d=PZ(3);return ws.map(w=>w+':'+(d.f(w)?'YES':'no')).join(' ')}",sys.argv[1:]))
finally:sv.kill()
