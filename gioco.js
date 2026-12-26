{
const $=i=>document.getElementById(i),store={get(k,d){try{return JSON.parse(localStorage.getItem('fragolina3d-'+k))??d}catch{return d}},set(k,v){try{localStorage.setItem('fragolina3d-'+k,JSON.stringify(v))}catch{}}};
// ---- dieci mondi, tre livelli ciascuno
// side: decorazioni ai lati; ob: ostacoli; wide: ostacolo su tutta la strada; ball: palla che rotola dietro Sara nelle discese
const WD=[
 {n:'Il giardino',top:'#3fb2ec',hor:'#cdf1f5',gr:'#58b04c',pa:'#f0cf94',pd:'#d9ae6c',hill:'#7cc97a',side:['albero','cespuglio','girasole','albero'],fence:1,ob:['grata','vaso','sasso'],wide:'grata',ball:'fragola',sun:.95,amb:.72,
  l:[['La grata','Sara esce a giocare in giardino. Attenta alla grata: ci si incastra il piedino! Le scarpette rosse sono il suo scudo.'],['Il sentiero dei girasoli','Il sentiero gira a destra e a sinistra tra i girasoli. Segui le curve!'],['La fragola gigante','Una fragola gigante rotola giù dalla collina. Corri verso di noi, Sara!']]},
 {n:'Il bosco',top:'#f08c4a',hor:'#ffe6b0',gr:'#a59a3e',pa:'#b98a5a',pd:'#96683d',hill:'#d9923f',side:['autunno1','funghi','autunno2','cespuglio','autunno1'],ob:['sasso','tronco','funghi'],wide:'tronco',ball:'zucca',sun:.95,amb:.72,warm:1,
  l:[['Il fagiolo rosso','Nel bosco crescono i fagioli rossi. Se Sara ne mangia uno diventa monella: spacca tutto, ma perde un cuoricino!'],['I coniglietti','I coniglietti aspettano un abbraccio. Ma se Sara è monella, si spaventano.'],['La zucca che rotola','Dalla collina scende una zucca enorme. Giù per la discesa!']]},
 {n:'La neve',top:'#16245a',hor:'#7f8fd0',gr:'#e6efff',pa:'#b9c8ea',pd:'#98aad6',hill:'#aebfe8',side:['pino','lampione','pino','pino'],ob:['pacco','neve','pacco'],wide:'pacco',ball:'pallaneve',sun:.62,amb:.68,night:1,fall:'#ffffff',
  l:[['I pacchi di Natale','Quanti pacchi sulla strada! Sara li salta per arrivare alla festa.'],['I pupazzi di neve','I pupazzi di neve si sono messi in mezzo. Giraci intorno!'],['La palla di neve','Una palla di neve rotola sempre più grande. Scendi veloce!']]},
 {n:'La spiaggia',top:'#22a5e6',hor:'#d5f6fa',gr:'#dcb871',pa:'#f0d6a0',pd:'#d2ad6c',hill:'#4cc3d9',side:['palma','ombrellone','palma','pallone'],ob:['castello','granchio','pallone'],wide:'granchio',ball:'pallone',sun:1,amb:.7,
  l:[['I castelli di sabbia','Al mare ci sono tanti castelli di sabbia. Non calpestarli!'],['Il granchietto','Il granchietto Pizzico cammina di lato. Attenta ai piedini!'],['Il pallone gigante','Il vento spinge un pallone gigante giù dalla duna!']]},
 {n:'La fattoria',top:'#57b6ea',hor:'#fdf3cf',gr:'#7fae42',pa:'#cf9f60',pd:'#b98646',hill:'#c9b84c',side:['mucca','albero','covone','girasole'],fence:1,ob:['covone','zucca','vaso'],wide:'covone',ball:'covone',sun:1,amb:.7,
  l:[['Buongiorno mucche','Le mucche guardano Sara che corre. Muuu!'],['Il campo di zucche','Le zucche sono mature e sono dappertutto. Salta!'],['La balla di fieno','Una balla di fieno è scappata dal fienile. Corri, Sara!']]},
 {n:'I dolci',top:'#ff9fcb',hor:'#fff0e0',gr:'#f7aace',pa:'#f3d6b0',pd:'#dfae82',hill:'#ff9cc6',side:['leccalecca','bastoncino','cupcake','leccalecca2'],ob:['cupcake','ciambella','caramella'],wide:'caramella',ball:'ciambella',sun:.85,amb:.78,
  l:[['La strada di zucchero','In questo paese tutto è dolce. Ma i dolci si guardano, non si calpestano!'],['Le caramelle','Le caramelle viola sbarrano la strada. Uno, due, salta!'],['La ciambella gigante','Una ciambella gigante rotola giù per la collina di panna!']]},
 {n:'I ciliegi',top:'#8fb8ff',hor:'#ffe3ef',gr:'#8fcf7a',pa:'#d9c0a8',pd:'#b99a80',hill:'#f6b3cf',side:['ciliegio1','lampione','ciliegio2','cespuglio'],ob:['vaso','tronco','sasso'],wide:'tronco',ball:'pallone',sun:.92,amb:.75,fall:'#ffb3d1',
  l:[['I petali rosa','I ciliegi sono in fiore e i petali volano ovunque.'],['Il ponte dei fiori','La strada gira e rigira tra i fiori. Tieniti pronta!'],['La discesa in fiore','Giù per la collina rosa, con il pallone che ci insegue!']]},
 {n:'Il deserto',top:'#f2954f',hor:'#ffe7bd',gr:'#e0a35a',pa:'#f6cf93',pd:'#d3a05c',hill:'#c9713f',side:['cactus','palma','sassone','cactus'],ob:['cactus','sasso','vaso'],wide:'sasso',ball:'sassone',sun:1,amb:.68,warm:1,
  l:[['I cactus','I cactus pungono! Sara ci passa accanto pianino pianino... ma di corsa.'],['Il miraggio','Fa caldo e la strada balla davanti agli occhi. Segui le curve!'],['Il sassone','Un sasso rotondo ha deciso di fare una passeggiata. Corri!']]},
 {n:'La notte magica',top:'#1d1147',hor:'#7a4fb0',gr:'#3d3a7c',pa:'#8a78c8',pd:'#6a58a8',hill:'#4a3a8c',side:['pinoviola','cristallo','fungomagico','cristallo'],ob:['cristallo','fungomagico','stella'],wide:'cristallo',ball:'luna',sun:.7,amb:.85,night:1,fall:'#fff2a8',
  l:[['I cristalli','Di notte i cristalli brillano. Che meraviglia!'],['I funghi blu','I funghi magici si accendono quando passa Sara.'],['La luna che rotola','La luna è scesa a giocare e rotola dietro di noi!']]},
 {n:'L’arcobaleno',top:'#5aa9ff',hor:'#fff3fa',gr:'#cfdcfa',pa:'#f9b9d6',pd:'#ee93bd',hill:'#cfe0ff',side:['nuvola','arcobalenino','nuvola','stella'],ob:['nuvola','stella','nuvola'],wide:'nuvola',ball:'stellona',sun:.8,amb:.8,arch:1,fall:'#ffe27a',
  l:[['Sopra le nuvole','Sara è arrivata fin sopra le nuvole. Non guardare giù!'],['Le stelline','Le stelline fanno il girotondo sulla strada.'],['La grande festa','Ultima discesa! Tutti gli amici aspettano Fragolina per la grande festa.']]}];
// chiave: nome con articolo, verso
const ANI={coniglio:['il coniglio',''],gatto:['il gatto','miao'],maialino:['il maialino','oink oink'],cinghiale:['il cinghiale',''],gallina:['la gallina','coccodè'],cane:['il cane','bau bau'],volpe:['la volpe',''],pecora:['la pecora','bee'],cavallo:['il cavallo','iii-iiih'],papera:['la papera','qua qua'],riccio:['il riccio',''],orso:['l’orso',''],leone:['il leone','roaar'],tartaruga:['la tartaruga',''],pinguino:['il pinguino',''],scoiattolo:['lo scoiattolo',''],gufo:['il gufo','uh uuh'],mucca:['la mucca','muuu'],rana:['la rana','cra cra'],elefante:['l’elefante','']},AK=Object.keys(ANI);
const WA=[['coniglio','gatto','riccio'],['volpe','cinghiale','gufo'],['pinguino','orso','coniglio'],['tartaruga','papera','cane'],['maialino','gallina','mucca'],['scoiattolo','maialino','gatto'],['pecora','cavallo','papera'],['leone','elefante','tartaruga'],['gufo','riccio','volpe'],['rana','cane','cavallo']];
const cap=t=>t[0].toUpperCase()+t.slice(1),alt=(k,h)=>{const g=GEO[k];g.boundingBox||g.computeBoundingBox();const b=g.boundingBox;return h/Math.max(b.max.y,(b.max.x-b.min.x)*.92)};
let amici=store.get('amici',[]);if(!Array.isArray(amici))amici=[];const incontra=k=>{if(!amici.includes(k)){amici.push(k);store.set('amici',amici);return true}};
const NL=30,WI=l=>Math.floor(l/3),KI=l=>l%3,LVN=l=>WD[WI(l)].l[KI(l)];
const SKN=[['fragolina','Fragolina',0],['ape','Apina',1],['mirtillo','Mirtilla',2],['coccinella','Coccinella',4],['anguria','Anguria',6],['natale','Babbo Natale',8],['gattina','Gattina',11],['pirata','Pirata',14],['unicorno','Unicorno',17],['super','Super Sara',20],['astronauta','Astronauta',24],['regina','Regina arcobaleno',30]];
const LW=1.55,HT={grata:.22,sasso:.6,vaso:.95,tronco:.75,pacco:.95,neve:1.3,funghi:.8,castello:1,granchio:.6,pallone:.85,covone:.85,zucca:.8,cupcake:.95,ciambella:1,caramella:.75,cactus:1.3,cristallo:1.2,fungomagico:.8,stella:.95,nuvola:.75};
let diff=store.get('diff',0),mute=store.get('mute',false),stars=store.get('stelle',null),skin=store.get('vestito','fragolina'),st='home',L=0,G=null,T=0;
if(!Array.isArray(stars)){stars=Array(NL).fill(0);const o=store.get('open',1);for(let i=0;i<(o-1)*3&&i<6;i++)stars[i]=1}
const done_=()=>stars.filter(x=>x).length,open=l=>l===0||stars[l-1]>0||stars[l]>0,has=k=>done_()>=SKN.find(s=>s[0]===k)[2];if(!SKN.some(s=>s[0]===skin)||!has(skin))skin='fragolina';
// ---- tre dimensioni
let R;try{R=new THREE.WebGLRenderer({canvas:$('c'),antialias:true,powerPreference:'high-performance'})}catch{$('how').textContent='Questo dispositivo non riesce a mostrare il gioco in 3D. Prova con un altro telefono o computer.'}
R.outputEncoding=THREE.sRGBEncoding;R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;
const sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(50,1,.1,150),col=h=>new THREE.Color(h).convertSRGBToLinear(),V3=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z);
function bent(m){m.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nmvPosition.y-=mvPosition.z*mvPosition.z*.0019;gl_Position=projectionMatrix*mvPosition;')};return m}
const MV=bent(new THREE.MeshStandardMaterial({vertexColors:true,roughness:.5,metalness:0})),GEO={};
{const s=atob(MODELS.b),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const b=u.buffer;MODELS.b='';
 for(const[k,[nv,ni,mx,p,n,c,x,pal]]of Object.entries(MODELS.i)){const q=new Int16Array(b,p,nv*3),f=new Float32Array(nv*3),C=new Uint8Array(b,c,nv),cc=new Uint16Array(nv*3),pl=pal.match(/.{6}/g).map(h=>col('#'+h));for(let i=0;i<f.length;i++)f[i]=q[i]/32767*mx;for(let i=0;i<nv;i++){const a=pl[C[i]];cc[i*3]=a.r*65535;cc[i*3+1]=a.g*65535;cc[i*3+2]=a.b*65535}
  const g=GEO[k]=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(f,3));g.setAttribute('normal',new THREE.BufferAttribute(new Int8Array(b,n,nv*3),3,true));g.setAttribute('color',new THREE.BufferAttribute(cc,3,true));g.setIndex(new THREE.BufferAttribute(new Uint16Array(b,x,ni),1))}}
