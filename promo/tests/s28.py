from playwright.sync_api import sync_playwright
import threading,http.server,functools,time,datetime
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',8127),functools.partial(Q,directory='/home/claude/yesntgame'));threading.Thread(target=sv.serve_forever,daemon=True).start();B='http://127.0.0.1:8127/'
H=open('/home/claude/yesntgame/index.html').read().replace('let DS=dload();','let DS=dload();window.T=i=>!!D.f(D.ex[DS.xi][i]);')
with sync_playwright() as p:
    b=p.chromium.launch()
    for k in list(range(0,64))+[-1]:
        slow=k==-1;d=datetime.date(2026,12,28)+datetime.timedelta(4 if slow else k)
        g=b.new_context(viewport={'width':360,'height':760},timezone_id='America/New_York').new_page();g.on('pageerror',lambda e:print('ERR',d,e));g.route('**/fonts.g*/**',lambda r:r.abort());g.route(lambda x:x.split('?')[0]==B,lambda r:r.fulfill(body=H,content_type='text/html'))
        fail=[1] if slow else []
        g.route('**/words.txt*',lambda r:(fail.pop(),r.abort()) if fail else r.continue_())
        g.clock.set_fixed_time(f'{d}T12:00:00-05:00');g.goto(B);g.wait_for_timeout(350);g.click('#mDaily');g.click('#dplay')
        def off(w):g.fill('#din',w);g.keyboard.press('Enter');return g.inner_text('#dmsg')
        if slow:print('slow |',off('window'));g.wait_for_timeout(500)
        m=[off(w) for w in('window','planet','snail','stone')]
        if slow or k in(4,6):print(d,m)
        a=g.evaluate("[...document.querySelectorAll('#dyes li,#dno li')].map(x=>x.parentNode.id+x.textContent).join()")
        g.reload();g.wait_for_timeout(500);g.click('#mDaily');a2=g.evaluate("[...document.querySelectorAll('#dyes li,#dno li')].map(x=>x.parentNode.id+x.textContent).join()")
        if sorted(a.split(','))!=sorted(a2.split(',')):print('RELOAD DIFF',d,a,a2)
        g.click('#dhint');g.click('#dhint');g.click('#dhint');g.click('#dcrack')
        for j in range(5):ok=g.evaluate(f'T({j})');g.click('#dty' if ok else '#dtn')
        g.wait_for_timeout(120);t=g.inner_text('#dres')
        if 'takes words that' not in t:print('NO RESULT',d,t[:200])
        o=g.evaluate('daily.scrollWidth-daily.clientWidth')
        if o>0:print('OVERFLOW',d,o)
        if k in(18,53):g.screenshot(path=f'/tmp/q{k}.png')
        g.context.close()
print('done')
