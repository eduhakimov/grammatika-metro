// Lingvix Grammar (qoida, mashq, test, tarjima) -> enterprise-1.json / enterprise-2.json
// Har bir birlikka 3 ta mashq ("Lingvix · ...") va bitta qo'shimcha qoida qo'shadi. Qayta ishga tushirsa ham ikkilanmaydi.
// Ishlatish: node tools/add_lingvix_grammar.js
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..');
global.window={GR:[]};
for(let i=1;i<=6;i++)eval(fs.readFileSync(path.join(__dirname,'lingvix-grammar','data-'+i+'.js'),'utf8'));
const GR=window.GR;
const txt=h=>h.replace(/<\/table>/g,'\n\n').replace(/<tr>/g,'\n').replace(/<\/t[hd]>/g,' | ').replace(/<br\s*\/?>/g,'\n').replace(/<\/p>|<\/div>|<\/li>/g,'\n').replace(/<[^>]+>/g,'')
  .replace(/&nbsp;/g,' ').replace(/&amp;/g,'&').replace(/[ \t]*\|[ \t]*\n/g,'\n').replace(/ \| +\|/g,' | ').replace(/\n[ \t]*\|[ \t]*/g,'\n').replace(/\n{3,}/g,'\n\n').trim();
const hint=s=>s.replace(/\(([^()]*[a-zA-Z'][^()]*)\)/g,'[$1]'); // blankdan keyingi "(" regex'ga ilinib qolmasin
const MARK='⁣'; // ko'rinmas belgi: shu belgi bilan boshlangan qoidalar qayta ishga tushirilganda almashtiriladi
let tot={ex:0,q:0};
for(const b of [1,2]){
  const f=path.join(root,'enterprise-'+b+'.json'),D=JSON.parse(fs.readFileSync(f,'utf8'));
  D.R=D.R.filter(r=>!r.startsWith(MARK)&&!r.startsWith('[LX]'));
  for(const U of D.u)U.ex=U.ex.filter(e=>!e[0].startsWith('Lingvix ·'));
  for(const g of GR.filter(x=>x.book===b)){
    const U=D.u.find(u=>u.id==='U'+g.n);if(!U){console.log('yoq',g.id);continue}
    const rule=MARK+g.t+'\n\n'+g.th.map(t=>'• '+t.h+'\n'+txt(t.p)+(t.ex&&t.ex.length?'\n'+t.ex.map(e=>'  '+e[0]+' — '+e[1]).join('\n'):'')).join('\n\n');
    D.R.push(rule);const ri=D.R.length-1;
    const gaps=g.g.map((q,i)=>[i+1,hint(q[0]),1,0,q[1]]);
    const tests=g.m.map((q,i)=>[i+1,q[0],0,q[1],q[2]]);
    const tr=g.t2.map((q,i)=>[i+1,q[0],3,0,q[1]]);
    U.ex.push(['Lingvix · Bo\'sh joyni to\'ldiring','Qoidani mustahkamlash',1,'Bo\'sh joyga mos so\'zni yozing.',ri,gaps,0,0]);
    U.ex.push(['Lingvix · Test','4 variantli',0,'To\'g\'ri javobni tanlang.',ri,tests,0,0]);
    U.ex.push(['Lingvix · O\'zbekchadan inglizchaga','Tarjima',2,'O\'zbekcha gapni inglizchaga o\'giring, so\'ng namunani solishtiring.',ri,tr,0,0]);
    tot.ex+=3;tot.q+=gaps.length+tests.length+tr.length;
  }
  fs.writeFileSync(f,JSON.stringify(D),'utf8');
}
console.log(tot);