// varianti di colore degli stessi modelli
function tint(k,from,c,test){const g=GEO[k]=GEO[from].clone(),a=g.attributes.color,q=col(c);for(let i=0;i<a.count;i++)if(test(a.getX(i),a.getY(i),a.getZ(i)))a.setXYZ(i,q.r*65535,q.g*65535,q.b*65535)}
const green=(r,g,b)=>g>r*1.4;for(const[k,f,c]of[['autunno1','albero','#e88a2c'],['autunno2','albero','#d9542b'],['ciliegio1','albero','#ffb3d1'],['ciliegio2','albero','#ff8fbb'],['pinoviola','pino','#6a4fc0']])tint(k,f,c,green);
tint('fungomagico','funghi','#4ad0f0',(r,g,b)=>r>g*2);tint('leccalecca2','leccalecca','#5fc4d8',(r,g,b)=>r>g*2);
const hemi=new THREE.HemisphereLight(0xffffff,0x88aa66,.8),sun=new THREE.DirectionalLight(0xfff0d8,1.2);sun.castShadow=true;sun.shadow.mapSize.set(1024,1024);Object.assign(sun.shadow.camera,{left:-9,right:9,top:11,bottom:-11,near:1,far:44});sun.shadow.bias=-.002;sun.shadow.normalBias=.03;sc.add(hemi,sun,sun.target);
const mesh=(k,sh)=>{const m=new THREE.Mesh(GEO[k],MV);m.frustumCulled=false;m.castShadow=!!sh;return m},hash=n=>{const v=Math.sin(n*127.1+3.3)*43758.5453;return v-Math.floor(v)};
// ---- la strada: una curva vera, campionata ogni mezzo metro. d = distanza percorsa, lat = spostamento a destra
const ST=.5,D0=-30;let RX=[],RZ=[],RH=[],HF={s:0,a:0,w:20};
const smooth=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x)};
function road(len,curve,hf,seed){HF=hf;RX=[];RZ=[];RH=[];let x=0,z=0;const n=Math.ceil((len+110-D0)/ST);let keys=[[0,0]],d=16,i=0;
 while(d<len-26){i++;const s=(i+seed)%2?1:-1;let h=s*curve*(.55+.45*hash(i+seed*7));if(hash(i*3+seed)<.18)h*=.2;const run=22+hash(i+seed*13)*16;keys.push([d+run*.55,h]);d+=run*.55;keys.push([d+run*.45,h]);d+=run*.45}
 keys.push([len-6,0],[len+200,0]);
 const hd=q=>{for(let k=1;k<keys.length;k++)if(q<=keys[k][0]){const a=keys[k-1],b=keys[k];return a[1]+(b[1]-a[1])*smooth(a[0],b[0],q)}return 0};
 // si parte dietro lo zero, cosi la strada esiste anche alle spalle di Sara
 z=-D0;for(let k=0;k<n;k++){const q=D0+k*ST,h=q<0?0:hd(q);RX.push(x);RZ.push(z);RH.push(h);x+=Math.sin(h)*ST;z-=Math.cos(h)*ST}}
const H=z=>{const p=-z;if(p<=0)return 0;const f=smooth(0,25,p);return -HF.s*Math.max(0,p-8)*f+HF.a*Math.sin(p/HF.w)*f};
const A={};function at(d,lat=0,o=A){const k=Math.max(0,Math.min(RX.length-1.001,(d-D0)/ST)),i=Math.floor(k),f=k-i,h=RH[i]+(RH[i+1]-RH[i])*f;o.x=RX[i]+(RX[i+1]-RX[i])*f+Math.cos(h)*lat;o.z=RZ[i]+(RZ[i+1]-RZ[i])*f+Math.sin(h)*lat;o.h=h;o.y=H(o.z);return o}
const gM=bent(new THREE.MeshLambertMaterial()),pM=bent(new THREE.MeshLambertMaterial({polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}));
const GN=76,GS=2.5,gG=new THREE.PlaneGeometry(GN*GS,GN*GS,38,GN);gG.rotateX(-Math.PI/2);const ground=new THREE.Mesh(gG,gM);ground.frustumCulled=false;ground.receiveShadow=true;sc.add(ground);let gz=null;
function groundTo(x,z){const X=Math.round(x/5)*5,Z=Math.round(z/GS)*GS,k=X+','+Z;if(gz===k)return;gz=k;ground.position.set(X,0,Z);const p=gG.attributes.position,c=39;for(let r=0;r<=GN;r++){const y0=H(Z+(r-GN/2)*GS)-.05;for(let i=0;i<c;i++)p.setY(r*c+i,y0)}p.needsUpdate=true;gG.computeVertexNormals()}
const path=new THREE.Mesh(new THREE.BufferGeometry(),pM);path.frustumCulled=false;path.receiveShadow=true;sc.add(path);
function pathMesh(len){const w=LW*1.5+.5,p=[],u=[],ix=[],n=Math.floor(len+70-D0),c=5;for(let i=0;i<=n;i++){for(let j=0;j<c;j++){const a=at(D0+i,(j/(c-1)*2-1)*w);p.push(a.x,a.y+.02,a.z);u.push(j/(c-1),i/10)}if(i<n)for(let j=0;j<c-1;j++){const a=i*c+j;ix.push(a,a+1,a+c,a+1,a+c+1,a+c)}}
 path.geometry.dispose();const g=path.geometry=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(p,3));g.setAttribute('uv',new THREE.Float32BufferAttribute(u,2));g.setIndex(ix);g.computeVertexNormals()}
function ptex(l){const c=document.createElement('canvas');c.width=256;c.height=512;const g=c.getContext('2d');g.fillStyle=l.pa;g.fillRect(0,0,256,512);g.fillStyle=l.pd;for(let i=0;i<34;i++){g.globalAlpha=.35+.4*hash(i+4);g.beginPath();g.ellipse(14+hash(i)*228,12+hash(i+50)*488,4+hash(i+9)*9,3+hash(i+19)*6,0,0,7);g.fill()}g.globalAlpha=.55;for(const x of[0,250])g.fillRect(x,0,6,512);g.globalAlpha=.22;for(const x of[88,168])for(let y=0;y<512;y+=64)g.fillRect(x-3,y,6,30);const t=new THREE.CanvasTexture(c);t.wrapT=THREE.RepeatWrapping;t.encoding=THREE.sRGBEncoding;t.anisotropy=8;return t}
const O=new THREE.Object3D(),FN=40,fence=new THREE.InstancedMesh(GEO.steccato,MV,FN*2);fence.frustumCulled=false;sc.add(fence);let fk=null;
function fenceTo(d,front){const b=Math.floor(d/2)-(front?FN-9:5);if(fk===b)return;fk=b;O.scale.setScalar(1);for(let i=0;i<FN*2;i++){const a=at((b+(i>>1))*2,(i%2?1:-1)*(LW*1.5+.95));O.position.set(a.x,a.y-.05,a.z);O.rotation.set(0,Math.PI/2-a.h,0);O.updateMatrix();fence.setMatrixAt(i,O.matrix)}fence.instanceMatrix.needsUpdate=true}
const far=new THREE.Group();sc.add(far);const hM=new THREE.MeshLambertMaterial({fog:false}),cM=new THREE.MeshLambertMaterial({color:0xffffff,emissive:0x8899aa,fog:false}),sp=new THREE.SphereGeometry(1,20,12);
for(let i=0;i<30;i++){const a=i/30*Math.PI*2,m=new THREE.Mesh(sp,hM),r=92+hash(i)*10;m.position.set(Math.sin(a)*r,-17,-Math.cos(a)*r);m.scale.set(16,13+hash(i+2)*10,16);far.add(m)}
const clouds=new THREE.Group();far.add(clouds);for(let i=0;i<14;i++){const a=i/14*Math.PI*2+hash(i)*.3,y=20+hash(i+5)*16;for(const[q,b,r]of[[-.036,0,2.4],[0,1,3.2],[.037,0,2.5]]){const m=new THREE.Mesh(sp,cM);m.position.set(Math.sin(a+q)*88,y+b,-Math.cos(a+q)*88);m.scale.set(r*1.1,r*.8,r*1.1);clouds.add(m)}}
const orb=new THREE.Mesh(sp,new THREE.MeshBasicMaterial({fog:false}));orb.position.set(30,36,-100);far.add(orb);
// neve e petali
const SN=240,sg=new THREE.BufferGeometry(),sa=new Float32Array(SN*3).map((_,i)=>hash(i));sg.setAttribute('position',new THREE.BufferAttribute(new Float32Array(SN*3),3));const snow=new THREE.Points(sg,new THREE.PointsMaterial({size:.14}));snow.frustumCulled=false;sc.add(snow);
const PN=90,pg=new THREE.InstancedMesh(new THREE.SphereGeometry(.09,8,6),new THREE.MeshLambertMaterial(),PN),PA=[];pg.frustumCulled=false;sc.add(pg);for(let i=0;i<PN;i++){PA.push({l:0,p:V3(),v:V3()});pg.setColorAt(i,new THREE.Color(1,1,1))}let pi=0;
function burst(d,lat,y,cs,n=10,up=5){const a=at(d,lat,{}),v=G?G.v*.5:0;for(let i=0;i<n;i++){const q=PA[pi];q.l=.9;q.p.set(a.x,a.y+y,a.z);q.v.set((Math.random()-.5)*6+Math.sin(a.h)*v,Math.random()*up+1,(Math.random()-.5)*6-Math.cos(a.h)*v);pg.setColorAt(pi,col(cs[i%cs.length]));pi=(pi+1)%PN}pg.instanceColor.needsUpdate=true}
function parts(dt){O.rotation.set(0,0,0);for(let i=0;i<PN;i++){const q=PA[i];if(q.l>0){q.l-=dt;q.v.y-=11*dt;q.p.addScaledVector(q.v,dt)}O.position.copy(q.p);O.scale.setScalar(Math.max(0,Math.min(1,q.l*2.5)));O.updateMatrix();pg.setMatrixAt(i,O.matrix)}pg.instanceMatrix.needsUpdate=true}
// ---- Sara e i suoi vestiti
const S={r:new THREE.Group(),m:{}};{const grp=(x,y,p)=>{const g=new THREE.Group();g.position.set(x,y,0);g.rotation.order='YZX';p.add(g);return g};
 S.corpo=grp(0,.5,S.r);S.testa=grp(0,.55,S.corpo);S.aS=grp(-.19,.47,S.corpo);S.aD=grp(.19,.47,S.corpo);S.gS=grp(-.15,.48,S.r);S.gD=grp(.15,.48,S.r);for(const p of['corpo','testa','aS','aD','gS','gD']){S.m[p]=mesh('fragolina_'+(p==='testa'?'cap':p),1);S[p].add(S.m[p])}S.m.cap=mesh('fragolina_cap',1);S.testa.add(S.m.cap);sc.add(S.r)}
// il maialino di Sara: le corre accanto, salta con lei, si spaventa se fa i capricci
const PG={r:new THREE.Group(),x:-1,s:-1,l:.9,y:0,v:0,t:0};{const b=PG.b=new THREE.Group();b.add(mesh('masc_corpo',1));PG.f=[-1,1].map(s=>{const m=mesh('masc_piede',1);m.position.set(s*.17,.07,.22);b.add(m);return m});PG.r.add(b);PG.r.scale.setScalar(.66);sc.add(PG.r)}
function pig(dt,home,x,d,yaw){const p=PG,por=cam.aspect<1,A3={},mon=!home&&G.mode==='monella',wait=!home&&(G.end||G.sch?.s==='wait'),joy=home||G.end||G.sch?.s==='joy'||G.sch?.dn;
 if(home){const wr=st==='skins';p.x=wr?x-1.35:por?-1.35:-.25;p.l=wr?0:-.55}
 else{if(G.x>.7)p.s=-1;else if(G.x<-.7)p.s=1;const tx=G.end?1.45:G.x+p.s*(mon?1.15:1.02),tl=G.end?-.35:mon?1.45:G.sch?.35:.75;p.x+=(tx-p.x)*Math.min(1,dt*5);p.l+=(tl-p.l)*Math.min(1,dt*3)}
 const q=d-p.l,run=!home&&!wait&&st==='play';p.t+=dt*(run?15:6);
 if(p.y<=0){if(joy)p.v=2.9;else if(!home&&(G.y>.5&&G.vy>0||G.I.some(o=>o.ob&&!o.d&&o.z-q>0&&o.z-q<G.v*.24&&Math.abs(o.x-p.x)<.95)))p.v=6.6}
 p.v-=(joy?15:21)*dt;p.y=Math.max(0,p.y+p.v*dt);if(p.y===0)p.v=Math.max(0,p.v);
 at(q,p.x,A3);const s=Math.sin(p.t);p.r.position.set(A3.x,A3.y+p.y+(run&&!p.y?.05*Math.abs(Math.cos(p.t)):0),A3.z);p.r.rotation.y=(home?.1:yaw)-A3.h;p.b.rotation.set(run?.16:0,0,mon?.1*Math.sin(T*42):.09*s);
 p.f.forEach((f,i)=>{const k=run&&!p.y?(i?1:-1)*s:0;f.position.z=.22*(run?.35:1)+k*.2;f.position.y=.07+Math.max(0,k)*.09});p.r.visible=home?st!=='card'||!G:true}
