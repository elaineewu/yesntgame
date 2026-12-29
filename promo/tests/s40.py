from playwright.sync_api import sync_playwright
import subprocess,time,json,urllib.request as U
sv=subprocess.Popen(['node','/tmp/srv.js']);time.sleep(1);B='http://127.0.0.1:8130'
get=lambda:json.loads(U.urlopen(B+'/api/count').read())
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    H=open('/home/claude/yesntgame/index.html').read().replace('let DS=dload();','let DS=dload();window.T=i=>!!D.f(D.ex[DS.xi][i]);')
    W='window coffee garden table music planet river bread street yellow'.split()
    def play(k,end,save=None,share=False):
        c=b.new_context(viewport={'width':390,'height':780},permissions=['clipboard-read','clipboard-write']);g=c.new_page();sent=[]
        g.on('pageerror',lambda e:print('ERR',e));g.on('request',lambda r:'api/count' in r.url and sent.append(r.post_data));g.route('**/fonts.g*/**',lambda r:r.abort())
        g.add_init_script('window.countTest=1;'+(f"if(!localStorage.yesnt)localStorage.yesnt='{json.dumps(save)}';localStorage.yesntseen='1'" if save else ''))
        g.route(lambda u:u.split('?')[0]==B+'/',lambda r:r.fulfill(body=H,content_type='text/html'))
        g.goto(B+'/');g.wait_for_timeout(300);g.click('#mDaily')
        if g.is_visible('#dplay'):g.click('#dplay')
        for w in W[:k]:g.fill('#din',w);g.keyboard.press('Enter')
        if not k:g.click('#dhint')
        if end:
            g.click('#dcrack')
            for i in range(5):g.click('#dty' if g.evaluate(f'T({i})') else '#dtn')
            if share:g.click('#dshare');g.wait_for_timeout(150);g.click('#dshare')
        g.wait_for_timeout(250);print(k,end,sent);c.close()
    st={'p':1,'w':1,'s':1,'m':1,'lw':1}
    play(2,True,share=True);play(4,False);play(10,False);play(0,False);play(1,True,save={'n':1,'of':['a'],'xi':1,'xa':None,'fin':1,'tr':1,'st':st});play(7,True)
    n=get()['days'][0]['n'];play(5,True,save={'n':n,'of':['garden'],'xi':0,'xa':None,'fin':0,'tr':1,'st':{**st,'p':0}},share=True) if False else None
    print(get())
    old={"n":1,"lost":1,"open":2,"start":2,"won":1,"words":10,"first":1}
    d=get();d['days']=[*d['days'],old,{"n":8+7,"open":5,"start":4}]
    g=b.new_page(viewport={'width':390,'height':900});g.on('pageerror',lambda e:print('ERR',e));g.route('**/api/count',lambda r:r.fulfill(body=json.dumps(d),content_type='application/json'))
    g.add_init_script("const R=Date.now;Date.now=()=>R()+(window.F||0)")
    g.goto(B+'/stats.html');g.wait_for_timeout(300);g.screenshot(path='/tmp/a.png')
    for i in range(3):
        a=g.locator('article').nth(i)
        for x in ['Percentages','Came back','Shared','Where people quit','The rule']:
            if x=='The rule':g.evaluate('window.F=40*864e5' if i else 'window.F=0')
            a.get_by_role('button',name=x).click();g.wait_for_timeout(200);print(i,x,'|',a.locator('section').inner_text().replace('\n',' / '))
            g.evaluate('window.F=0')
    a=g.locator('article').nth(0);a.get_by_role('button',name='Where people quit').click();g.screenshot(path='/tmp/b.png');print('overflow',g.evaluate('document.documentElement.scrollWidth'))
finally:sv.kill()
