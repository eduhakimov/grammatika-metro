/* ---------- Enterprise Grammar (Enterprise 1-4: nazariya -> mashq) ---------- */
const ENT={d:{},p:null};
const entKey=(b,u,e)=>["en",b,u,e].join("|");
const entLes=(()=>{const r={};for(const l in ENTMAP)ENTMAP[l].forEach(x=>{const k=x.slice(0,3).join("|");(r[k]=r[k]||[]).push(l)});return r})();
const entEsc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
const entGap=s=>entEsc(s).replace(/_{2,}\s*\(?\d*\)?\s*_*/g,'<span class="gap"></span>');
const entAlts=a=>String(a).split("|").map(x=>x.trim()).filter(Boolean);
function entLoad(b){
  if(ENT.d[b])return Promise.resolve(ENT.d[b]);
  return fetch("enterprise-"+b+".json").then(r=>{if(!r.ok)throw 0;return r.json()}).then(d=>(ENT.d[b]=d));
}
function entBadge(id){
  const l=ENTMAP[id];if(!l)return "";
  const bs=l.map(x=>P.best[entKey(...x)]).filter(b=>b!=null);
  return `<small class="st-tm st-en${bs.length?" has":""}">Enterprise: ${bs.length?Math.max(...bs)+"% · ":""}${bs.length}/${l.length}</small>`;
}
function entBanner(){
  const done=Object.keys(P.best).filter(k=>k.startsWith("en|")).length;
  return `<section class="tm-ban en-ban"><div class="tm-ban-t"><p class="eyebrow">Enterprise Grammar</p><h2>Avval qoida, keyin mashq.</h2>
    <p class="lead">Enterprise 1–4 darsliklari: har bir mavzuning qisqa nazariyasi va uning mashqlari yonma-yon. Hammasi tinglash tugmalari bilan.</p>
    <div class="hero-act"><a class="btn pri" href="#enterprise">Enterprise'ni ochish</a></div></div>
    <div class="tm-ban-s"><div><b>${ENTSTAT.ex}</b><span>mashq</span></div><div><b>${ENTSTAT.q.toLocaleString("en")}</b><span>savol</span></div><div><b>${done}</b><span>siz yechgan</span></div></div></section>`;
}
function entMore(id){
  const l=ENTMAP[id];if(!l)return "";
  const sh=l.slice(0,6);
  return `<section class="blk tm-more"><h2>Enterprise mashqlari</h2><p class="cap">Enterprise Grammar darsligidagi shu mavzuga oid mashqlar: avval qoida, keyin topshiriqlar.</p><div class="tm-rows">${sh.map(x=>{const b=P.best[entKey(...x)];return `<a class="tm-row" href="#enterprise/${x.slice(0,3).join("/")}"><span>${entEsc(x[3])} <small>Enterprise ${x[0]} · ${x[1]+1}-bo'lim</small></span><em class="${b!=null?"has":""}">${b!=null?b+"%":"Boshlash"}</em></a>`}).join("")}</div>${l.length>6?`<p class="cap"><a href="#enterprise">Yana ${l.length-6} ta mashq Enterprise bo'limida</a></p>`:""}</section>`;
}
const entLinks=(b,u,idx,label)=>{
  const s=new Set();idx.forEach(e=>(entLes[[b,u,e].join("|")]||[]).forEach(l=>s.add(l)));
  const ls=[...s].filter(l=>byId[l]).slice(0,3);
  return ls.length?`<p class="tm-th"><b>${label}</b> ${ls.map(l=>`<a href="#dars-${l}">${byId[l].t}</a>`).join(", ")}</p>`:"";
};
function entFull(ex,q){
  const [n,stem,k,op,an]=q;
  if(k===0)return (stem?stem+". ":"")+op[an];
  if(k===3)return entAlts(an)[0]||"";
  const a=entAlts(an)[0]||"";
  if(stem){
    const nb=(stem.match(/_{2,}\s*\(?\d*\)?\s*_*/g)||[]).length;
    if(!nb)return stem+". "+a;
    const parts=a.split(", ");let i=0;
    return stem.replace(/_{2,}\s*\(?\d*\)?\s*_*/g,()=>" "+(nb===1?a:(parts.length===nb?parts[i++]:(i++===0?a:"…")))+" ").replace(/\s+/g," ").replace(/\s+([.,?!])/g,"$1").trim();
  }
  const p=(ex[6]||[]).find(x=>x[1].includes(n));if(!p)return a;
  const s=p[0].split(/(?<=[.!?])\s+/).find(x=>new RegExp("__\\(?"+n+"\\)?__").test(x));
  return s?s.replace(new RegExp("__\\(?"+n+"\\)?__"),a):a;
}
function entQText(ex,q){
  if(q[1])return q[1];
  const p=(ex[6]||[]).find(x=>x[1].includes(q[0]));if(!p)return "";
  return p[0].split(/(?<=[.!?])\s+/).find(x=>new RegExp("__\\(?"+q[0]+"\\)?__").test(x))||"";
}
/* ---------- Nazariya: matnni grafik kartalarga aylantirish (hammasi kitobdagi matndan) ---------- */
const RX_UZ=/(^|[^a-z])(va|bilan|uchun|yoki|ham|emas|ish|gap|fe'l|odatda|dan|ga|ni|ning|lar|moq|yo'q|hozir|keyin|oldin|so'z|daraja|shakl|ishlat|kerak|mumkin|bo'l|qil|aniq|davom|holat|kelajak|o'tmish|ega|to'ldiruvchi|bo'lgan|bo'lsa|qoida|misol)[a-z']*/i;
const RX_EN=/\b(the|a|an|is|are|was|were|am|to|of|in|on|at|i|he|she|it|we|you|they|my|his|her|their|your|our|have|has|had|will|would|not|and|for|with|that|this|be|been|do|does|did|don't|doesn't|didn't|can|could|if|when|by|from|there|what|who)\b/gi;
const RX_UZ2=/[og]'|\s[—–+]\s|;|\b\w+(iladi|ladi|ydi|moq|lik|siz|dagi|larni|lar|ning|dan|ga|ni)\b/;
const entIsEn=s=>{const w=s.trim().split(/\s+/);if(w.length<3)return false;if(RX_UZ.test(s)||RX_UZ2.test(s)||!/^[A-Z]/.test(s.trim()))return false;return (s.match(RX_EN)||[]).length>=2};
const ENT_PAL=["#FF6B35","#5FD3A0","#F2B84B","#B58CFF","#4FB3FF","#FF7AA8"];
const ENT_AUX=/^(am|is|are|was|were|be|been|being|have|has|had|having|will|would|shall|should|can|could|may|might|must|do|does|did|don't|doesn't|didn't|not|n't|won't|to|used to|going to)$/i;
const entFormula=f=>f.split(/\s*\+\s*/).map(p=>{const q=p.trim();if(!q)return "";const cls=/^(V\d|V$|-ing|-ed|-s|-es|verb|infinitive|base|bare|past participle|participle|\(?V)/i.test(q)?"fv":ENT_AUX.test(q.replace(/\/.*/,""))||ENT_AUX.test(q)?"fa":/^(subject|ega|S|noun|ot|adj|sifat|object|to'ldiruvchi)/i.test(q)?"fs":"fo";return `<span class="fx ${cls}">${entEsc(q)}</span>`}).filter(Boolean).join('<i class="fp">+</i>');
const ENW=new Set("am is are was were be been have has had do does did will would shall should can could may might must a an the some any no much many few little in on at to by for with from of up out off over under about who whom whose which what when where why how this that these those i me he him she her it we us they them my your his its our their mine yours ours theirs myself yourself himself herself itself ourselves themselves yourselves one ones each every all both either neither other another more most less least too enough very quite so such as like than if unless while until before after since during already yet just ever never still always often usually sometimes not n't don't doesn't didn't isn't aren't wasn't weren't won't can't couldn't shouldn't mustn't needn't".split(" "));
const entInl=s=>entEsc(s).replace(/\s*→\s*/g," → ").replace(/\(([^()]{1,60})\)/g,(m,x)=>/[A-Za-z]/.test(x)&&!RX_UZ.test(x)?`<span class="en">(${x})</span>`:m).replace(/\b[A-Za-z']+(?:\s*\/\s*[A-Za-z']+)+/g,m=>m.split(/\s*\/\s*/).every(w=>ENW.has(w.toLowerCase()))?`<span class="en">${m}</span>`:m).replace(/(-ing|-ed|-s\/-es|V3|V1|V2)\b/g,'<span class="en">$1</span>');
const NEG=/(ishlatilmaydi|olmaydi|bo'lmaydi|mumkin emas|ishlatib bo'lmaydi|ishlatmang|qo'llanmaydi|kelmaydi|qo'yilmaydi)/i;
function entTable(rows){
  const cells=rows.map(r=>r.split("|").map(c=>c.trim()));
  const hd=cells[0],body=cells.slice(1);
  return `<div class="rx-tw"><table class="rx-t"><thead><tr>${hd.map(c=>`<th>${entInl(c)}</th>`).join("")}</tr></thead><tbody>${body.map(r=>`<tr>${r.map((c,i)=>`<td${i===0?' class="k"':""}>${entInl(c)}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
}
// matnni qavs tashqarisidagi belgi bo'yicha bo'lish
function entTop(s,test){
  const o=[];let d=0,a=0;
  for(let i=0;i<s.length;i++){const c=s[i];if(c==="(")d++;else if(c===")")d=Math.max(0,d-1);else if(!d&&test(s,i)){o.push(s.slice(a,i+1));a=i+1}}
  o.push(s.slice(a));return o.map(x=>x.trim()).filter(Boolean);
}
// uzun qoida matni -> "kalit | izoh" qatorlari va so'z belgilari
function entRows(body){
  const segs=entTop(body,(s,i)=>s[i]===";"||(s[i]==="."&&/\s/.test(s[i+1]||"")&&!/^\s\(/.test(s.slice(i+1,i+3))&&!/(^|[\s(.])[a-z]$/i.test(s.slice(0,i)))||(/[!?]/.test(s[i])&&/^\s["A-Z]/.test(s.slice(i+1,i+3)))).reduce((o,x)=>{
      x=x.replace(/[;.]$/,m=>m==="."&&/\s[a-z']+ [a-z']+/i.test(x)&&!/[—:+=]/.test(x)?".":"").trim();if(!x)return o;
      if(/^[→—–·\/]/.test(x)&&o.length)o[o.length-1]+=" "+x;else o.push(x);return o},[]);
  const uzOut=x=>RX_UZ.test(x.replace(/\([^()]*\)/g,""));
  const chips=v=>{
    const it=entTop(v,(s,i)=>s[i]===",").map(x=>x.replace(/,$/,"").trim());let tail="";
    if(/(^|, )[^,]*bilan tugasa/.test(v))return null;
    const bare=x=>x.replace(/\([^()]*\)/g,""),L=it.length-1;
    if(it.length<3||it.some((x,i)=>x.length>(i<L?58:95)||/[—;]|[.!?]\s/.test(bare(x))))return null;
    it[L]=it[L].replace(/([^.])\.$/,"$1");
    // ro'yxat oxiridagi umumiy qo'shimcha: "suggest + -ing", "want fe'llaridan keyin"
    const p=it[L].match(/^([^+(]+?) (\+ .+)$/);
    if(p&&it.slice(0,L).every(x=>!x.includes("+"))){it[L]=p[1];tail=p[2]}
    else if(it.slice(0,L).every(x=>!uzOut(x))){const w=it[L].split(" "),n=w.findIndex((x,i)=>i&&/^(fe'l|sifat|ot(lar)?$|kabi|shakl|passivga|o'zgarmaydi|o'tmaydi|dan$|so'z)/.test(x));if(n>0){tail=w.slice(n).join(" ");it[L]=w.slice(0,n).join(" ")}}
    if(!tail&&uzOut(it[0])&&!uzOut(it[1])&&!uzOut(it[2])&&!/^(modal|zamon)/.test(it[0]))return null;
    return [it,tail]};
  const val=v=>{const c=chips(v);return c?`<div class="rx-sig">${c[0].map(x=>`<span class="rx-chip">${entInl(x)}</span>`).join("")}${c[1]?`<span class="rx-tail">${entInl(c[1])}</span>`:""}</div>`:`<p>${entInl(v)}</p>`};
  const rows=segs.flatMap(s=>{const q=entTop(s,(x,i)=>x[i]===",").map(x=>x.replace(/,$/,""));return q.length>1&&q.every(x=>/\s—\s/.test(x))?q:[s]}).map(s=>{
    let m=s.match(/^([^()+]{2,40}?) \+ ([^/]*?) \/ \+ (.+)$/);
    if(m)return [m[1],`<p>${entInl("+ "+m[2])}</p><p>${entInl("+ "+m[3])}</p>`];
    let k=entTop(s,(q,i)=>/^\s[—–]\s/.test(q.slice(i,i+3)));
    if(k.length>1&&k[0].length<=72)return [k[0],val(s.slice(s.indexOf(k[0])+k[0].length).replace(/^\s*[—–]\s*/,""))];
    k=entTop(s,(q,i)=>q[i]===":"&&/\s/.test(q[i+1]||""));
    if(k.length>1&&k[0].length<=120)return [k[0].replace(/:$/,""),val(s.slice(s.indexOf(k[0])+k[0].length).trim())];
    m=s.match(/^([^()]{2,48}) \(([^()]{3,140})\)$/);
    if(m)return [m[1],`<p>${entInl(m[2])}</p>`];
    m=s.match(/^([^→"]{1,48}?)\s*→\s*([^→"]+)$/);
    if(m)return [m[1],`<p class="to">${entInl(m[2])}</p>`];
    return ["",val(s)];
  });
  if(rows.length<2&&!/rx-chip/.test(rows.map(r=>r[1]).join("")))return "";
  return `<div class="rx-rows">${rows.map(([k,v])=>`<div class="rx-r${k?"":" one"}">${k?`<b>${entInl(k)}</b>`:""}<div>${v}</div></div>`).join("")}</div>`;
}
function entBullet(raw,ci){
  let t=raw.replace(/^•\s*/,"").trim(),sig=[],ex=[],tiles=[],formula="",title="",tab="";
  // jadval satrlari ("a | b | c")
  const lines=t.split("\n"),rest=[],tr=[];
  lines.forEach(l=>{if(/\s\|\s/.test(l))tr.push(l);else if(/^\s{2,}\S.* — /.test(l)){const p=l.trim().split(" — ");const h=p.length>3&&p.length%2===0?p.length/2:1;ex.push([p.slice(0,h).join(" — "),p.slice(h).join(" — ")])}else rest.push(l)});
  if(tr.length>1)tab=entTable(tr);else if(tr.length)rest.push(tr.join("\n"));
  // birinchi satr nuqtasiz va qisqa bo'lsa, u sarlavha
  const rl=rest.map(l=>l.replace(/\s+/g," ").trim().replace(/^[–-]\s+/,"")).filter(Boolean);let hd1=false;
  if(rl.length>1&&rl[0].length<=60&&!/[.!?:;,]$/.test(rl[0])){title=rl.shift();hd1=true}
  t=rl.map((l,i)=>i<rl.length-1&&!/[.!?:;,]$/.test(l)?l+".":l).join(" ").trim();
  // signal so'zlar
  t=t.replace(/(Vaqt so'zlari|Signal so'zlar|Kalit so'zlar|Vaqt ravishlari|Signal)\s*:\s*([^.]*(?:\.[a-z]\.)?[^.]*)\.?/gi,(m,h,l)=>{l.split(/\s*,\s*/).forEach(x=>{x=x.trim();if(x&&x.length<40)sig.push(x)});return ""});
  // sarlavha: birinchi " — " yoki ": "
  const m=hd1?null:t.match(/^(.{2,80}?)(\s[—–]\s|:\s)(.*)$/);
  if(m&&!/[.!?]\s/.test(m[1])){title=m[1];t=m[3]}
  const fm=title.match(/\(([^()]*(?:\+|V\d|-ing)[^()]*)\)/);
  if(fm){formula=fm[1];title=title.replace(fm[0],"").trim()}
  else{const f2=t.match(/^\(([^()]*(?:\+|V\d|-ing)[^()]*)\)\s*[—–:-]?\s*/);if(f2){formula=f2[1];t=t.slice(f2[0].length)}}
  // a → b juftliklari
  { const AR=/((?:[A-Za-z']+\s\+\s)?-?[A-Za-z']+(?:\s[A-Za-z']+)?)\s*→\s*(-?[A-Za-z']+(?:\s[A-Za-z']+){0,2})/g,am=[...t.matchAll(AR)],
      // "can→could/…", "hozir → to + V", "a → b → c" bo'lsa hammasi matn (qator) bo'lib qoladi
      hard=x=>/([\/\w'→]|→\s)$/.test(t.slice(0,x.index))||/^\s*([\/+→]|[\w'])/.test(t.slice(x.index+x[0].length)),
      soft=x=>/^\s*\(/.test(t.slice(x.index+x[0].length))||(RX_UZ.test(x[1])&&!/^undosh/.test(x[1]))||(RX_UZ.test(x[2])&&!/^go/.test(x[2]));
    if(!am.some(hard))am.filter(x=>!soft(x)).reverse().forEach(x=>{tiles.unshift([x[1],x[2]]);t=t.slice(0,x.index)+t.slice(x.index+x[0].length)}) }
  // So'z (ma'no) ro'yxati -> plitkalar
  { const WM=/(?<![A-Za-z'])([A-Z][A-Za-z']*(?: [A-Za-z']+){0,2}) \(([^()A-Z][^()]{2,40})\)/g,fw=[...t.matchAll(WM)].filter(x=>!ENW.has(x[1].toLowerCase())||/^[A-Z]/.test(x[1]));
    if(fw.length>=4){fw.forEach(x=>tiles.push([x[1],x[2]]));let u=t;fw.forEach(x=>{u=u.replace(x[0],"")});t=u.replace(/(^|[.:]) *[,;] */g,"$1 ").replace(/\s*,\s*(?=[,.;]|$)/g,"").replace(/\s+/g," ").trim()} }
  // a – b – c zanjirlari (qiyosiy darajalar): 3 qismli plitka
  t=t.replace(/(?<![A-Za-z'])([a-z']{2,14}) [–-] ([a-z']{2,14}) [–-] ((?:the )?[a-z']{2,14})(?![A-Za-z'])/g,(m,a,b,c)=>{tiles.push([a,b,c]);return ""}).replace(/\(\s*[,;\s]*\)/g,"");
  // a – b juftliklari (3 va undan ko'p): shakl o'zgarishi plitkalari
  { const PR=/(?<![A-Za-z'–-]\s)\b([A-Za-z']{2,14})\s[–-]\s([A-Za-z']{2,14})\b(?!\s[–-]\s)/g,found=[...t.matchAll(PR)].filter(x=>!RX_UZ.test(x[1])&&!RX_UZ.test(x[2])&&!ENW.has(x[1].toLowerCase()));
    if(found.length>=3){found.forEach(x=>tiles.push([x[1],x[2]]));let u=t;found.forEach(x=>{u=u.replace(x[0],"")});t=u.replace(/\(\s*[,;\s]*\)/g,"").replace(/\s*,\s*(?=[,.;)]|$)/g,"").replace(/\s+/g," ")} }
  // ikki nuqtadan keyingi inglizcha gap -> misol
  t=t.replace(/:\s+([A-Z][^.!?:()]{6,120}[.!?])(?!\s*[—–→)])/g,(m,x)=>entIsEn(x)?(ex.push([x,""]),". "):m).replace(/:\s*(?=[.:]|$)/g,"").replace(/\.\s*\.\s/g,". ");
  // misol gaplar: qavs ichida yoki gap sifatida
  t=t.replace(/\(([^()]{8,200})\)/g,(m,x)=>{if(entIsEn(x)){x.split(/\s*;\s*|(?<=[.!?])\s+(?=[A-Z])/).forEach(y=>ex.push([y.replace(/^e\.g\.\s*/i,""),""]));return ""}return m});
  const sents=t.split(/(?<=[.!?])\s+(?![—–→·\/])/).filter(Boolean),keep=[],dq=[];
  sents.forEach(s=>{if(entIsEn(s)&&s.length<160)ex.push([s.replace(/[.]$/,m=>m),""]);else if(NEG.test(s))dq.push(s);else keep.push(s)});
  let body=keep.join(" ").replace(/:\s*[,;]\s*/g,": ").replace(/^[\s.,;:]+$/,"").replace(/\(\s*[.,_…\s]*\)/g,"").replace(/\s*[;:,]\s*(?=[;:,.]|$)/g,"").replace(/\s+([.,;:])/g,"$1").replace(/[;,:]\s*$/,"").trim(),list=[];
  { // 6 va undan ortiq qisqa inglizcha so'zlar ro'yxati -> chiplar
    const m1=body.match(/^([^.]*?)(?:\.|$)/),seg=m1?m1[1]:"";
    const items=seg.split(/\s*,\s*/);
    if(items.length>=6&&items.every(x=>x&&x.length<=24&&x.split(" ").length<=3&&!RX_UZ.test(x)&&/^[A-Za-z' ()=\/-]+$/.test(x))){list=items;body=body.slice(seg.length).replace(/^\.\s*/,"")}
  }
  const c=ENT_PAL[ci%ENT_PAL.length];
  const secs=[];
  if(body){
    // sarlavha " — " dan olingan, lekin qolgan qismda ham shunday juftlar bo'lsa, u birinchi qatorga qaytadi
    let b2=body;const plain=!tiles.length&&!list.length&&!tab&&!ex.length&&!sig.length&&!dq.length,kd=/[—–]/.test(m?m[2]:"");
    if(kd&&title&&!formula&&/[;.]\s[^;.()]{2,72}\s—\s/.test(body)){b2=title+" — "+body}
    const rw=b2.length>=(plain?90:150)?entRows(b2):"";
    if(rw&&b2!==body)title="";
    secs.push(rw||`<p class="rx-p">${entInl(body)}</p>`);
  }
  if(list.length)secs.push(`<div class="rx-sig">${list.map(x=>`<span class="rx-chip">${entEsc(x)}</span>`).join("")}</div>`);
  if(tiles.length)secs.push(`<div class="rx-tiles">${tiles.map(p=>`<span class="rx-tile">${p.map((x,k)=>(k?'<i>→</i>':'')+`<b${k?' class="o"':''}>${entEsc(x)}</b>`).join("")}</span>`).join("")}</div>`);
  if(tab)secs.push(tab);
  if(ex.length)secs.push(`<div class="rx-ex"><span class="rx-l"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16v11H8l-4 4z"/></svg>Misollar</span>${ex.map(([e,u])=>`<div class="rx-e"><span class="rx-en">${entEsc(e)}</span>${u?`<span class="rx-uz">${entEsc(u)}</span>`:""}${typeof tmSpk==="function"?tmSpk(e):""}</div>`).join("")}</div>`);
  if(sig.length)secs.push(`<div class="rx-sig"><span class="rx-l"><svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>Signal so'zlar</span>${sig.map(x=>`<span class="rx-chip">${entEsc(x)}</span>`).join("")}</div>`);
  if(dq.length)secs.push(`<div class="rx-no"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3 2 20h20z"/><path d="M12 10v4M12 17h.01"/></svg><div><b>Ehtiyot bo'ling</b>${dq.map(s=>`<p>${entInl(s)}</p>`).join("")}</div></div>`);
  if(!secs.length)return "";
  return `<article class="rx-c" style="--c:${c};--d:${ci*55}ms">${title||formula?`<header class="rx-h"><h3>${entEsc(title||"Qoida")}</h3>${formula?`<div class="rx-f">${entFormula(formula)}</div>`:""}</header>`:""}${secs.join("")}</article>`;
}
function entRule(text){
  if(!text)return "";
  let tx=String(text),badge="";
  if(tx.charCodeAt(0)===0x2063){tx=tx.slice(1);const i=tx.indexOf("\n");badge=`<div class="rx-badge">${entEsc(i<0?tx:tx.slice(0,i))}<small>Lingvix · qo'shimcha</small></div>`;tx=i<0?"":tx.slice(i+1)}
  const parts=tx.split(/\n(?=• )/).map(x=>x.trim()).filter(Boolean);
  const chunks=parts.length?parts:[tx];
  return `<div class="rx">${badge}<div class="rx-g">${chunks.map((c,i)=>entBullet(c,i)).join("")}</div></div>`;
}

function enterprise(arg){
  const seg=(arg||"").split("/").filter(x=>x!=="").map(Number);
  let cur=+(sessionStorage.getItem("enBook")||1),openK=null,query="";
  if(seg[0])cur=seg[0];
  const wrap=h=>app.innerHTML=`<section class="page">${h}</section>`;
  const bad=m=>{wrap(`<h1>Enterprise Grammar</h1><div class="card"><p>${m}</p><button class="btn pri" id="rt" type="button">Qayta urinish</button></div>`);$("#rt").onclick=go};
  const err=()=>bad(location.protocol==="file:"?"Mashqlar faylini <code>file://</code> orqali ochib bo'lmaydi. Saytni brauzerda internet orqali yoki mahalliy serverda oching.":"Mashqlarni yuklab bo'lmadi. Internetni tekshirib, qayta urinib ko'ring.");
  const go=()=>{
    wrap(`<h1>Enterprise Grammar</h1><p class="lead">Mashqlar yuklanmoqda…</p>`);
    entLoad(cur).then(()=>{if(!location.hash.startsWith("#enterprise"))return;if(seg.length>=3&&ENT.d[cur].u[seg[1]]&&ENT.d[cur].u[seg[1]].ex[seg[2]])run(cur,seg[1],seg[2]);else menu()}).catch(err);
  };
  const groups=U=>{const g=[];U.ex.forEach((e,i)=>{const l=g[g.length-1];if(l&&l.t.toLowerCase()===e[0].toLowerCase())l.ix.push(i);else g.push({t:e[0],ix:[i]})});return g};
  const bestOf=(b,u,e)=>P.best[entKey(b,u,e)];
  const rowsHtml=(b,u,ix)=>{const U=ENT.d[b].u[u];return ix.map(e=>{const x=U.ex[e],bs=bestOf(b,u,e);return `<a class="tm-row" href="#enterprise/${b}/${u}/${e}"><span>${entEsc(x[0])} <small>${x[1]?x[1]+" · ":""}${x[5].length} savol</small></span><em class="${bs!=null?"has":""}">${bs!=null?bs+"%":"Boshlash"}</em></a>`}).join("")};
  const panel=(b,u,g)=>{
    const D=ENT.d[b],U=D.u[u],rs=[...new Set(g.ix.map(e=>U.ex[e][4]))].map(i=>D.R[i]).filter(Boolean);
    return `<div class="tm-pn">${rs.length?`<details class="en-rule" open><summary>Nazariya (qoida)</summary><div class="en-rt">${rs.map(r=>entRule(r)).join("")}</div></details>`:""}${entLinks(b,u,g.ix,"Metro darsi:")}<div class="tm-rows">${rowsHtml(b,u,g.ix)}</div></div>`;
  };
  const unitLine=(b,u)=>{
    const U=ENT.d[b].u[u],gs=groups(U),id=b+"|"+u,o=gs.find((g,j)=>openK===id+"|"+j);
    const done=U.ex.filter((_,e)=>bestOf(b,u,e)!=null).length;
    return `<div class="line en-line" style="--lc:${["#FF6B35","#5FD3A0","#F2B84B","#B58CFF"][(b-1)%4]}"><div class="line-h"><span class="badge">${/^\d+$/.test(U.id.slice(1))?U.id:U.id}</span><b>${entEsc(U.n.replace(/^Unit \d+ — /,"").replace(/^(Revision \d+) — .*/,"$1"))}</b><small>${done} / ${U.ex.length} mashq</small></div><div class="sts">${gs.map((g,j)=>{const bs=g.ix.map(e=>bestOf(b,u,e)).filter(x=>x!=null);return `<button class="st tm-st${o===g?" on":""}" type="button" data-k="${id}|${j}">${entEsc(g.t.length>34?g.t.slice(0,32)+"…":g.t)}<small>${g.ix.length} mashq${bs.length?" · "+Math.max(...bs)+"%":""}</small></button>`}).join("")}</div>${o?panel(b,u,o):""}</div>`;
  };
  const menu=()=>{
    const allEx=n=>ENT.d[n]?ENT.d[n].u.reduce((a,u)=>a+u.ex.length,0):"";
    const paint=()=>{
      const box=$("#enc");
      if(query.trim()){
        Promise.all([1,2,3,4].map(entLoad)).then(()=>{
          const qq=query.trim().toLowerCase(),r=[];
          for(let b=1;b<=4;b++)ENT.d[b].u.forEach((U,u)=>U.ex.forEach((x,e)=>{if((x[0]+" "+U.n).toLowerCase().includes(qq))r.push([b,u,e,x,U])}));
          if(query.trim().toLowerCase()!==qq)return;
          box.innerHTML=`<p class="qhint">${r.length} ta mashq topildi${r.length>60?" (dastlabki 60 tasi)":""}</p><div class="tm-rows">${r.slice(0,60).map(([b,u,e,x,U])=>{const bs=bestOf(b,u,e);return `<a class="tm-row" href="#enterprise/${b}/${u}/${e}"><span>${entEsc(x[0])} <small>Enterprise ${b} · ${entEsc(U.id)} · ${x[5].length} savol</small></span><em class="${bs!=null?"has":""}">${bs!=null?bs+"%":"Boshlash"}</em></a>`}).join("")}</div>`;
        }).catch(err);
        return;
      }
      box.innerHTML=ENT.d[cur].u.map((_,u)=>unitLine(cur,u)).join("");
      $$(".tm-st",box).forEach(b=>b.onclick=()=>{openK=openK===b.dataset.k?null:b.dataset.k;paint()});
    };
    const tot=[1,2,3,4].reduce((a,b)=>a+(+allEx(b)||0),0);
    wrap(`<h1>Enterprise Grammar</h1>
    <p class="lead">Enterprise 1–4 darsliklari mavzu bo'yicha: bekatni bosing, avval qisqa qoidani o'qing, so'ng mashqlarni ishlang. Har bir savolda tinglash tugmasi bor.</p>
    <p class="qhint"><b>${ENTSTAT.ex}</b> mashq · <b>${ENTSTAT.q.toLocaleString("en")}</b> savol · Ishlangan: <b>${Object.keys(P.best).filter(k=>k.startsWith("en|")).length} / ${ENTSTAT.ex}</b></p>
    <input class="tm-search" id="ens" type="search" placeholder="Mashq qidirish: passive, conditionals, phrasal verbs…" autocomplete="off" aria-label="Mashq qidirish">
    <div class="tm-tabs">${[1,2,3,4].map(b=>`<button class="card mode tm-tab${b===cur?" on":""}" type="button" data-b="${b}"><b>Enterprise ${b}</b><span>${ENT.d[b]?ENT.d[b].u.length+" bo'lim · "+allEx(b)+" mashq":["Boshlang'ich","Elementary","Pre-intermediate","Intermediate"][b-1]}</span></button>`).join("")}</div>
    <div id="enc"></div>`);
    $("#ens").value=query;$("#ens").oninput=e=>{query=e.target.value;paint()};
    $$(".tm-tab").forEach(b=>b.onclick=()=>{
      const n=+b.dataset.b;if(n===cur&&!query)return;cur=n;sessionStorage.setItem("enBook",cur);openK=null;query="";
      history.replaceState(null,"","#enterprise/"+cur);
      entLoad(cur).then(menu).catch(err);
    });
    paint();
  };
  const run=(b,u,e)=>{
    const D=ENT.d[b],U=D.u[u],ex=U.ex[e],Q=ex[5],K=ex[2];
    let i=0,sc=0;const wrong=[];
    const rule=D.R[ex[4]];
    const gl=ex[7]&&ex[7].length?`<details class="en-rule"><summary>So'zlar ro'yxati (${ex[7].length})</summary><div class="en-gl">${ex[7].map(g=>`<div class="en-g"><span>${tmSpk(g[0])}<b>${entEsc(g[0])}</b></span><span>${entEsc(g[1]||"")}</span><small>${entEsc(g[2]||"")}</small></div>`).join("")}</div></details>`:"";
    wrap(`<a class="back" href="#enterprise/${b}" id="bk">← Enterprise ${b} · ${entEsc(U.id)}</a><h1>${entEsc(ex[0])}</h1>
    ${ex[3]?`<p class="lead en-ins">${entEsc(ex[3])}</p>`:""}
    ${rule?`<details class="en-rule"><summary>Nazariya (qoida)</summary><div class="en-rt">${entRule(rule)}</div></details>`:""}${gl}
    ${entLinks(b,u,[e],"Metro darsi:")}
    ${canSpeak?`<button class="chip tm-auto" id="tma" type="button"></button>`:""}<div class="card" id="tmz"></div>`);
    $("#bk").onclick=ev=>{ev.preventDefault();history.replaceState(null,"","#enterprise/"+b);cur=b;menu()};
    const host=$("#tmz");
    const autoLbl=()=>{const x=$("#tma");if(x)x.textContent="Avto-ovoz: "+(P.tmAuto===false?"o'chiq":"yoqilgan")};
    if($("#tma")){autoLbl();$("#tma").onclick=()=>{P.tmAuto=P.tmAuto===false;save();autoLbl()}}
    host.addEventListener("click",ev=>{const x=ev.target.closest("[data-tms]");if(x){ev.stopPropagation();tmSay(x.dataset.tms)}});
    const passFor=n=>{
      if(!ex[6])return "";const p=ex[6].find(x=>x[1].includes(n));if(!p)return "";
      return `<div class="tm-pass">${tmSpk(p[0])}${entEsc(p[0]).replace(/__\((\d+)\)__/g,(m,k)=>`<span class="tm-bl${+k===n?" cur":""}">${k}</span>`)}</div>`;
    };
    const shown=q=>q[3]!==0&&q[2]===0?q[3][q[4]]:(entAlts(q[4])[0]||"");
    const fin=(ok,mine)=>{
      const q=Q[i];if(ok)sc++;else wrong.push([q,mine]);
      const full=entFull(ex,q),auto=canSpeak&&P.tmAuto!==false&&tmClean(full);
      $(".qz-fb",host).innerHTML=`<div class="fb ${ok?"ok":"bad"} anf"><b>${ok?"To'g'ri!":"Xato"}</b>${ok?"":`<span>To'g'ri javob: <code>${entEsc(shown(q))}</code></span>`}</div><div class="tm-nxr"><button class="btn pri" id="nx" type="button"${auto?" disabled":""}>${i+1<Q.length?"Keyingisi":"Natijani ko'rish"}</button>${tmSpk(full)}</div>`;
      const nb=$("#nx",host);nb.onclick=()=>{i++;show()};
      if(auto){tmSay(full);const lb=nb.textContent;nb.textContent="Eshitilmoqda…";tmWhenIdle(()=>{nb.disabled=false;nb.textContent=lb;nb.focus({preventScroll:true})},500,4000+full.length*110)}else nb.focus({preventScroll:true});
    };
    const show=()=>{
      if(i>=Q.length)return end();
      const q=Q[i],[n,stem,k,op,an]=q;
      const nb=k===1&&stem?(stem.match(/_{2,}\s*\(?\d*\)?\s*_*/g)||[]).length:1,nin0=Math.max(1,nb),al=entAlts(an),nin=nin0>1&&!al.some(x=>x.split(", ").length===nin0)?(al[0]||"").split(", ").length:nin0;
      let h=`<div class="qz"><div class="qz-top"><span>${i+1} / ${Q.length}</span><div class="bar"><i style="width:${i/Q.length*100}%"></i></div></div>${passFor(n)}`;
      h+=`<div class="tm-qr"><p class="qq">${stem?entGap(stem):`<span class="tm-no">${n}-bo'sh joy</span>`}</p>${tmSpk(entQText(ex,q))}</div>`;
      if(k===0)h+=`<div class="opts">${op.map((o,j)=>`<div class="tm-or"><button class="opt" type="button" data-j="${j}"><span class="tm-l">${String.fromCharCode(65+j)}</span>${entEsc(o)}</button>${tmSpk(o)}</div>`).join("")}</div>`;
      else if(k===3)h+=`<p class="qhint">Javobingizni yozing (ixtiyoriy), so'ng namunani ko'ring.</p><form class="inrow" id="inf"><input id="ans" autocomplete="off" spellcheck="false" aria-label="Javob"><button class="btn pri">Namunani ko'rsatish</button></form>`;
      else h+=`<p class="qhint">${nin>1?`${nin} ta bo'sh joyni tartib bilan yozing.`:"Bo'sh joyga mos so'zni yozing."}</p><form class="inrow en-in" id="inf">${Array.from({length:nin},(_,j)=>`<input class="ans" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Javob ${j+1}">`).join("")}<button class="btn pri">Tekshirish</button></form>`;
      host.innerHTML=h+`<div class="qz-fb"></div></div>`;
      if(k===0)$$(".opt",host).forEach(x=>x.onclick=()=>{
        $$(".opt",host).forEach(y=>{y.disabled=true;if(+y.dataset.j===an)y.classList.add("ok")});
        const ok=+x.dataset.j===an;if(!ok)x.classList.add("bad");fin(ok,op[+x.dataset.j]);
      });
      else if(k===3){
        const f=$("#inf"),a=$("#ans");a.focus({preventScroll:true});
        f.onsubmit=ev=>{ev.preventDefault();a.disabled=true;$("#inf button").disabled=true;
          const mine=a.value.trim(),mod=entAlts(an)[0]||"",full=mod;
          $(".qz-fb",host).innerHTML=`<div class="fb ok anf"><b>Namuna javob</b><span><code>${entEsc(mod)}</code></span></div><div class="tm-nxr"><button class="btn pri" id="sy" type="button">To'g'ri edi</button><button class="btn" id="sn" type="button">Xato edi</button>${tmSpk(full)}</div>`;
          const done=ok=>{if(ok)sc++;else wrong.push([q,mine]);i++;show()};
          $("#sy").onclick=()=>done(true);$("#sn").onclick=()=>done(false);
          if(canSpeak&&P.tmAuto!==false)tmSay(full);
        };
      }else{
        const ins=$$(".ans",host);ins[0].focus({preventScroll:true});
        $("#inf").onsubmit=ev=>{
          ev.preventDefault();const vals=ins.map(x=>x.value.trim());if(vals.some(x=>x===""))return;
          ins.forEach(x=>x.disabled=true);$("#inf button").disabled=true;
          const ok=entAlts(an).some(alt=>{
            if(nin===1)return nrm(alt)===nrm(vals[0]);
            const ps=alt.split(", ");return ps.length===nin&&ps.every((p,j)=>nrm(p)===nrm(vals[j]));
          });
          fin(ok,vals.join(", "));
        };
      }
    };
    const end=()=>{
      const p=Math.round(sc/Q.length*100),key=entKey(b,u,e),old=P.best[key];P.best[key]=Math.max(old||0,p);save();
      const nx=e+1<U.ex.length?e+1:-1;
      host.innerHTML=`<div class="res"><div class="big">${p}%</div><p>${sc} / ${Q.length} ta to'g'ri javob.${old!=null&&old>p?` Eng yaxshi natijangiz: ${old}%.`:p>(old||0)?" Yangi eng yaxshi natija!":""}</p>
      ${wrong.length?`<details class="tm-wr"><summary>Xato javoblar (${wrong.length})</summary>${wrong.map(([q,m])=>`<div class="tm-w"><p>${q[1]?entGap(q[1]):q[0]+"-bo'sh joy"}</p><span class="bad">${entEsc(m||"—")}</span> → <code>${entEsc(shown(q))}</code></div>`).join("")}</details>`:""}
      ${wrong.length?entLinks(b,u,[e],"Nazariyani takrorlash:")+(rule?`<p class="tm-th"><a href="#enterprise/${b}/${u}/${e}" id="rr">Qoidani qayta ko'rish</a></p>`:""):""}
      <div class="hero-act"><button class="btn pri" id="ag" type="button">Qayta ishlash</button>${nx>=0?`<a class="btn" href="#enterprise/${b}/${u}/${nx}">Keyingi mashq</a>`:""}<button class="btn" id="mn" type="button">Mashqlar ro'yxati</button></div></div>`;
      $("#ag").onclick=()=>run(b,u,e);$("#mn").onclick=()=>{cur=b;history.replaceState(null,"","#enterprise/"+b);menu()};
      const rr=$("#rr");if(rr)rr.onclick=ev=>{ev.preventDefault();run(b,u,e)};
    };
    show();
  };
  go();
}