const gl=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),q=g.createRadialGradient(32,32,2,32,32,32);q.addColorStop(0,'#fff');q.addColorStop(1,'#fff0');g.fillStyle=q;g.fillRect(0,0,64,64);return new THREE.CanvasTexture(c)})();
const aura=new THREE.Sprite(new THREE.SpriteMaterial({map:gl,color:0xffb3dd,transparent:true,opacity:.75,depthWrite:false}));aura.scale.set(4.6,4.6,1);sc.add(aura);
const ring=new THREE.Mesh(new THREE.TorusGeometry(.62,.045,8,40),bent(new THREE.MeshBasicMaterial({color:0xffc52e})));ring.rotation.x=Math.PI/2;sc.add(ring);
const ball=mesh('fragola',1),BG=new THREE.Group();BG.add(ball);BG.rotation.order='YXZ';sc.add(BG);BG.visible=false;
let form='';const FACE={normale:0,buona:1,monella:2,ops:3,felice:4};
function dress(f,sk=skin){const key=f+sk;if(form===key)return;form=key;const sp=f==='buona'||f==='monella',b=sp?f:sk;S.m.testa.geometry=GEO[f+'_testa'];for(const p of['corpo','aS','aD','gS','gD'])S.m[p].geometry=GEO[b+'_'+p];S.m.cap.visible=!sp;if(!sp)S.m.cap.geometry=GEO[sk+'_cap'];$('face').style.backgroundPosition=FACE[f]*25+'% 0'}
function pose(k,t,f){const s=Math.sin(t),D=Math.PI/180,q=(o,x,y=0)=>o.rotation.set(x*D,0,-y*D);
 if(k==='run'){const m=f==='monella'?1.15:1;q(S.corpo,-9*m);q(S.testa,5,4*s);q(S.aS,-55*s*m,18);q(S.aD,55*s*m,-18);q(S.gS,55*s*m);q(S.gD,-55*s*m);return .09*Math.abs(Math.cos(t))}
 if(k==='jump'){q(S.corpo,-6);q(S.testa,-6);q(S.aS,20,98);q(S.aD,-20,-98);q(S.gS,-45);q(S.gD,38);return 0}
 if(k==='ops'){q(S.corpo,14);q(S.testa,10);q(S.aS,-30,75);q(S.aD,-30,-75);q(S.gS,-35);q(S.gD,-15);return 0}
 if(k==='idle'){q(S.corpo,0);q(S.testa,-10,4*s);q(S.aS,0,20);q(S.aD,0,-20);q(S.gS,0);q(S.gD,0);return .03*Math.abs(s)}
 q(S.corpo,0);q(S.testa,0,5*s);q(S.aS,0,100);q(S.aD,0,-(106+14*s));q(S.gS,0);q(S.gD,0);return .16*Math.abs(Math.sin(t*.5))}
// ---- mondo
const wg=new THREE.Group();sc.add(wg);let W=[];
const BIG=/albero|autunno|ciliegio|pino|palma/;
function addW(k,lat,d,s=1,ry=0,y=0,sh){const m=mesh(k,sh),a=at(d,lat);m.position.set(a.x,a.y+y,a.z);m.scale.setScalar(s);m.rotation.y=ry-a.h;wg.add(m);const o={m,z:d,gy:a.y,h:a.h,ry};W.push(o);return o}
function glow(o,y,s,c){const h=new THREE.Sprite(new THREE.SpriteMaterial({map:gl,color:c,transparent:true,opacity:.55,depthWrite:false}));h.scale.set(s,s,1);h.position.y=y;o.m.add(h)}
function theme(l){const c=document.createElement('canvas');c.width=4;c.height=256;const g=c.getContext('2d'),q=g.createLinearGradient(0,0,0,256);q.addColorStop(0,l.top);q.addColorStop(.62,l.hor);q.addColorStop(1,l.hor);g.fillStyle=q;g.fillRect(0,0,4,256);sc.background?.dispose?.();sc.background=new THREE.CanvasTexture(c);sc.background.encoding=THREE.sRGBEncoding;
 sc.fog=new THREE.Fog(col(l.hor),30,66);gM.color.copy(col(l.gr));pM.map?.dispose();pM.map=ptex(l);pM.needsUpdate=true;hM.color.copy(col(l.hill));hemi.intensity=l.amb;hemi.color.copy(col(l.night?'#c4ccff':'#ffffff'));hemi.groundColor.copy(col(l.gr));sun.intensity=l.sun;sun.color.copy(col(l.night?'#cdd8ff':l.warm?'#ffd9a0':'#fff2dc'));fence.visible=!!l.fence;snow.visible=!!l.fall;if(l.fall)snow.material.color.copy(col(l.fall));clouds.visible=!l.night;orb.material.color.copy(col(l.night?'#fff6d0':'#fff3b0'));orb.scale.setScalar(l.night?4.5:6.5)}
function clear(){wg.clear();W=[];gz=fk=null}
// una decorazione si mette solo se nessun tratto di strada le passa vicino (nelle curve strette)
function free(d,lat,r){const a=at(d,lat,{});for(let q=d-34;q<d+34;q+=1.5){const b=at(q);if((a.x-b.x)**2+(a.z-b.z)**2<r*r)return false}return true}
function scenery(w,len){clear();const l=w;let i=0;for(let d=-26;d<len+58;d+=2.7)for(const s of[-1,1]){i++;let k=l.side[i%l.side.length],sc_=1;if(k==='arcobalenino'){k='arcobaleno';sc_=.36}const big=BIG.test(k)||sc_<1;const lat=s*(k==='lampione'?3.5:big?5.6+hash(i)*3.4:4.1+hash(i)*.8);
  if(d>len+3&&Math.abs(lat)<7&&d<len+16)continue;if(!free(d,lat,Math.abs(lat)-.7<3.3?3.3:big?4.2:3.5))continue;
  const o=addW(k,lat,d+(k==='lampione'?0:hash(i+7)),sc_<1?sc_:big?.95+hash(i+3)*.45:.85+hash(i+3)*.3,(hash(i+11)-.5)*(big&&sc_===1?3:.8)-(big?0:s*.4));if(l.night&&(k==='lampione'||k==='cristallo'))glow(o,k==='lampione'?2.5:.8,2.6,k==='lampione'?0xffd070:0x9fc8ff);
  if(big&&hash(i+31)>.35){const L2=s*(10.5+hash(i+5)*5),kk=l.side.find(x=>BIG.test(x));if(kk&&free(d+1.4,L2,5.5))addW(kk,L2,d+1.4,1.2+hash(i)*.4,hash(i)*6)}}
 if(l.arch)for(let d=38;d<len-10;d+=58)addW('arcobaleno',0,d,1);
 addW('casa',0,len+10,1.55);const am=WA[WD.indexOf(w)];[-3.3,-2,2,3.3].forEach((x,i)=>{const k=i===3?'coniglio':am[i];const o=addW(k,x,len+(i%3?3.4:4.3),alt(k,1.45),0,0,1);o.hop=1})}
// ---- suono
let ac,mg,nt=0,ni=0;const f=n=>440*2**((n-69)/12);
function tone(n,t,d,v,ty='triangle'){if(!ac||mute)return;const o=ac.createOscillator(),a=ac.createGain();o.type=ty;o.frequency.setValueAtTime(f(n),t);a.gain.setValueAtTime(v,t);a.gain.exponentialRampToValueAtTime(.001,t+d);o.connect(a).connect(mg);o.start(t);o.stop(t+d)}
function fx(...n){if(ac)n.forEach((m,i)=>tone(m,ac.currentTime+i*.07,.18,.16))}
function wake(){if(!ac)try{ac=new(window.AudioContext||webkitAudioContext)();mg=ac.createGain();mg.gain.value=.55;mg.connect(ac.destination)}catch{}ac?.resume?.()}
const ME=[[72,0,76,79,0,76,74,0,71,0,74,79,0,74,72,0,69,0,72,76,0,72,74,0,67,69,71,74,0,71,72,0],[69,72,76,0,74,72,71,0,67,71,74,0,72,71,69,0,65,69,72,0,71,69,67,0,64,67,71,0,69,0,69,0],[79,0,79,76,0,72,74,0,76,0,74,72,0,67,69,0,72,0,72,74,0,76,77,0,76,74,72,71,0,67,72,0],[72,74,76,0,79,0,76,0,77,76,74,0,71,0,67,0,69,71,72,0,76,0,72,0,74,72,71,67,72,0,0,0]],BA=[[48,55,43,50,45,52,43,48],[45,52,43,50,41,48,40,45],[48,52,48,43,45,41,43,48],[48,52,50,43,45,48,43,48]],KEY=[0,0,0,2,-3,4,2,-2,-5,5];
function music(){if(!ac||mute||G.sch)return;const w=WI(L),m0=w%4,mon=G.mode==='monella',d=mon?.15:KI(L)===2?.165:.19;if(nt<ac.currentTime)nt=ac.currentTime+.05;while(nt<ac.currentTime+.2){const i=ni%32,m=ME[m0][i];if(m)tone(m+KEY[w]-(mon?12:0),nt,.2,.07,mon?'square':'triangle');if(i%4===0)tone(BA[m0][i>>2]+KEY[w],nt,.32,.13,'sine');nt+=d;ni++}}
// voce registrata (voce.js); le frasi rifatte su questo dispositivo in voce.html hanno la precedenza. Il resto lo legge il telefono
const VO={};let vq=null;for(const k in window.VOCE||{})VO[k]=window.VOCE[k];
try{const q=indexedDB.open('fragolina-voce',1);q.onupgradeneeded=()=>q.result.createObjectStore('clip');q.onsuccess=()=>{const c=q.result.transaction('clip').objectStore('clip').openCursor();c.onsuccess=()=>{const k=c.result;if(k){VO[k.key]=k.value;k.continue()}}}}catch{}
async function clip(k){let v=VO[k];if(v instanceof AudioBuffer)return v;if(typeof v==='string'){const s=atob(v),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);v=u.buffer}else v=v.slice(0);return VO[k]=await ac.decodeAudioData(v)}
// ids: registrazioni da dire in fila; poi: testo letto dal telefono alla fine
function say(t,ids,poi){hush();if(ac&&ids&&ids.length&&ids.every(i=>VO[i])){const me=vq={s:null};(async()=>{for(const i of ids){const b=await clip(i);if(vq!==me)return;await new Promise(ok=>{const s=me.s=ac.createBufferSource();s.buffer=b;s.connect(ac.destination);s.onended=ok;s.start()});if(vq!==me)return}vq=null;if(poi)say(poi)})().catch(()=>{if(vq===me){vq=null;say(t)}});return}try{const y=speechSynthesis;y.cancel();const u=new SpeechSynthesisUtterance(t),v=y.getVoices().find(v=>v.lang.startsWith('it'));u.lang='it-IT';if(v)u.voice=v;u.rate=.92;y.speak(u)}catch{}}
function hush(){if(vq){const s=vq.s;vq=null;try{s?.stop()}catch{}}try{speechSynthesis.cancel()}catch{}}
// ---- livello. k=0 dietro Sara, k=1 a meta strada la telecamera le gira davanti (dal quarto mondo), k=2 discesa verso di noi
function build(l){const w=WI(l),k=KI(l),D=WD[w],t=l/(NL-1),v=[6.4+1.7*t,8.8+3*t,12.6+3.4*t,16.6+4.4*t][diff],ff=[.86,.86,.74,.66][diff],gap=diff>1?Math.max(12.5,v*(diff===2?1.02:.9)):diff?12.5-.6*t:12.2,len=Math.round(v*(k===2?ff:1)*(diff?54:44+4*t)),I=[],h=i=>hash(i+l*71+diff*13),put=(k,ln,z,y=0,o={})=>I.push({k,x:ln*LW,l:ln,z,y,...o}),
 ob=(ln,z,i)=>put(D.ob[i%3],ln,z,0,{ob:1}),row=(ln,z,n=4)=>{for(let i=0;i<n;i++)put('fragola',ln,z+i*1.5,.45)},wide=z=>{for(const a of[-1,0,1])put(D.wide,a,z,0,{ob:1,w:1});for(let i=-1;i<2;i++)put('fragola',Math.floor(h(z)*3)-1,z+i*1.5,1.95-Math.abs(i)*.25)};
 // tratti con la telecamera davanti; prima e dopo il giro resta un pezzo di strada libero
 const F=k===2?[[-99,len]]:k===1&&w>=3?[[Math.round(len*.36),Math.round(len*.7)]]:[],quiet=z=>F.some(([a,b])=>Math.abs(z-a)<9||(b<len&&z>b-9&&z<b+14));
 const WAk=WA[w],bean=l===0?[]:diff?[5,13,21,29]:l%2?[6,16]:[7],shoe=[3,15,25],bun=[8,18,27];let z=22,n=0,a=0,ac_=k;
 while(z<len-14){if(quiet(z)){z+=2;continue}n++;let q=Math.floor(h(n)*3)-1;if(q===a&&n%3===0)q=q===1?-1:q+1;
  if(bean.includes(n)){put('fagiolo',q,z,.35);z+=gap*.7;for(let i=0;i<4&&z<len-12;i++){ob(Math.floor(h(n+i*5)*3)-1,z,i);if(diff)ob(Math.floor(h(n+i*5+1)*3)-1,z+.1,i+1);z+=gap*(diff?.62:.75)}for(let i=0;i<3;i++)put('fragola',0,z+i*1.6,.45);z+=gap}
  else if(shoe.includes(n)){put('scarpetta',q,z,.5);row(q,z+2,2);z+=gap}
  else if(bun.includes(n)){put(WAk[ac_++%3],q,z,0,{an:1});row(q,z-5,3);z+=gap}
  else if(n%4===0||(n%5===0&&(!diff||t>.4))){wide(z);z+=gap*1.05}
  else{const b=q===0?(h(n+9)>.5?1:-1):0;ob(a,z,n);if((diff||h(n+40)<.25+.5*t)&&b!==a)ob(b===q?-q||1:b,z,n+1);const fr=[-1,0,1].filter(x=>!I.some(o=>o.ob&&Math.abs(o.z-z)<.5&&o.l===x)),c=fr[Math.floor(h(n+20)*fr.length)];row(c,z-2.2);a=c;z+=gap}}
 // le lettere della parola del livello, in corsie senza ostacoli
 const wd=WORD[l],ls=[...wd],sp=(len-46)/ls.length;ls.forEach((c,i)=>{let z=30+sp*(i+.5),b=null;for(let j=0;j<24&&!b;j++){const zz=z+(j%2?1:-1)*j*.8,free=[-1,0,1].filter(x=>!I.some(o=>Math.abs(o.z-zz)<(o.ob?3.2:1.3)&&(o.l===x||o.w)));if(free.length)b=[free[Math.floor(h(i+90)*free.length)],zz]}if(b)put('lettera',b[0],b[1],.55,{c,i})});
 return{I:I.filter(o=>o.z<len-3),len,v,F,ff,wd,got:0}}
