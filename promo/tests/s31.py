from playwright.sync_api import sync_playwright
import json
R='/home/claude/yesntgame';H=open(R+'/index.html').read()
with sync_playwright() as p:
    b=p.chromium.launch()
    def ctx(up=True):
        c=b.new_context(viewport={'width':390,'height':780})
        def h(r):
            u=r.request.url
            if 'yesnt.org' in u and not up:return r.abort() if up is False else r.fulfill(status=404,body='<h1>404</h1>',content_type='text/html')
            if 'goat' in u:return r.fulfill(path=R+'/goat.svg',content_type='image/svg+xml')
            if 'words.txt' in u:return r.fulfill(path=R+'/words.txt',content_type='text/plain')
            if u.split('?')[0].split('#')[0] in('https://yesnt.org/','https://yesntgame.vercel.app/'):return r.fulfill(body=H,content_type='text/html')
            r.abort()
        c.route('**/*',h);g=c.new_page();g.on('pageerror',lambda e:print('ERR',e));g.clock.set_fixed_time('2026-12-29T12:00:00');return c,g
    O='https://yesntgame.vercel.app/'
    sv={"n":3,"of":["garage","?","coffee"],"xi":1,"xa":None,"fin":0,"tr":1,"st":{"p":5,"w":4,"s":4,"m":4,"lw":2}}
    seed=lambda g,d,x='':g.evaluate("([d,x])=>{localStorage.setItem('yesnt',JSON.stringify(d));localStorage.setItem('yesntseen','1');if(x)localStorage.setItem('yesntme','1')}",[d,x])
    get=lambda g:g.evaluate("[location.href,localStorage.getItem('yesnt'),localStorage.getItem('yesntme'),mDaily.textContent]")
    c,g=ctx(False);g.goto(O);g.wait_for_timeout(400);print('1 new site down stays:',g.url)
    c,g=ctx(None);g.goto(O);g.wait_for_timeout(400);print('1b half set up stays:',g.url)
    c,g=ctx();g.route('https://yesnt.org/**',lambda r:r.abort());g.goto(O);seed(g,sv,1);g.unroute('https://yesnt.org/**');g.goto(O+'?ref=story');g.wait_for_timeout(900);print('2 moved:',get(g))
    st=json.loads(get(g)[1]);print('  same save',{k:st[k] for k in sv}==sv)
    ahead=dict(sv,st=dict(sv['st'],p=9,s=8));seed(g,ahead);g.goto(O);g.wait_for_timeout(900);print('3 newer save kept:',json.loads(get(g)[1])['st'])
    c,g=ctx();g.goto(O);g.wait_for_timeout(700);print('4 new player:',get(g))
    c,g=ctx();g.goto('https://yesnt.org/#save=%7Bbad');g.wait_for_timeout(300);print('5 junk link:',get(g))
    c,g=ctx();g.goto('https://yesnt.org/#save='+__import__('urllib.parse').parse.quote(json.dumps({'d':{'n':3,'of':['<img src=x>','ok'],'st':{'p':'<b>','s':'9'}}})));g.wait_for_timeout(300);print('6 cleaned:',get(g)[1])
