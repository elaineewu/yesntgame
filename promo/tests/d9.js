const fs=require('fs');const s=fs.readFileSync('index.html','utf8');const raw=fs.readFileSync('words.txt','utf8').trim().split('\n');
const N=new Function('R',s.split('/*DAY*/')[1].split('/*YAD*/')[0]+';REAL=R;return{TALES,puzzle,SUN,spl,sunday,SHOPS}')(new Set(raw.filter(w=>!w.endsWith('.'))));const WD=new Set(raw.map(w=>w.replace('.','')));
const Z=JSON.parse(fs.readFileSync('/tmp/z.json'));const top=[...WD].sort((a,b)=>(Z[b]||0)-(Z[a]||0)).slice(0,6000);
const K=['Mabel','Otis','Pru','Walt','Dot','Fitz','Inga','Bram'],D=['Mon','Tue','Wed','Thu','Fri','Sat'];let bad=0;
N.TALES.forEach((t,i)=>{const [r,f,p,y,n]=t,P=N.spl(p).map(x=>x.split('/')),Y=[...P.map(x=>x[0]),...N.spl(y)],Q=[...P.map(x=>x[1]),...N.spl(n)],b=[];Y.forEach(w=>f(w)||b.push('YESFAIL '+w));Q.forEach(w=>f(w)&&b.push('NOPASS '+w));[...Y,...Q].forEach(w=>WD.has(w)||b.push('DICT '+w));if(Y.length!=9||Q.length!=9||new Set([...Y,...Q]).size!=18)b.push('COUNT');bad+=b.length;
const H=top.filter(w=>f(w));console.log(Math.floor(i/6)+1,D[i%6],r.slice(0,60),(H.length/60).toFixed(1)+'%',b.join(', '))});
for(let n=1;n<=140;n++){const d=N.puzzle(n);[...d.ex.flat()].forEach(w=>{});if(d.ex.some(e=>{const c=e.filter(d.f).length;return c!=2&&c!=3})){bad++;console.log('EX',n)}}
console.log('BAD',bad,'shops',N.SHOPS.join(' '),'| d1',N.puzzle(1).rule,K[N.puzzle(1).p],'| d2',N.puzzle(2).rule,K[N.puzzle(2).p],'| repeat',N.puzzle(2).rule==N.puzzle(65).rule);
let run=0;for(let n=2;n<64;n++){const a=N.puzzle(n),b=N.puzzle(n+1),A=[a.p,a.two?.p],B=[b.p,b.two?.p];if(A.some(x=>x!=null&&B.includes(x)))console.log('same keeper in a row',n)}
for(const i of process.argv.slice(2)){const [a,b]=i.split(':');console.log('\n',N.TALES[(a-1)*6+ +b][0],'\n',top.filter(N.TALES[(a-1)*6+ +b][1]).slice(0,150).join(' '))}