const SZ={grata:.8,fragola:.62,coniglio:.8,scarpetta:.95,fagiolo:.95,cactus:.8,cristallo:.85,nuvola:.95,stella:.95,granchio:.9,ciambella:.95};
const WORD='FIORE PRATO MELA FUNGO BOSCO ZUCCA PACCO NEVE FESTA MARE SOLE PALLA MUCCA UOVA FIENO DOLCE TORTA PANNA ROSA VERDE FIORI SASSO PALMA CALDO LUNA NOTTE STELLA NUVOLA CIELO AMICI'.split(' ');
const isF=d=>G.F.some(([a,b])=>d>=a&&d<b);
function start(l){L=l;hush();const w=WI(l),k=KI(l),b=build(l);road(b.len,[.45,.95,.6][k]*(w===0&&k===0?.6:1)+Math.min(.25,w*.03),k===2?{s:.15,a:.5,w:9}:{s:0,a:[.5,1.1][k]+w*.05,w:15},l+1);
 G={...b,x:0,ln:0,d:0,y:0,vy:0,j:0,hp:3,m:0,mode:'normale',mt:0,cure:0,inv:0,ops:0,shoe:0,pts:0,end:0,lost:0,bk:0,ph:0,pop:0,colpi:0,rotti:0,paura:0,fag:0,ang:k===2?Math.PI:0};theme(WD[w]);pathMesh(G.len);scenery(WD[w],G.len);
 for(const o of G.I){if(o.k==='lettera'){const m=balloon(o.c,BC[o.i%3]),a=at(o.z,o.x);m.position.set(a.x,a.y+1.15,a.z);m.scale.set(1.3,1.3,1);m.material.fog=true;wg.add(m);o.m=m;o.gy=a.y;W.push({m,z:o.z,gy:a.y,h:a.h,ry:0,it:o});continue}const c=addW(o.k,o.x,o.z,o.k==='tronco'?(o.w?1.05:.95):(o.an?alt(o.k,1.45):SZ[o.k]||.85),o.ob&&k===2?Math.PI:0,o.y,1);o.m=c.m;o.gy=c.gy;o.s0=c.m.scale.y;c.it=o;if(o.ob&&WD[w].night&&o.k==='cristallo')glow(c,.7,1.8,0x9fc8ff)}
 BG.visible=k===2;if(k===2){const q=WD[w].ball;ball.geometry=GEO[q==='stellona'?'stella':q];ball.scale.setScalar(3.1);ball.position.set(0,-1.55,0)}
 show();st='play';clearSG();$('ask').classList.remove('on');$('hud').classList.remove('sc');$('hud').classList.add('on');$('way').style.display='block';camS=0;hud();word();pop('Via, Pongo!');if(diff<2)say('Via, Pongo!',['pongo-via'])}
let mt=0;function pop(t){const m=$('msg');m.textContent=t;m.style.opacity=1;clearTimeout(mt);mt=setTimeout(()=>m.style.opacity=0,1500)}
const HS='<svg viewBox="0 0 32 30"><path d="M16 27C6 19 2 14 2 9a7 7 0 0 1 14-2 7 7 0 0 1 14 2c0 5-4 10-14 18z"/></svg>';$('hp').innerHTML=HS.repeat(3);
function word(){$('wd').innerHTML=G&&G.wd?[...G.wd].map((c,i)=>`<b class="${G.got>>i&1?'s':''}">${c}</b>`).join(''):''}
function hud(){[...$('hp').children].forEach((e,i)=>e.classList.toggle('no',i>=G.hp));$('pts').textContent=G.pts}
function heal(){if(G.hp<3){G.hp++;return true}}
function jump(){if(st!=='play'||G.end)return;if(G.sch){laneSchool(0);return}if(G.j<2){G.vy=G.j?7.6:8.7;G.j++;G.bk=0;fx(...(G.j>1?[79,84]:[72,79]))}else G.bk=.15}
// destra e sinistra sono sempre quelle dello schermo, anche quando Sara corre verso di noi
function side(s){if(st!=='play'||G.end)return;if(G.sch){laneSchool(s);return}if(Math.cos(G.ang)<0)s=-s;const n=Math.max(-1,Math.min(1,G.ln+s));if(n!==G.ln){G.ln=n;fx(76)}}
function mode(m){G.mode=m;G.pop=.35}
function upd(dt){if(G.sch)return updS(dt);const v=G.end?0:G.v*(G.mode==='monella'?1.18:1)*mix(1,G.ff,(1-Math.cos(G.ang))/2);G.d+=v*dt;G.x+=(G.ln*LW-G.x)*Math.min(1,dt*11);G.ph+=v*dt*1.75;
 const wa=!G.end&&isF(G.d+4)?Math.PI:0;G.ang+=Math.sign(wa-G.ang)*Math.min(Math.abs(wa-G.ang),dt*2.3);
 G.vy-=(G.mode==='buona'&&G.vy<0?12:22)*dt;G.y+=G.vy*dt;if(G.y<=0){G.y=0;G.vy=0;G.j=0;if(G.bk>0)jump()}G.bk-=dt;G.inv-=dt;G.ops-=dt;G.pop-=dt;
 if(G.mode!=='normale'&&(G.mt-=dt)<=0){if(G.mode==='monella')pop('Sara si è calmata');mode('normale');G.inv=Math.max(G.inv,1)}
 for(const o of G.I){if(o.fly){o.fly+=dt;o.m.position.addScaledVector(o.fv,dt);o.fv.y-=14*dt;o.m.rotation.x-=8*dt;o.m.rotation.z+=6*dt;if(o.fly>1.4){o.fly=0;o.m.visible=false}}
  if(o.d)continue;const dz=o.z-G.d;if(dz<-3||dz>14)continue;const dx=o.x-G.x;
  if(o.ob){if(!o.f&&Math.abs(dz)<.55&&Math.abs(dx)<.85&&G.y<HT[o.k]){
    if(G.mode==='monella'){o.d=1;o.fly=.01;const a=at(o.z,0,{}),s=(dx||Math.random()-.5)*4+(o.x<0?-3:3);o.fv=V3(Math.cos(a.h)*s+Math.sin(a.h)*9,7,Math.sin(a.h)*s-Math.cos(a.h)*9);burst(o.z,o.x,.6,['#c98f56','#ffffff','#d2683c'],14);fx(40,36);G.rotti++;G.pts=Math.max(0,G.pts-2);hud()}
    else if(G.mode==='buona'||G.inv>0)o.f=1;
    else{o.f=1;if(G.shoe){G.shoe=0;pop('Salvata dalle scarpette!');fx(76,72);G.inv=1.2}else{G.hp--;G.colpi++;G.ops=.6;G.inv=1.7;fx(55,50);pop(o.k==='grata'?'Ahi, il piedino!':o.k==='cactus'?'Ahi, punge!':'Ops!');hud();if(G.hp<=0)return over()}}}}
  else{if(G.mode==='buona'&&o.k==='fragola'&&dz<6){const k=Math.min(1,dt*8);o.x-=dx*k;o.y+=(G.y+.8-o.y)*k;const a=at(o.z,o.x);o.m.position.x=a.x;o.m.position.z=a.z}
   if(Math.abs(dz)<.75&&Math.abs(o.x-G.x)<.85&&(o.an||o.y>G.y-.6&&o.y<G.y+(G.mode==='buona'?2.4:1.35))){
    if(o.an){if(o.f)continue;o.f=1;const nm=ANI[o.k][0];if(G.mode==='monella'){G.paura++;pop(cap(nm)+' ha paura!')}else{o.hug=1;fx(72,76,79,84);const h=heal(),nw=incontra(o.k);pop(cap(nm)+(h?': +1 cuoricino!':nw?', nuovo amico!':'!'));say(cap(nm)+'!',['a-'+o.k]);G.pts+=5;burst(o.z,o.x,1.6,['#ff4f7b','#ffb3d1'],12);hud()}continue}
    o.d=1;o.m.visible=false;const Y=o.y+.4;
    if(o.k==='lettera'){G.got|=1<<o.i;word();fx(76,81,84);burst(o.z,o.x,1.2,['#ffd34d','#ffffff'],10);if(G.got===(1<<G.wd.length)-1){G.pts+=10;pop(G.wd+'!');say(G.wd.toLowerCase());fx(72,76,79,84,88)}else if(diff<2)say(NOME[o.c],['s-'+o.c]);hud();continue}
    if(o.k==='fragola'){G.pts++;fx(84,88);burst(o.z,o.x,Y,['#ff5a6e'],4,3);if(G.mode==='monella'){if(++G.cure>=3){mode('normale');G.inv=1.2;pop(G.lost&&heal()?'Ha chiesto scusa: cuoricino ripreso!':'Ha chiesto scusa!');fx(72,76,79)}}else if(G.mode==='normale'&&++G.m>=(diff?22:16)){G.m=0;mode('buona');G.mt=8;heal();pop('Super Fragolina!');if(diff<2)say('Super Fragolina!',['brava3']);fx(72,76,79,84,88);burst(G.d+1,G.x,1,['#ff8fc0','#ffd34d','#ffffff'],24,7)}}
    if(o.k==='scarpetta'){G.shoe=1;pop('Scarpette: scudo pronto!');fx(67,72,76)}
    if(o.k==='fagiolo'){mode('monella');G.fag++;G.mt=7.5;G.cure=0;G.lost=0;if(G.hp>1){G.hp--;G.lost=1}pop('Capricci! Prendi 3 fragole');if(diff<2)say('Pongo ha paura! Prendi tre fragole.',['pongo-paura'],'Prendi tre fragole!');fx(52,51,48);burst(o.z,o.x,Y,['#8f1d2c','#6d1526'],16)}hud()}}}
 if(!G.end&&G.d>=G.len){G.end=.01;G.mode='normale';G.shoe=0;G.y=0;G.ln=0;fx(72,76,79,84,79,84)}
 if(G.end){G.end+=dt;if(Math.random()<dt*14)burst(G.d+1,(Math.random()-.5)*5,4.5,['#ff3355','#ffd34d','#38b3a4','#ff8fc0','#ffffff'],3,2);if(G.end>3.4)done()}}
