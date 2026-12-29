const http=require('http'),fs=require('fs'),db={};
http.createServer((q,s)=>{let b='';q.on('data',c=>b+=c).on('end',()=>s.end(JSON.stringify(JSON.parse(b).map(([c,k,f,v])=>{const h=db[k]=db[k]||{};if(c=='HINCRBY')return{result:h[f]=(h[f]||0)+v};if(c=='HMGET')return{result:[h.won==null?null:String(h.won),h.lost==null?null:String(h.lost)]};return{result:Object.entries(h).flatMap(([a,b])=>[a,String(b)])}}))))}).listen(8131);
if(!process.env.NODB){process.env.KV_REST_API_URL='http://127.0.0.1:8131';process.env.KV_REST_API_TOKEN='x'}
const api=require('/home/claude/yesntgame/api/count.js');
http.createServer((q,s)=>{let b='';q.on('data',c=>b+=c).on('end',()=>{const u=q.url.split('?')[0];if(u=='/api/count'){try{q.body=b?JSON.parse(b):undefined}catch(e){q.body=b}s.status=c=>(s.statusCode=c,s);s.json=o=>{s.setHeader('content-type','application/json');s.end(JSON.stringify(o))};return api(q,s)}
fs.readFile('/home/claude/yesntgame'+(u=='/'?'/index.html':u),(e,d)=>{if(e){s.statusCode=404;return s.end()}s.setHeader('content-type',u.endsWith('svg')?'image/svg+xml':u.endsWith('txt')?'text/plain':'text/html');s.end(d)})})}).listen(8130);
