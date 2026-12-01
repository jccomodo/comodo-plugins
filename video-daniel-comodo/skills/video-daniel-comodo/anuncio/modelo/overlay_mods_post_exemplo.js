CARD_X=140;CARD_W=780;   // cartões centrados na tela (centro ≈ 530), dentro da margem direita do Reels
/* ===== EXEMPLO (post CMD153) · Reel orgânico (clone, camisa preta) · estilo B v3: cartões de vidro com ícones no CENTRO da tela =====
   Cartões x160..900 (centro ≈ 530), y980..1340; copy animada centrada (x540), base y1360. */
Object.assign(ICO,{
 chart:(c)=>`<rect x="14" y="56" width="18" height="32" rx="5" fill="${c}"/><rect x="41" y="36" width="18" height="52" rx="5" fill="${c}"/><rect x="68" y="14" width="18" height="74" rx="5" fill="${OR}"/>`,
 insta:(c)=>`<rect x="13" y="13" width="74" height="74" rx="22" fill="none" stroke="${c}" stroke-width="9"/><circle cx="50" cy="50" r="17" fill="none" stroke="${c}" stroke-width="9"/><circle cx="72" cy="28" r="6" fill="${OR}"/>`,
 mega:(c)=>`<path d="M16 38h20l38-20v64L36 62H16z" fill="${c}"/><rect x="22" y="62" width="14" height="24" rx="5" fill="${c}"/><path d="M82 40q8 10 0 20" fill="none" stroke="${OR}" stroke-width="7" stroke-linecap="round"/>`,
 doc:(c)=>`<rect x="22" y="10" width="56" height="80" rx="9" fill="${c}"/><path d="M34 34h32M34 50h32M34 66h20" stroke="${OR}" stroke-width="7" stroke-linecap="round"/>`,
 store:(c)=>`<path d="M10 42l8-26h64l8 26z" fill="${c}"/><rect x="16" y="46" width="68" height="40" rx="4" fill="${c}"/><rect x="40" y="58" width="22" height="28" fill="${OR}"/>`,
 cal:(c)=>`<rect x="14" y="20" width="72" height="66" rx="11" fill="${c}"/><rect x="14" y="20" width="72" height="22" rx="11" fill="${OR}"/><rect x="28" y="54" width="14" height="12" rx="3" fill="${OR}"/><rect x="56" y="54" width="14" height="12" rx="3" fill="${OR}"/>`,
 coinx:(c)=>`<circle cx="50" cy="50" r="42" fill="${c}"/><circle cx="50" cy="50" r="32" fill="none" stroke="${OR}" stroke-width="6"/><text x="50" y="62" text-anchor="middle" font-family="P" font-weight="900" font-size="34" fill="${OR}">R$</text><path d="M16 16L84 84M84 16L16 84" stroke="#E5322B" stroke-width="10" stroke-linecap="round"/>`,
 coin:(c)=>`<circle cx="50" cy="50" r="42" fill="${c}"/><circle cx="50" cy="50" r="32" fill="none" stroke="${OR}" stroke-width="6"/><text x="50" y="62" text-anchor="middle" font-family="P" font-weight="900" font-size="34" fill="${OR}">R$</text>`,
 heart:(c)=>`<path d="M50 88C16 62 8 44 8 30a21 21 0 0142-8 21 21 0 0142 8c0 14-8 32-42 58z" fill="${c}"/>`
});
const popK=(name,t)=>Math.max(0,g(name,t));
function popEl(el,name,t,x,y,s){const k=popK(name,t);el.setAttribute('transform',`translate(${x} ${y}) scale(${(s||1)*Math.min(k,1.1)})`);el.setAttribute('opacity',cl(k*1.7))}
function disc(s,r,fill,icon,icol,sc){const g_=SV(s,'g',{});SV(g_,'circle',{r,fill});const i=SV(g_,'g',{transform:`scale(${sc||r/62}) translate(-50 -50)`});i.innerHTML=ICO[icon](icol||WH);return g_}
const CY=980,CH=360;
function card(root,h){glass(root,{left:px(CARD_X),top:px(CY),width:px(CARD_W),height:px(h||CH)});const L=content(root,CARD_X,CY,CARD_W,h||CH);return [L,svg(L,CARD_W,h||CH)]}
function label(L,x,y,w,txt,col,size){return D(L,{left:px(x-w/2),top:px(y),width:px(w),textAlign:'center',fontSize:px(size||36),fontWeight:700,color:col||'rgba(255,255,255,.95)',letterSpacing:'.02em',whiteSpace:'nowrap'},txt)}
const KO={W:700,bot:1360,cap:200};
const num=(L,x,w,y,size,col,txt)=>D(L,{left:px(x),top:px(y),width:px(w),textAlign:'center',fontSize:px(size),fontWeight:900,color:col,lineHeight:'1',letterSpacing:'-.02em',whiteSpace:'nowrap'},txt);