// ---- immagine
let camS=0,ch=0;const cp=V3(),ct=V3(),tt=V3(),sA={},A2={};
function size(){const w=innerWidth,h=innerHeight;R.setPixelRatio(Math.min(devicePixelRatio||1,qual));R.setSize(w,h,false);cam.aspect=w/h;cam.fov=w<h?62:48;cam.updateProjectionMatrix()}
let qual=1.75;addEventListener('resize',size);
const mix=(a,b,k)=>a+(b-a)*k;
function frame(dt){const home=!G,d=home?0:G.d,por=cam.aspect<1;let y=0,yaw=Math.PI,x=0;
 if(home){dress('felice',look||skin);y=pose('wave',T*6);const wr=st==='skins';yaw=por||wr?0:.12;if(wr)yaw+=Math.sin(T*.9)*1.1+(T-lookT<1.2?Math.PI*2*(T-lookT)/1.2:0);x=por?0:wr?1.6:1.1}
 else{x=G.x;const m=G.end?'felice':G.ops>0?'ops':G.mode;dress(G.sch&&(G.sch.s==='joy'||G.sch.dn)?'felice':m);y=G.end||G.sch?.s==='wait'?pose(G.end?'wave':'idle',T*(G.end?6:3)):G.ops>0?pose('ops',0):G.y>.02?pose('jump',0):pose('run',G.ph,m);y+=G.y;yaw=G.end?Math.PI*Math.max(0,1-G.end*2.2):Math.PI+(G.x-G.ln*(G.sch?SL:LW))*.35}
 at(d,x,sA);const X=sA.x,Y=sA.y,Z=sA.z;S.r.position.set(X,Y+y,Z);S.r.rotation.y=yaw-sA.h;S.r.scale.setScalar(!home&&G.pop>0?1+.3*Math.sin(G.pop/.35*Math.PI):1);S.r.visible=home||!(G.inv>0&&G.ops<=0&&Math.floor(T*14)%2);
 pig(dt,home,x,d,yaw);aura.visible=!home&&G.mode==='buona';aura.position.set(X,Y+y+1.1,Z);ring.visible=!home&&!!G.shoe;ring.position.set(X,Y+y+.5+.25*Math.sin(T*4),Z);
 const fr=!home&&!G.end&&G.ang>1.2;
 for(const o of W){const z=o.z-d;o.m.visible=(fr?z>-58&&z<18:z>-9&&z<66)&&!(o.it&&(o.it.d&&!o.it.fly||G.end&&!o.it.fly));if(!o.m.visible)continue;if(o.hop)o.m.position.y=o.gy+.4*Math.abs(Math.sin(T*5+o.ry+z));
  if(o.it){const i=o.it;if(i.k==='fragola'||i.k==='fagiolo'||i.k==='scarpetta'){o.m.rotation.y=T*2.4+i.z;o.m.position.y=o.gy+i.y+.08*Math.sin(T*4+i.z)}if(i.an){o.m.position.y=o.gy+(i.hug?.7:.12)*Math.abs(Math.sin(T*(i.hug?9:4)));o.m.scale.y=i.s0*(G.mode==='monella'&&!i.hug?.6:1);if(G.ang>1.6)o.m.rotation.y=-o.h}
   if(i.ob&&!i.fly&&/granchio|stella/.test(i.k))o.m.rotation.z=.16*Math.sin(T*7+i.z)}}
 if(BG.visible){const bd=home?0:Math.max(-24,d-(G.end?6+G.end*9:7.2)),a=at(bd,Math.sin(d*.09)*.9,A2);BG.position.set(a.x,a.y+1.55+.12*Math.abs(Math.sin(d*.8)),a.z);BG.rotation.y=-a.h;BG.rotation.x=/covone|ciambella|stella/.test(WD[WI(L)].ball)&&WD[WI(L)].ball!=='covone'?0:-d/1.55;BG.rotation.z=/ciambella|stellona/.test(WD[WI(L)].ball)?-d/1.55:0;if(G?.end>1.5)BG.visible=false}
 groundTo(X,Z);if(fence.visible)fenceTo(d,fr);
 ch=camS?ch+(sA.h-ch)*Math.min(1,dt*3.2):sA.h;const c=at(d,0,A2);
 if(home){const wr=st==='skins';cp.set(por?0:wr?1.6:-.6,por?(wr?1.9:2.3):1.75,por?(wr?6.4:8.7):wr?5:5.6);ct.set(por?0:wr?1.6:-.6,por?(wr?.55:3.95):wr?1.0:1.35,0)}
 else{const e=G.end?1:0,k=(1-Math.cos(G.ang))/2,s=Math.sin(ch),co=Math.cos(ch),lx=G.x*.55,an=G.ang; // k: 0 dietro, 1 davanti
  const r=e?(por?6.8:5.6):G.sch?(por?7.6:6.2):mix(por?6.6:5.9,(por?13:11.2)+Math.max(0,G.v-9)*.62,k),h=e?1.9:G.sch?(por?3.7:3.3):mix(por?4.5:3.75,(por?6.6:5.1)+Math.max(0,G.v-9)*.24,k),bk=-Math.cos(an)*r,sd=Math.sin(an)*r*.9;
  const px=c.x+co*lx,pz=c.z+s*lx;cp.set(px+s*bk+co*sd,0,pz-co*bk+s*sd);cp.y=Math.max(Y+h-(k>.5&&!e?HF.s*r*.45:0),H(cp.z)+1.6);
  const ah=e?1:mix(5,por?2.6:2.2,k);ct.set(px+s*ah*.98,e?Y+1.5:0,pz-co*ah*.98);if(!e)ct.y=mix(Y,H(ct.z),k)+(G.sch?2.15:mix(1.05,.6,k))}
 if(!camS){cam.position.copy(cp);tt.copy(ct);camS=1}else if(home){const k=Math.min(1,dt*5);cam.position.lerp(cp,k);tt.lerp(ct,k)}
 else if(G.end){const k=Math.min(1,dt*3);cam.position.lerp(cp,k);tt.lerp(ct,k)}
 else{const k=Math.min(1,dt*9);cam.position.x=cp.x;cam.position.z=cp.z;cam.position.y+=(cp.y-cam.position.y)*k;tt.x=ct.x;tt.z=ct.z;tt.y+=(ct.y-tt.y)*k}
 cam.lookAt(tt);if(!home&&!G.end)cam.rotateZ((sA.h-ch)*.16*Math.cos(G.ang));
 far.position.set(cam.position.x,Y*.98-(HF.s?3:0),cam.position.z);clouds.rotation.y=T*.004;
 if(snow.visible){const a=sg.attributes.position,q=(v,c,w)=>c+((v-c)%w+w*1.5)%w-w/2;for(let i=0;i<SN;i++)a.setXYZ(i,q(sa[i*3]*30+Math.sin(T+i)*.5,X,30),Y-3+(((sa[i*3+1]*14-T*(1+sa[i*3])*1.1)%14)+14)%14,q(sa[i*3+2]*36,Z+(fr?2:-6),36));a.needsUpdate=true}
 sun.position.set(X-5,Y+13,Z+6);sun.target.position.set(X,Y,Z-(fr?-1:3)*co_(sA.h));parts(dt);
 if(!home&&st==='play'&&!G.sch){const mon=G.mode==='monella',b=$('bar').firstChild;b.style.width=100*(mon?G.cure/3:G.mode==='buona'?G.mt/8:G.m/(diff?22:16))+'%';b.style.background=mon?'#c23c56':G.mode==='buona'?'#ff8fc0':'#ff3355';$('way').firstChild.style.width=Math.min(100,100*d/G.len)+'%'}
 R.render(sc,cam)}
const co_=Math.cos;
// ---- simboli: ogni pulsante ha un disegno, per chi non legge ancora
const IK='scuola livelli vestiti animali valori v0 v1 v2 v3 matita m0 m1 m2 m3 m4 m5 m6 m7 m8 m9 fragola zucca ape gallina gatto torta mascotte'.split(' ').concat(SKN.map(x=>'s_'+x[0]));
const PX={play:'<path d="M8 4.500v15a1.500 1.500 0 0 0 2.300 1.300l11-7.500a1.500 1.500 0 0 0 0-2.600l-11-7.500A1.500 1.500 0 0 0 8 4.500z" transform="translate(-2)"/>',rifai:'<path d="M12 5a7 7 0 1 0 7 7" fill="none" stroke="currentColor" stroke-width="3.500" stroke-linecap="round"/><path d="M11 .8v8.400L17.500 5z"/>',avanti:'<path d="M3 12h15M12 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',indietro:'<path d="M21 12H6M12 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>',casa:'<path d="M12 2.500 1.500 12H5v8a1.500 1.500 0 0 0 1.500 1.500H10v-6h4v6h3.500A1.500 1.500 0 0 0 19 20v-8h3.500z"/>',voce:'<path d="M2.500 9v6H7l6 5V4L7 9z"/><path d="M16 8.500a5 5 0 0 1 0 7M18.800 5.500a9 9 0 0 1 0 13" fill="none" stroke="currentColor" stroke-width="2.600" stroke-linecap="round"/>',muto:'<path d="M2.500 9v6H7l6 5V4L7 9z"/><path d="m16.500 9 5.500 6m0-6-5.500 6" fill="none" stroke="currentColor" stroke-width="2.800" stroke-linecap="round"/>',pausa:'<rect x="4.500" y="3.500" width="5.500" height="17" rx="2"/><rect x="14" y="3.500" width="5.500" height="17" rx="2"/>',ok:'<path d="m4 13 5.500 5.500L20.500 6" fill="none" stroke="currentColor" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/>',chiuso:'<rect x="4" y="10" width="16" height="12" rx="3"/><path d="M7.500 10V7a4.500 4.500 0 0 1 9 0v3" fill="none" stroke="currentColor" stroke-width="3"/>'};
const ic=k=>PX[k]?`<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">${PX[k]}</svg>`:(i=>`<s class="im" style="background-position:${i%10*100/9}% ${Math.floor(i/10)*100/3}%"></s>`)(IK.indexOf(k));
const TX={'Corri!':'play',Continua:'play',Ascolta:'voce',Livelli:'livelli',Riprova:'rifai',Ricomincia:'rifai',Ancora:'rifai',Menu:'casa',Avanti:'avanti',Scuola:'scuola',Provalo:'vestiti'};
const lab=(b,k,t)=>{b.innerHTML=ic(k)+'<span></span>';b.lastChild.textContent=t};
for(const[i,k]of Object.entries({gs:'scuola',gl:'livelli',gv:'vestiti',ga:'animali',gf:'valori',df0:'v0',df1:'v1',df2:'v2',df3:'v3',vo:'ok',va:'voce',ba:'indietro',bs:'indietro',bb:'indietro',bl:'indietro',bv:'indietro',lp:'indietro',lr:'rifai',ln:'avanti',wl:'matita',wn:'matita',rp:'voce',pau:'pausa'}))lab($(i),k,$(i).textContent);
// ---- schermate
let perfetti=store.get('perfetti',[]);if(!Array.isArray(perfetti))perfetti=[];let look=null,lookT=-9;const DN=['Facile','Normale','Difficile','Molto difficile'];let tops=store.get('velocita',Array(NL).fill(0));if(!Array.isArray(tops))tops=Array(NL).fill(0);
function show(id){for(const i of['home','card','livelli','vestiti','scuola','lavagna','valori','album'])$(i).classList.toggle('on',i===id)}
function card(t,p,bs,n=0){$('ct').textContent=t;$('cp').textContent=p;$('cs').innerHTML=n?[1,2,3].map(i=>`<svg viewBox="0 0 40 38" class="${i<=n?'':'no'}"><path d="M20 2l5.300 11 12 1.600-8.800 8.300 2.200 12L20 29l-10.700 5.900 2.200-12L2.700 14.600l12-1.600z"/></svg>`).join(''):'';$('cb').replaceChildren(...bs.map(([n,fn,c])=>{const b=document.createElement('button');lab(b,TX[n]||'ok',n);if(c)b.className='b';b.onclick=fn;return b}));show('card');$('cb').firstChild.focus({preventScroll:true})}
const listen=t=>window.speechSynthesis?[['Ascolta',()=>say(t),1]]:[],off=()=>{$('hud').classList.remove('on');$('ask').classList.remove('on');$('way').style.display='none'};
function intro(l){if(l>0&&!store.get('valori',0)){valori(()=>intro(l));return}wake();off();st='card';const[n,t]=LVN(l);card(`${l+1}. ${n}`,t,[['Corri!',()=>start(l)],...listen(t),['Livelli',levels,1]]);if(!mute)say(`${n}. ${t}`)}
function home(){hush();clearSG();const re=!!G||!W.length;st='home';G=null;look=null;BG.visible=false;off();menu();show('home');if(re)stage()}
function stage(){road(60,0,{s:0,a:0,w:20},1);theme(WD[0]);pathMesh(60);clear();let i=0;for(let z=4;z<46;z+=2.8)for(const s of[-1,1]){i++;addW(['albero','girasole','albero','cespuglio'][i%4],s*(i%2?5.2+hash(i)*3:4.4+hash(i)),z,1+hash(i)*.3)}
 addW('casa',cam.aspect<1?0:3.4,8.5,1.35,cam.aspect<1?0:-.25);for(const x of cam.aspect<1?[1.45]:[2.6]){const o=addW('coniglio',x,.7,.75,0,0,1);o.hop=1}camS=0}
const VT='Fragola o fagiolo? Con le fragole Sara resta buona: aiuta, abbraccia gli animali e diventa Super Fragolina. Con il fagiolo rosso fa i capricci: è forte, ma rompe tutto, spaventa Pongo e gli altri animali e perde un cuoricino. Tutti possono sbagliare! Con tre fragole Sara chiede scusa, e il cuoricino torna.';
let vb=null;function valori(back){wake();off();if(!back&&(G||!W.length))home();st='home';vb=back||home;show('valori');if(!mute)say(VT)}
$('vo').onclick=()=>{store.set('valori',1);hush();vb()};$('va').onclick=()=>say(VT);$('gf').onclick=()=>valori();
function album(){hush();if(G||!W.length)home();st='home';$('an').textContent=`${amici.length} amici su ${AK.length}`;$('ag').innerHTML=`<button id="a-pongo" aria-label="Pongo, il maialino di Sara">${ic('mascotte')}<span>Pongo</span></button>`+AK.map((k,i)=>`<button id="a-${k}" class="${amici.includes(k)?'':'no'}" aria-label="${amici.includes(k)?ANI[k][0]:'Animale da scoprire'}"><i style="background-position:${i%10*100/9}% ${i>9?100:0}%"></i><span>${amici.includes(k)?cap(k):'?'}</span></button>`).join('');$('a-pongo').onclick=()=>{wake();fx(76,84,88);say('Pongo! È il maialino di Sara.',['pongo'],'È il maialino di Sara!')};for(const k of AK)$('a-'+k).onclick=()=>{wake();if(amici.includes(k)){const[n,v]=ANI[k];fx(76,84);say(cap(n)+(v?` fa ${v}!`:'!'),['a-'+k],v&&`fa ${v}!`)}else say('Questo amico è ancora da trovare!')};show('album')}
$('ga').onclick=album;$('ba').onclick=home;
function levels(){hush();if(G||!W.length)home();st='home';$('lg').innerHTML=WD.map((w,i)=>`<section style="background:${w.gr};--p:${w.pa}"><h3>${ic('m'+i)}${w.n}</h3><div>${[0,1,2].map(k=>{const l=i*3+k,o=open(l);return`<button id="l${l}" ${o?'':'disabled'} aria-label="Livello ${l+1}, ${w.l[k][0]}${o?`, ${stars[l]} stelle`:', chiuso'}"><b>${l+1}</b><span>${[1,2,3].map(s=>`<i class="${s<=stars[l]?'s':''}"></i>`).join('')}</span>${perfetti[l]?'<small>Perfetto</small>':''}${tops[l]>1?`<small>${DN[tops[l]]}</small>`:''}</button>`}).join('')}</div></section>`).join('');for(let l=0;l<NL;l++)$('l'+l).onclick=()=>intro(l);show('livelli');const n=next();$('l'+n).scrollIntoView({block:'center'})}
const next=()=>{const i=stars.findIndex(x=>!x);return i<0?NL-1:i};
function wardrobe(){hush();if(G||!W.length)home();st='skins';look=skin;const n=done_();$('sg').innerHTML=SKN.map(([k,t,r])=>`<button id="s-${k}" class="b" ${has(k)?'':'data-no="1"'} aria-pressed="${k===skin}">${ic('s_'+k)}${has(k)?'':ic('chiuso')}<span>${t}</span>${has(k)?'':`<small>${r===30?'Finisci tutti i livelli':`Finisci ${r} ${r===1?'livello':'livelli'}`}</small>`}</button>`).join('');
 for(const[k,t]of SKN)$('s-'+k).onclick=()=>{look=k;lookT=T;if(has(k)){skin=k;store.set('vestito',k);wake();fx(76,79,84);for(const[q]of SKN)$('s-'+q).setAttribute('aria-pressed',q===k);$('sn').textContent=t}else $('sn').textContent=t+': ancora chiuso'};$('sn').textContent=SKN.find(s=>s[0]===skin)[1];show('vestiti');$('s-'+skin).scrollIntoView({block:'nearest',inline:'center'})}
function over(){st='card';off();fx(60,57,53);say('Riproviamo!',['riprova']);card('Riproviamo?','I cuoricini sono finiti, ma Sara non si arrende.',[['Riprova',()=>start(L)],['Livelli',levels,1]])}
function done(){st='card';off();const b=done_(),n=Math.max(1,G.hp);stars[L]=Math.max(stars[L],n);store.set('stelle',stars);tops[L]=Math.max(tops[L]||0,diff);store.set('velocita',tops);const perf=!G.colpi&&G.hp===3;if(perf){perfetti[L]=1;store.set('perfetti',perfetti)}
 // solo nell'app Android: sul sito non esiste alcuna pubblicita, e con un livello perfetto non si chiama mai
 else window.FragolinaAds?.show?.();
 const a=done_(),nw=SKN.find(s=>s[2]>b&&s[2]<=a),last=L===NL-1,t=(last?'Sara ha finito il suo grande viaggio! ':'')+(perf?'Nemmeno uno sbaglio! ':'')+(G.rotti?`Con i capricci ${G.rotti===1?'si è rotta una cosa':`si sono rotte ${G.rotti} cose`}: Sara chiede scusa a Pongo e rimette a posto. `:!G.fag&&L?'Pongo è fiero di Sara: è stata gentile con tutti. ':'')+`Hai preso ${G.pts} punti.`+(G.got===(1<<G.wd.length)-1?` Hai scritto ${G.wd}!`:'')+(nw?` Nuovo vestito: ${nw[1]}!`:'');say(perf?'Bravissima!':'Brava!',[perf?'brava2':'brava1']);card(perf?'Perfetto!':last?'Festa grande!':'Evviva!',t,[last?['Menu',home]:['Avanti',()=>intro(L+1)],...(nw?[['Provalo',()=>{home();wardrobe();$('s-'+nw[0]).click()},1]]:[]),...listen(t),...(last?[]:[['Menu',home,1]])],n)}
function pause(){if(st!=='play')return;hush();st='card';card('Pausa','Sara riprende fiato.',[['Continua',()=>{show();st='play'}],['Ricomincia',()=>G.sch?lesson(G.sch.Z.id):start(L),1],G.sch?['Scuola',school,1]:['Menu',home,1]])}
function menu(){const n=next();lab($('go'),'play',done_()===NL?'Gioca ancora':`Gioca: livello ${n+1}`);$('go').onclick=()=>intro(n);for(const b of $('df').children)b.setAttribute('aria-pressed',+b.dataset.d===diff)}
$('gl').onclick=levels;$('gv').onclick=wardrobe;$('bl').onclick=$('bv').onclick=home;
for(const b of $('df').children)b.onclick=()=>{diff=+b.dataset.d;store.set('diff',diff);menu()};
const sl=()=>{lab($('snd'),mute?'muto':'voce',mute?'Muto':'Suono');lab($('gm'),mute?'muto':'voce',mute?'Muto':'Suono')};sl();$('gm').onclick=$('snd').onclick=()=>{mute=!mute;store.set('mute',mute);sl();if(mute)hush();$('snd').blur()};$('pau').onclick=pause;
let pd=null;const cv=$('c');cv.addEventListener('pointerdown',e=>{e.preventDefault();wake();pd={x:e.clientX,y:e.clientY};cv.setPointerCapture?.(e.pointerId)});
cv.addEventListener('pointermove',e=>{if(!pd)return;const x=e.clientX-pd.x,y=e.clientY-pd.y;if(Math.max(Math.abs(x),Math.abs(y))<26)return;pd=null;if(Math.abs(x)>Math.abs(y))side(x>0?1:-1);else if(y<0)jump()});
cv.addEventListener('pointerup',e=>{if(pd){if(st==='play'&&G?.sch)tapSchool(e.clientX);else jump()}pd=null});cv.addEventListener('pointercancel',()=>pd=null);
addEventListener('keydown',e=>{if(st!=='play')return;const c=e.code;if(/^(Space|Arrow|Key[WAD]$)/.test(c)){e.preventDefault();if(e.repeat)return;if(c==='ArrowLeft'||c==='KeyA')side(-1);else if(c==='ArrowRight'||c==='KeyD')side(1);else if(c!=='ArrowDown')jump()}if(c==='Escape')pause()});
document.addEventListener('visibilitychange',()=>document.hidden&&pause());
let lt=0,sl0=0,sn=0;function loop(t){const raw=(t-lt)/1000||0,dt=Math.min(.034,raw);lt=t;if(st==='play'){upd(dt);if(st==='play')music();if(raw<.3){sl0+=raw;if(++sn===90){if(sl0/sn>.027&&qual>.8){qual=qual>1.2?1.2:.8;if(qual<1)R.shadowMap.enabled=sun.castShadow=false;size()}sl0=sn=0}}}if(st!=='card'||!G)T+=dt;frame(st==='card'&&G?0:dt);requestAnimationFrame(loop)}
// ==== Scuola di Fragolina: nessuna fretta e nessun errore punito. Sara si ferma davanti ai palloncini e aspetta.
const NOME={A:'a',B:'bi',C:'ci',D:'di',E:'e',F:'effe',G:'gi',H:'acca',I:'i',L:'elle',M:'emme',N:'enne',O:'o',P:'pi',Q:'cu',R:'erre',S:'esse',T:'ti',U:'u',V:'vu',Z:'zeta'};
const COME={A:['ape','ape'],B:['banana','banana'],C:['coniglio','coniglio'],D:['dado','dado'],E:['elefante','elefante'],F:['fragola','fragola'],G:['gatto','gatto'],H:['hamburger','hamburger'],I:['isola','isola'],L:['luna','luna'],M:['mucca','mucca'],N:['nuvola','nuvola'],O:['ombrellone','ombrellone'],P:['palma','palma'],Q:['quadro','quadro'],R:['rana','rana'],S:['stella','stella'],T:['torta','torta'],U:['uva','uva'],V:['vaso','vaso'],Z:['zucca','zucca']};
const NUM=['zero','uno','due','tre','quattro','cinque','sei','sette','otto','nove','dieci','undici','dodici'],PLU={fragola:'fragole',zucca:'zucche',stella:'stelle',rana:'rane',gatto:'gatti',ape:'api',fungo:'funghi'},FEM=/fragola|zucca|stella|rana|ape/;
const rnd=n=>Math.floor(Math.random()*n),mixA=a=>{a=[...a];for(let i=a.length-1;i>0;i--){const j=rnd(i+1);[a[i],a[j]]=[a[j],a[i]]}return a},pick=(a,n)=>mixA(a).slice(0,n);
// una domanda: t testo a schermo, v frase letta, o risposte, r giusta, k oggetto-premio, w frase premio, n quanti oggetti mostrare
const qLet=(l,all,n)=>({t:'Prendi la '+l,v:`Prendi la ${NOME[l]}.`,o:mixA([l,...pick(all.filter(x=>x!==l),n-1)]),r:l,k:COME[l][0],w:`${NOME[l]}, come ${COME[l][1]}!`,vi:['prendi','s-'+l],wi:['s-'+l,'w-'+l]});
const qShow=l=>({t:`${l} come ${COME[l][1]}`,v:`Questa è la ${NOME[l]}. ${NOME[l]}, come ${COME[l][1]}. Toccala!`,o:[l],r:l,k:COME[l][0],w:`${COME[l][1]}!`,show:1,vi:['s-'+l,'w-'+l,'tocca'],wi:['w-'+l]});
const qNum=(x,all,n)=>({t:'Prendi '+([1,8,11].includes(x)?'l’':'il ')+x,v:`Prendi il numero ${NUM[x]}.`,o:mixA([x,...pick(all.filter(y=>y!==x),n-1)]),r:x,k:'fragola',nk:x,w:`${NUM[x]}!`,vi:['prendi-n','n-'+x],wi:['n-'+x]});
const qConta=x=>({t:'Contiamo insieme!',v:'Contiamo le fragole!',conta:x,vi:['conta']});
const TH=['fragola','zucca','stella','rana','gatto'];
const qQuante=(x,mx)=>{const k=TH[rnd(TH.length)],v=[x-2,x-1,x+1,x+2].filter(y=>y>0&&y<=mx);return{t:FEM.test(k)?'Quante sono?':'Quanti sono?',v:`${FEM.test(k)?'Quante':'Quanti'} ${PLU[k]} vedi? Contiamole insieme.`.replace('Contiamole',FEM.test(k)?'Contiamole':'Contiamoli'),o:mixA([x,...pick(v,2)]),r:x,top:Array(x).fill(k),vi:['conta-t'],wi:['n-'+x],w:`${x===1?(FEM.test(k)?'una':'un'):NUM[x]} ${x===1?k:PLU[k]}!`}};
const qIniz=(l,all)=>({t:COME[l][1].toUpperCase().replace(/^./,'_'),v:`${COME[l][1]}. Con che lettera comincia ${COME[l][1]}?`,o:mixA([l,...pick(all.filter(x=>x!==l),2)]),r:l,top:[COME[l][0]],k:COME[l][0],vi:['w-'+l,'inizia'],wi:['s-'+l,'w-'+l],w:`${NOME[l]}, come ${COME[l][1]}!`});
const near3=x=>{const s=new Set([x]);while(s.size<3){const y=x+rnd(5)-2;if(y>0)s.add(y)}return mixA([...s])};
const qDopo=x=>({t:`${x-2>0?x-2+'  ':''}${x-1}  ${x}  ?`,v:`Che numero viene dopo il numero ${NUM[x]}?`,o:near3(x+1),r:x+1,w:`${NUM[x]}, ${NUM[x+1]}!`,k:'stella'});
const qSomma=(a,b)=>({t:`${a} + ${b} = ?`,v:`${NUM[a]} più ${NUM[b]}. Quanto fa?`,o:near3(a+b),r:a+b,top:[...Array(a).fill('fragola'),null,...Array(b).fill('fragola')],w:`${NUM[a]} più ${NUM[b]} fa ${NUM[a+b]}!`});
const qMin=l=>{const ok=[...'ABDEFGHLMNQRT'].filter(x=>x!==l);return{t:l+' piccola',v:`Questa è la ${NOME[l]} grande. Trova la ${NOME[l]} piccola!`,o:mixA([l.toLowerCase(),...pick(ok,2).map(x=>x.toLowerCase())]),r:l.toLowerCase(),big:l,k:COME[l][0],w:`${NOME[l]} grande, ${NOME[l]} piccola!`}};
const qAni=k=>({t:cap(k),v:`Dov’è ${ANI[k][0]}?`,mesh:1,o:mixA([k,...pick(AK.filter(x=>x!==k),2)]),r:k,w:`${ANI[k][0]}!`,vi:['dove','a-'+k],wi:['a-'+k],k,word:cap(k)});
const VER=AK.filter(k=>ANI[k][1]),qVer=k=>({t:ANI[k][1]+'!',v:`Chi fa ${ANI[k][1]}?`,mesh:1,o:mixA([k,...pick(AK.filter(x=>x!==k),2)]),r:k,w:`${ANI[k][0]} fa ${ANI[k][1]}!`,wi:['a-'+k],k,word:cap(k)});
const SIL=[['MA','mare'],['PA','palla'],['LU','luna'],['ZU','zucca'],['RA','rana'],['TO','torta'],['BA','banana'],['NU','nuvola'],['FA','farfalla'],['DA','dado'],['SO','sole'],['VA','vaso']],SK3={PA:'pallone',LU:'luna',ZU:'zucca',RA:'rana',TO:'torta',BA:'banana',NU:'nuvola',DA:'dado',VA:'vaso'};
const qSil=i=>{const[s,w]=SIL[i];return{t:'Prendi '+s,v:`Prendi ${s.toLowerCase()}, come ${w}.`,o:mixA([s,...pick(SIL.filter(x=>x[0]!==s),2).map(x=>x[0])]),r:s,k:SK3[s]||'fragola',w:`${s.toLowerCase()}, ${w}!`}};
const PAR=[['LUNA','luna'],['RANA','rana'],['TORTA','torta'],['ZUCCA','zucca'],['GATTO','gatto'],['DADO','dado'],['MUCCA','mucca'],['STELLA','stella']];
const qPar=([w,k])=>[...w].map((l,i)=>({t:[...w].map((c,j)=>j<i?c:'_').join(' '),v:i?`Adesso prendi la ${NOME[l]}.`:`Scriviamo ${w.toLowerCase()}. Prima la ${NOME[l]}.`,o:mixA([l,...pick([...'AEIOULMNRSTCDGZ'].filter(x=>x!==l),2)]),r:l,top:[k],vi:i?['prendi','s-'+l]:null,wi:i===w.length-1?null:['s-'+l],w:i===w.length-1?`${w.toLowerCase()}!`:NOME[l],k:i===w.length-1?k:null,word:i===w.length-1?w:0}));
const R1=(a,b)=>Array.from({length:b-a+1},(_,i)=>a+i),VOC=[...'AEIOU'],intreccia=(ls,n)=>ls.flatMap((l,i)=>[qShow(l),...(i?[qLet(ls[rnd(i+1)],ls.slice(0,i+1),Math.min(n,i+1))]:[])]).concat(mixA(ls).slice(0,3).map(l=>qLet(l,ls,n)));
const LZ=[
 {id:'n1',e:3,n:'Uno, due, tre',w:0,q:()=>[1,2,3,...mixA([1,2,3])].map(x=>qNum(x,[1,2,3],2))},
 {id:'n2',e:3,n:'Conta le fragole',w:4,q:()=>[1,2,3,4,5].map(qConta)},
 {id:'l1',e:3,n:'Le vocali',w:6,q:()=>intreccia(VOC,2)},
 {id:'a1',e:3,n:'Gli animali',w:4,q:()=>pick(AK,8).map(qAni)},
 {id:'n3',e:4,n:'Numeri fino a 5',w:3,q:()=>mixA([1,2,3,4,5,...pick([3,4,5],2)]).map(x=>qNum(x,R1(1,5),3))},
 {id:'n4',e:4,n:'Quante sono?',w:0,q:()=>mixA([1,2,3,4,5,3,4]).map(x=>qQuante(x,5))},
 {id:'l2',e:4,n:'B C D F G',w:1,q:()=>intreccia([...'BCDFG'],3)},
 {id:'l3',e:4,n:'Comincia con... vocali',w:9,q:()=>mixA(VOC).map(l=>qIniz(l,VOC))},
 {id:'a2',e:4,n:'Chi fa questo verso?',w:0,q:()=>pick(VER,8).map(qVer)},
 {id:'n5',e:5,n:'Numeri fino a 10',w:7,q:()=>mixA([6,7,8,9,10,...pick([6,7,8,9],2)]).map(x=>qNum(x,R1(4,10),3))},
 {id:'n6',e:5,n:'Contiamo fino a 10',w:5,q:()=>mixA([5,6,7,8,9,10]).map(x=>qQuante(x,11))},
 {id:'l4',e:5,n:'H L M N P Q',w:2,q:()=>intreccia([...'HLMNPQ'],3)},
 {id:'l5',e:5,n:'R S T V Z',w:8,q:()=>intreccia([...'RSTVZ'],3)},
 {id:'l6',e:5,n:'Con che lettera comincia?',w:4,q:()=>pick([...'BCDFGLMNPRSTVZAEIOU'],8).map(l=>qIniz(l,[...'BCDFGLMNPRSTVZAEIOU']))},
 {id:'n7',e:6,n:'Che numero viene dopo?',w:3,q:()=>pick(R1(2,10),8).map(qDopo)},
 {id:'n8',e:6,n:'Le somme',w:5,q:()=>pick([[1,1],[2,1],[2,2],[3,1],[3,2],[4,1],[3,3],[4,2],[5,2],[4,4],[5,1],[5,3]],8).map(a=>qSomma(...a))},
 {id:'l7',e:6,n:'Grandi e piccole',w:6,q:()=>pick([...'ABDEFGHLMNQRT'],8).map(qMin)},
 {id:'l8',e:6,n:'Le sillabe',w:8,q:()=>pick(R1(0,SIL.length-1),8).map(qSil)},
 {id:'l9',e:6,n:'Scriviamo le parole',w:9,q:()=>pick(PAR,2).flatMap(qPar)}];