/* fluxo de ícones: items = [icone, rótulo, tempo, destaque?], setas entre eles (tempos em arrows) */
function flow(id,ta,tb,items,arrows){
 mod(id,ta,tb,root=>{const [L,s]=card(root,320);const n=items.length;const W=CARD_W;
  const xs=items.map((_,i)=>n==1?W/2:(n==2?[W*.26,W*.74][i]:W*(.17+.66*i/(n-1))));
  const R=n>=3?80:96,cy=140;
  const ic=items.map(([nm,lb,t0,hot],i)=>{const d=disc(s,R,hot?OR:'rgba(255,255,255,.93)',nm,hot?WH:'#17130F',.92);P(id+'i'+i,0,[[t0,1,.42,.7]]);return [d,label(L,xs[i],cy+R+20,n>=3?250:340,lb,WH,n>=3?32:36)]});
  const ar=(arrows||[]).map((t0,i)=>{const x1=xs[i]+R+16,x2=xs[i+1]-R-16,y=cy;const a=SV(s,'path',{d:`M${x1} ${y}H${x2}M${x2-22} ${y-22}L${x2} ${y}L${x2-22} ${y+22}`,fill:'none',stroke:WH,'stroke-width':9,'stroke-linecap':'round','stroke-linejoin':'round'});P(id+'a'+i,0,[[t0,1,.4,1]]);return a});
  return t=>{ic.forEach(([d,lb],i)=>{popEl(d,id+'i'+i,t,xs[i],cy);lb.style.opacity=cl(popK(id+'i'+i,t)*1.7)});ar.forEach((a,i)=>a.setAttribute('opacity',cl(g(id+'a'+i,t))))}})}

/* 1 · "Aproximadamente 650 oportunidades de venda" */
kin('k1',[{words:[['650',1.04]],size:240,color:OR},{words:[['oportunidades',2.06],['de',3.14],['venda',3.38]],size:88,color:WH}],0.98,4.60,null,KO);

/* 1b · loja de planejados, menos de quatro meses, Instagram */
flow('f1',5.20,9.20,[['store','loja',5.28],['cal','4 meses',6.92],['insta','Instagram',8.48,true]],[6.60,8.20]);

/* 2 · "usa SÓ como portfólio": o SÓ com destaque forte */
kin('k2',[{words:[['só',12.04]],size:330,color:OR},{words:[['como',12.40],['portfólio',12.64]],size:92,color:WH}],11.80,13.60,null,KO);

/* 3 · tráfego pago -> retorno digital */
flow('f2',16.50,21.20,[['coin','tráfego pago',17.12],['chart','retorno',19.16],['insta','digital',20.08,true]],[18.80,19.80]);

/* 4 · não foi mais dinheiro, foi um novo canal */
flow('f3',21.90,26.80,[['coinx','dinheiro',22.76],['insta','novo canal',25.28,true]],[24.70]);

/* 5 · "o Social Selling" */
kin('k3',[{words:[['social',27.24]],size:100,color:WH},{words:[['selling',27.62]],size:140,color:OR}],26.98,28.40,null,KO);

/* 6 · seguidores -> pagar o boleto */
flow('f4',29.20,33.60,[['user','seguidores',29.62],['coin','pagar',32.16],['doc','o boleto',32.60,true]],[31.90,32.40]);

/* 7 · mais seguidores, impulsionamento */
flow('f5',34.30,39.80,[['users','seguidores',35.18],['mega','impulsionamento',37.98,true]],[37.60]);

/* 8 · 490 -> 1.135 seguidores */
mod('c4',44.30,49.40,root=>{const [L,s]=card(root,300);
 const a=num(L,20,260,48,126,WH,'490'),b=num(L,390,330,48,126,OR,'1.135');
 P('n4a',0,[[44.84,1,.4,.72]]);P('n4b',0,[[46.46,1,.4,.72]]);P('ar4',0,[[45.80,1,.4,1]]);
 const ar=SV(s,'path',{d:'M285 112H375M353 88L377 112L353 136',fill:'none',stroke:WH,'stroke-width':9,'stroke-linecap':'round','stroke-linejoin':'round'});
 const lb=label(L,370,210,740,'seguidores',WH,46);P('l4',0,[[47.84,1,.4,.72]]);
 return t=>{const k1=popK('n4a',t);a.style.opacity=cl(k1*1.7);a.style.transform=`scale(${lerp(.8,1,Math.min(k1,1.05))})`;ar.setAttribute('opacity',cl(g('ar4',t)));
  const k2=popK('n4b',t);b.style.opacity=cl(k2*1.7);b.style.transform=`scale(${lerp(.8,1,Math.min(k2,1.05))})`;lb.style.opacity=cl(popK('l4',t)*1.7)}});

/* 9 · marca mais forte */
flow('f6',49.70,52.60,[['star','marca',50.34],['chart','mais forte',51.04,true]],[50.90]);

/* 10 · não vieram só números */
kin('kj',[{words:[['não',53.28],['vieram',53.44],['só',53.80]],size:84,color:WH},{words:[['números',54.00]],size:150,color:OR}],53.22,55.10,null,KO);