const LI={n1:'123',n2:'@fragola',l1:'AEI',a1:'@animali',n3:'5',n4:'@zucca',l2:'BC',l3:'@ape',a2:'@gallina',n5:'10',n6:'@fragola',l4:'HL',l5:'RS',l6:'@gatto',n7:'4 ?',n8:'1+1',l7:'Aa',l8:'MA',l9:'@torta'};
let medal=store.get('medaglie',{}),nome=String(store.get('nome','')).slice(0,14);
const brava=()=>`${['Brava','Bravissima','Evviva','Fantastico'][rnd(4)]}${nome?', '+nome:''}! `;
// ---- palloncini
const SG=new THREE.Group();sc.add(SG);const BC=['#e3263a','#2f7fd6','#2f9a48'],SL=1.95;
function balloon(txt,c){const k=document.createElement('canvas');k.width=k.height=256;const g=k.getContext('2d');g.strokeStyle='#ffffffcc';g.lineWidth=5;g.beginPath();g.moveTo(128,206);g.quadraticCurveTo(140,232,126,254);g.stroke();g.fillStyle=c;g.beginPath();g.ellipse(128,106,100,102,0,0,7);g.fill();g.beginPath();g.moveTo(128,196);g.lineTo(110,220);g.lineTo(146,220);g.fill();g.fillStyle='#ffffff55';g.beginPath();g.ellipse(86,62,20,30,.6,0,7);g.fill();
 const s=String(txt),z=s.length>1?98:138;g.font=`900 ${z}px Nunito,"Arial Rounded MT Bold",Arial,sans-serif`;g.textAlign='center';g.textBaseline='alphabetic';g.lineJoin='round';g.lineWidth=16;g.strokeStyle='#4a1220';const y=/[a-z]/.test(s)?(/[gpq]/.test(s)?128:142):106+z*.36;g.strokeText(s,128,y);g.fillStyle='#fff';g.fillText(s,128,y);const t=new THREE.CanvasTexture(k);t.encoding=THREE.sRGBEncoding;return new THREE.Sprite(new THREE.SpriteMaterial({map:t,fog:false}))}
function clearSG(){for(const c of[...SG.children]){if(c.isSprite){c.material.map.dispose();c.material.dispose()}SG.remove(c)}}
const QS=(G,i)=>19+i*19;
function lesson(z){hush();const Z=LZ.find(x=>x.id===z),q=Z.q(),len=19+q.length*19;L=Z.w*3;road(len,.35,{s:0,a:.35,w:16},z.charCodeAt(1)+Z.e);
 G={I:[],F:[],len,v:6.2,x:0,ln:0,d:0,y:0,vy:0,j:0,hp:3,m:0,mode:'normale',mt:0,cure:0,inv:0,ops:0,shoe:0,pts:0,end:0,lost:0,bk:0,ph:0,pop:0,ang:0,sch:{Z,q,i:-1,s:'run',op:[],top:[],t:0,ok:0,first:1,joy:null}};
 theme(WD[Z.w]);pathMesh(len);scenery(WD[Z.w],len);clearSG();BG.visible=false;show();st='play';off();$('hud').classList.add('on','sc');$('way').style.display='block';$('msg').style.opacity=0;camS=0;nextQ()}
function nextQ(){const s=G.sch;s.i++;s.s='run';s.first=1;clearSG();s.op=[];s.top=[];$('ask').classList.remove('on');if(s.i>=s.q.length){s.s='fine';return}
 const q=s.q[s.i],z=QS(G,s.i);if(q.conta){for(let k=0;k<q.conta;k++){const m=mesh('fragola',1),a=at(z-7+k*2.1,0);m.position.set(a.x,a.y+.45,a.z);m.scale.setScalar(.75);SG.add(m);s.op.push({m,z:z-7+k*2.1,n:k+1})}s.s='conta';ask(q);return}
 const n=q.o.length,ls=n===1?[0]:n===2?[-1,1]:[-1,0,1],cs=mixA(BC);q.o.forEach((o,i)=>{if(q.mesh){const m=mesh(o,1),a=at(z,ls[i]*SL),b=alt(o,1.6);m.position.set(a.x,a.y+1.55,a.z);m.scale.setScalar(b);m.rotation.y=-a.h;const nu=mesh('nuvola');nu.position.set(0,-.62/b,0);nu.rotation.y=Math.PI;nu.scale.setScalar(.95/b);m.add(nu);SG.add(m);s.op.push({m,l:ls[i],o,y:a.y+1.55,z,b});return}const m=balloon(o,cs[i]),a=at(z,ls[i]*SL);m.position.set(a.x,a.y+2,a.z);m.scale.set(1.8,1.8,1);SG.add(m);s.op.push({m,l:ls[i],o,y:a.y+2,z})});
 if(q.big){const m=balloon(q.big,'#8a4fc8'),a=at(z+1,0);m.position.set(a.x,a.y+4.1,a.z);m.scale.set(2.1,2.1,1);SG.add(m)}
 if(q.top){const T_=q.top,N_=T_.length,row=N_>5&&!T_.includes(null)?5:N_,one=N_===1;T_.forEach((k,i)=>{if(!k){const m=balloon('+','#ff8a2b'),c=i-(row-1)/2,a=at(z+1,c*.95);m.position.set(a.x,a.y+3.85,a.z);m.scale.set(.95,.95,1);SG.add(m);return}
  const m=mesh(k),r=Math.floor(i/row),inr=Math.min(row,N_-r*row),c=i%row-(inr-1)/2,sp=N_>7&&row===N_?.8:1.02,a=at(z+1,c*sp),bs=GEO[k].boundingBox||(GEO[k].computeBoundingBox(),GEO[k].boundingBox),h=bs.max.y-bs.min.y,wd=Math.max(h,bs.max.x-bs.min.x),sz=(one?1.75:sp*.86)/wd;m.scale.setScalar(sz);m.position.set(a.x,a.y+(one?3.0:3.2+(N_>row&&r===0?1.05:0))-bs.min.y*sz,a.z);m.rotation.y=-a.h;SG.add(m);s.top.push({m,one,ry:-a.h})})}}
function ask(q,re){$('qt').textContent=q.t;$('ask').classList.add('on');$('ask').classList.toggle('w',/_ /.test(q.t));say(q.v,q.vi)}
function choose(i){const s=G?.sch;if(!s||s.s!=='wait')return;const o=s.op[i];if(!o||o.gone)return;const q=s.q[s.i];
 if(o.o===q.r){if(s.first){s.ok++}s.s='go';s.g=o;G.ln=o.l;G.vy=6.5;fx(72,79);hush();if(q.mesh)incontra(q.r)}
 else{s.first=0;o.gone=.01;fx(60,57);if(q.mesh){const n=ANI[o.o][0];say(`${/^la /.test(n)?'Questa':'Questo'} è ${n}. Riproviamo! ${q.v}`,q.vi&&['a-'+o.o,'riprova',...q.vi]);s.t=0;return}
  const n=typeof o.o==='number'?`il numero ${NUM[o.o]}`:o.o.length>1?o.o.toLowerCase():`la ${NOME[o.o.toUpperCase()]}`;say(`Questo è ${n}. Riproviamo! ${q.v}`.replace('Questo è la','Questa è la'),q.vi&&[typeof o.o==='number'?'n-'+o.o:'s-'+o.o,'riprova',...q.vi]);s.t=0}}
function tapSchool(x){const s=G.sch;if(s.s!=='wait'){return}let b=-1,bd=1e9;s.op.forEach((o,i)=>{if(o.gone)return;const p=o.m.position.clone().project(cam),d=Math.abs((p.x*.5+.5)*innerWidth-x);if(d<bd){bd=d;b=i}});if(bd<innerWidth*.24)choose(b)}
function laneSchool(l){const i=G.sch.op.findIndex(o=>o.l===l);if(i>=0)choose(i)}
function updS(dt){const s=G.sch,q=s.q[s.i];s.t+=dt;let v=G.v;const zq=q?QS(G,s.i):1e9;
 G.vy-=22*dt;G.y+=G.vy*dt;if(G.y<=0){G.y=0;G.vy=0;G.j=0}G.pop-=dt;
 for(const o of s.op)if(o.gone){o.gone+=dt;const k=Math.max(0,1-o.gone*2.2);o.m.position.x+=Math.sin(o.gone*40)*.03;o.m.position.y+=dt*2.5;o.b?o.m.scale.setScalar(o.b*k||.001):o.m.scale.set(1.8*k,1.8*k,1);if(!k)o.m.visible=false}
 if(s.s==='run'&&q){const r=zq-5.4-G.d;v=G.v*Math.max(.12,Math.min(1,r/2.5));if(r<.08){s.s='wait';s.t=0;ask(q)}}
 else if(s.s==='wait'){v=0;if(s.t>11){s.t=0;say(q.v,q.vi)}}
 else if(s.s==='go'){v=5.5;if(G.d>zq-.5){s.g.m.visible=false;burst(zq,s.g.l*SL,1.8,['#ffd34d','#ff5a6e','#38b3a4','#ffffff'],22,6);fx(72,76,79,84);G.pts++;s.s='joy';s.t=0;s.op.forEach(o=>o.m.visible=false);$('ask').classList.remove('on');pop(q.word||String(q.r));say(brava()+q.w,q.wi&&['brava'+(1+rnd(3)),...q.wi]);G.ln=0;s.top.forEach(o=>o.m.visible=!q.k&&!o.one);
   if(q.k){const n=q.nk||1;s.joy=[];for(let i=0;i<n;i++){const m=mesh(q.k),bs=GEO[q.k].boundingBox||(GEO[q.k].computeBoundingBox(),GEO[q.k].boundingBox),wd=Math.max(bs.max.y-bs.min.y,bs.max.x-bs.min.x),row=Math.min(5,n),r=Math.floor(i/row),inr=Math.min(row,n-r*row);SG.add(m);s.joy.push({m,s:(n>1?.72:1.7)/wd,x:(i%row-(inr-1)/2)*.85,y:(n>1?2.7-r*.85+(n>5?.85:0):1.9),b:bs.min.y})}}}}
 else if(s.s==='joy'){v=3.4;if(s.joy)for(const j of s.joy){const a=at(G.d+4.2,j.x),k=Math.min(1,s.t*3.5)*(s.t>2.3?Math.max(0,1-(s.t-2.3)*4):1);j.m.scale.setScalar(j.s*k||.001);j.m.position.set(a.x,a.y+j.y-j.b*j.s,a.z);j.m.rotation.y=-a.h+Math.sin(s.t*3)*.5}if(s.t>2.6){s.joy=null;nextQ()}}
 else if(s.s==='conta'){v=3.1;for(const o of s.op)if(!o.d&&G.d>o.z-.35){o.d=1;o.m.visible=false;burst(o.z,0,1,['#ff5a6e','#ffd34d'],8,4);tone(72+o.n*2,ac?ac.currentTime:0,.25,.16);pop(String(o.n));say(NUM[o.n],['n-'+o.n]);G.pts++}
  const z1=s.op[s.op.length-1].z;if(G.d>z1+2.6&&!s.dn){s.dn=1;s.t=0;s.ok++;pop(String(q.conta));say(brava()+(q.conta===1?'Una fragola!':`${NUM[q.conta]} fragole!`),['brava'+(1+rnd(3)),'n-'+q.conta]);fx(72,76,79,84)}if(s.dn&&s.t>1.9){s.dn=0;nextQ()}}
 G.d+=v*dt;s.v=v;G.x+=(G.ln*SL-G.x)*Math.min(1,dt*6);G.ph+=v*dt*1.75;
 for(const o of s.top)if(o.one)o.m.rotation.y=o.ry+Math.sin(T*1.6)*.55;for(const o of s.op)if(o.y&&!o.gone)o.m.position.y=o.y+.09*Math.sin(T*2.4+(o.l||0)*2);
 $('way').firstChild.style.width=100*Math.max(0,s.i)/s.q.length+'%';
 if(!G.end&&G.d>=G.len){G.end=.01;G.ln=0;fx(72,76,79,84,79,84)}
 if(G.end){G.d=G.len;G.end+=dt;if(Math.random()<dt*14)burst(G.d+1,(Math.random()-.5)*5,4.5,['#ff3355','#ffd34d','#38b3a4','#ff8fc0','#ffffff'],3,2);if(G.end>3.2)doneS()}}
function doneS(){st='card';off();const s=G.sch,p=s.ok/s.q.length,n=p>=.7?3:p>=.4?2:1,Z=s.Z;medal[Z.id]=Math.max(medal[Z.id]||0,n);store.set('medaglie',medal);const i=LZ.indexOf(Z),t=`${nome?`Brava ${nome}!`:'Brava!'} Hai finito la lezione.`;clearSG();card(Z.n,t,[...(i<LZ.length-1?[['Avanti',()=>lesson(LZ[i+1].id)]]:[]),['Ancora',()=>lesson(Z.id),1],['Scuola',school,1]],n);say(t)}
function school(){hush();if(G||!W.length)home();st='home';clearSG();$('nm').value=nome;$('rv').hidden=!/github\.io$|^localhost$/.test(location.hostname);$('ls').innerHTML=[3,4,5,6].map(e=>`<section><h3><b class="e">${e}</b>${e} anni</h3><div>${LZ.filter(z=>z.e===e).map(z=>`<button id="z-${z.id}" class="${z.id[0]}"><b class="g">${LI[z.id][0]==='@'?ic(LI[z.id].slice(1)):LI[z.id]}</b><em>${z.n}</em><span>${[1,2,3].map(k=>`<i class="${k<=(medal[z.id]||0)?'s':''}"></i>`).join('')}</span></button>`).join('')}</div></section>`).join('');for(const z of LZ)$('z-'+z.id).onclick=()=>{wake();lesson(z.id)};
 try{const v=speechSynthesis.getVoices();$('nv').hidden=!(v.length&&!v.some(x=>x.lang.startsWith('it')))}catch{$('nv').hidden=false}show('scuola')}
$('nm').oninput=()=>{nome=$('nm').value.replace(/[^\p{L} '’-]/gu,'').trim().slice(0,14);store.set('nome',nome)};
// ---- lavagna: si ripassa la lettera col dito
const LAV=[...'AEIOUBCDFGHLMNPQRSTVZ'],LAN=R1(0,9).map(String);let lk=0,lset=LAV,lc=null;
function board(set=lset,i=0){hush();if(G||!W.length)home();st='home';lset=set;lk=(i+set.length)%set.length;show('lavagna');$('lt').textContent=set===LAV?'Le lettere':'I numeri';drawB();const c=set[lk];say(set===LAV?`${NOME[c]}, come ${COME[c][1]}. Ripassala con il dito!`:`${NUM[+c]}. Ripassalo con il dito!`,set===LAV?['s-'+c,'w-'+c]:['n-'+c])}
function drawB(){const k=$('lc'),r=k.getBoundingClientRect(),s=Math.max(200,Math.round(Math.min(r.width,r.height)||320));k.width=k.height=s;const g=k.getContext('2d'),c=lset[lk],m=document.createElement('canvas');m.width=m.height=s;const q=m.getContext('2d');for(const x of[g,q]){x.font=`700 ${s*.92}px Nunito,Arial,sans-serif`;x.textAlign='center'}
 const y=s*.83;q.fillStyle='#000';q.fillText(c,s/2,y);q.lineWidth=s*.035;q.lineJoin='round';q.strokeText(c,s/2,y);const px=q.getImageData(0,0,s,s).data,pts=[],st_=Math.max(4,Math.round(s/48));for(let a=0;a<s;a+=st_)for(let b=0;b<s;b+=st_)if(px[(b*s+a)*4+3]>128)pts.push([a,b,0]);lc={g,m,s,pts,on:0,last:null,ok:0};
 g.clearRect(0,0,s,s);g.globalAlpha=.32;g.drawImage(m,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-in';g.fillStyle='#fff';g.fillRect(0,0,s,s);g.globalCompositeOperation='source-over';lc.p=document.createElement('canvas');lc.p.width=lc.p.height=s}
function strokeB(e){if(!lc||!lc.on||lc.ok)return;const k=$('lc'),r=k.getBoundingClientRect(),x=(e.clientX-r.left)*lc.s/r.width,y=(e.clientY-r.top)*lc.s/r.height,q=lc.p.getContext('2d'),w=lc.s*.17,a=lc.last||[x,y];q.globalCompositeOperation='source-over';q.strokeStyle=`hsl(${(x+y)/lc.s*180},90%,62%)`;q.lineWidth=w;q.lineCap='round';q.beginPath();q.moveTo(...a);q.lineTo(x+.01,y);q.stroke();q.globalCompositeOperation='destination-in';q.drawImage(lc.m,0,0);lc.g.drawImage(lc.p,0,0);
 for(const p of lc.pts)if(!p[2]){const dx=x-a[0],dy=y-a[1],l=dx*dx+dy*dy,t=l?Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/l)):0;if(Math.hypot(p[0]-a[0]-dx*t,p[1]-a[1]-dy*t)<w*.55)p[2]=1}lc.last=[x,y];
 if(lc.pts.filter(p=>p[2]).length>lc.pts.length*.88){lc.ok=1;lc.on=0;fx(72,76,79,84);const c=lset[lk];say(brava()+(lset===LAV?`${NOME[c]}, come ${COME[c][1]}!`:`${NUM[+c]}!`),['brava'+(1+rnd(3)),...(lset===LAV?['s-'+c,'w-'+c]:['n-'+c])]);$('ln').classList.add('go')}}
{const k=$('lc');k.addEventListener('pointerdown',e=>{e.preventDefault();wake();if(lc){lc.on=1;lc.last=null;try{k.setPointerCapture(e.pointerId)}catch{}strokeB(e)}});k.addEventListener('pointermove',strokeB);for(const n of['pointerup','pointercancel'])k.addEventListener(n,()=>{if(lc)lc.on=0})}
const goB=i=>{$('ln').classList.remove('go');board(lset,i)};$('ln').onclick=()=>goB(lk+1);$('lp').onclick=()=>goB(lk-1);$('lr').onclick=()=>goB(lk);$('bb').onclick=()=>{hush();school()};
$('wl').onclick=()=>{wake();$('ln').classList.remove('go');board(LAV,0)};$('wn').onclick=()=>{wake();$('ln').classList.remove('go');board(LAN,1)};
$('gs').onclick=()=>{wake();school()};$('bs').onclick=home;$('rp').onclick=()=>{const s=G?.sch;if(s&&s.q[s.i]){say(s.q[s.i].v,s.q[s.i].vi);s.t=0}$('rp').blur()};

size();stage();menu();requestAnimationFrame(loop);
}