/* 11 · 645 pessoas */
mod('c5',56.90,62.30,root=>{const [L,s]=card(root,320);
 const u=disc(s,70,'rgba(255,255,255,.93)','user','#17130F',.95);P('u5',0,[[57.0,1,.42,.7]]);
 const n=num(L,230,440,34,160,OR,'645');P('n5',0,[[57.26,1,.4,.72]]);
 const lb=D(L,{left:'230px',top:'206px',width:'500px',fontSize:'42px',fontWeight:700,color:WH,whiteSpace:'nowrap'},'pessoas que seguiram');P('l5',0,[[58.38,1,.4,.72]]);
 return t=>{popEl(u,'u5',t,130,130);const k=popK('n5',t);n.style.opacity=cl(k*1.7);n.style.transform=`scale(${lerp(.8,1,Math.min(k,1.05))})`;const kl=popK('l5',t);lb.style.opacity=cl(kl*1.8);lb.style.transform=`translateX(${(1-Math.min(kl,1))*26}px)`}});

/* 12 · a mensagem no direct */
mod('c6',62.40,74.30,root=>{const [L,s]=card(root);
 const pill=D(L,{left:'36px',top:'24px',width:'300px',height:'56px',lineHeight:'56px',borderRadius:'28px',background:OR,color:WH,textAlign:'center',fontSize:'32px',fontWeight:700},'5 min depois');P('p6',0,[[62.54,1,.38,.7]]);
 const pill2=D(L,{left:'356px',top:'24px',width:'220px',height:'56px',lineHeight:'56px',borderRadius:'28px',background:'rgba(255,255,255,.92)',color:'#17130F',textAlign:'center',fontSize:'32px',fontWeight:700},'no direct');P('p6b',0,[[65.95,1,.38,.7]]);
 const bub=SV(s,'path',{d:'M76 100H664A36 36 0 0 1 700 136V286A36 36 0 0 1 664 322H104L56 352L66 322H76A36 36 0 0 1 40 286V136A36 36 0 0 1 76 100Z',fill:'rgba(255,255,255,.96)'});P('b6',0,[[66.70,1,.4,.8]]);
 const rows=[['Boas-vindas por seguir',66.94],['Um pouco sobre a marca',68.92],['Um bônus para quem chegou',71.04]].map(([tx,t0],i)=>{const y=156+i*60;
  const d=disc(s,21,OR,'check',WH,.33);P('r6'+i,0,[[t0,1,.42,.7]]);
  const e=D(L,{left:'96px',top:px(y-22),width:'600px',fontSize:'35px',fontWeight:700,color:'#17130F',lineHeight:'44px',whiteSpace:'nowrap'},tx);return [d,e,y]});
 return t=>{const kp=popK('p6',t);pill.style.opacity=cl(kp*1.7);pill.style.transform=`scale(${Math.min(kp,1.08)})`;const kq=popK('p6b',t);pill2.style.opacity=cl(kq*1.7);pill2.style.transform=`scale(${Math.min(kq,1.08)})`;bub.setAttribute('opacity',cl(g('b6',t)*1.8));
  rows.forEach(([d,e,y],i)=>{const k=popK('r6'+i,t);popEl(d,'r6'+i,t,68,y);e.style.opacity=cl(k*1.8);e.style.transform=`translateX(${(1-Math.min(k,1))*26}px)`})}});

/* 13 · "Social Selling" de novo */
kin('k7',[{words:[['social',74.84]],size:100,color:WH},{words:[['selling',75.22]],size:140,color:OR}],74.56,76.20,null,KO);

/* 14 · seguidor -> confiança -> oportunidade de venda */
flow('f7',80.60,85.70,[['user','seguidor',80.68],['heart','confiança',81.50],['coin','oportunidade',83.78,true]],[81.20,83.40]);

/* 15 · Comenta SOCIAL */
mod('c8',86.30,89.55,root=>{const [L,s]=card(root);
 const pill=D(L,{left:'40px',top:'44px',width:'270px',height:'60px',lineHeight:'60px',borderRadius:'30px',background:'rgba(255,255,255,.92)',color:'#17130F',textAlign:'center',fontSize:'38px',fontWeight:700},'comenta');P('pc',0,[[86.52,1,.38,.7]]);
 SV(s,'rect',{x:40,y:130,width:660,height:190,rx:48,fill:'rgba(255,255,255,.94)'});
 const vt=D(L,{left:'40px',top:'168px',width:'660px',textAlign:'center',fontSize:'112px',fontWeight:900,color:OR,lineHeight:'1',letterSpacing:'-.02em'},'SOCIAL');P('vt',0,[[86.80,1,.46,.72]]);
 return t=>{const k=popK('pc',t);pill.style.opacity=cl(k*1.7);pill.style.transform=`scale(${Math.min(k,1.08)})`;const kv=popK('vt',t);vt.style.opacity=cl(kv*1.8);vt.style.transform=`scale(${lerp(.82,1,Math.min(kv,1.06))})`}});
