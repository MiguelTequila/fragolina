from simboli import *
def felce():
    for i in range(9):
        a=i*math.tau/9+.2;tube([(.05*math.cos(a),.05*math.sin(a),0),(.35*math.cos(a),.35*math.sin(a),.8),(.85*math.cos(a),.85*math.sin(a),.75+.2*(i%2))],.03,mat('2f7a35'))
        for d,h in((.3,.72),(.52,.84),(.75,.82)):ball((d*math.cos(a),d*math.sin(a),h),(.2,.3-.16*d,.04),mat('4cae4a' if i%2 else '3c9640'),rot=(0,.25,a))
    ball((0,0,.35),(.16,.16,.35),mat('8a5a34'))
def corallo():
    c=mat('ff6f7d',.6)
    for p in([(0,0,0),(0,0,.6),(.1,0,1.5)],[(0,0,.4),(-.35,0,.7),(-.45,0,1.25)],[(0,0,.6),(.4,.1,.85),(.55,.1,1.35)],[(-.3,0,.7),(-.62,0,.85),(-.75,0,1.1)]):tube(p,.12,c);ball(p[-1],.14,c)
    for x,y,s in((.45,-.2,.2),(-.4,-.25,.16),(.2,.3,.22)):ball((x,y,.1),s,mat('ffb35c'))
def alga():
    for x,h,c in((-.25,1.5,'2fa37a'),(.05,2.0,'3fbf8a'),(.32,1.2,'2f8f6d')):tube([(x,0,0),(x+.15,0,h*.3),(x-.15,0,h*.6),(x+.08,0,h)],.09,mat(c,.6))
def conchiglia():
    for i in range(9):a=math.radians(-70+140*i/8);ball((.3*math.sin(a),0,.12+.36*math.cos(a)),(.1,.17,.36),mat('ffb8c9' if i%2 else 'ffd9e0',.35),rot=(0,a,0))
    ball((0,-.02,.1),(.2,.2,.12),mat('ff9cb5',.35))
def igloo():
    w=mat('eef7ff',.7);d=mat('b9d6ef',.7);o=ball((0,0,0),(1.15,1.15,1.2),w)
    for z in(.35,.68,.95):ring(1.17*math.sqrt(max(0,1-(z/1.2)**2)),.02,z,d)
    cone((0,-1.1,.3),.5,.5,.7,w,rot=(math.pi/2,0,0));cone((0,-1.46,.28),.34,.34,.04,mat('34406b'),rot=(math.pi/2,0,0),bev=0)
def ghiaccio():
    box((0,0,.4),(.85,.7,.78),mat('a9dcf7',.08),bev=.08);box((-.1,-.36,.5),(.12,.02,.35),mat('ffffff',.1),bev=.01);box((.12,-.36,.58),(.07,.02,.2),mat('ffffff',.1),bev=.01)
def pianeta():
    ball((0,0,1.5),.75,mat('ff9a5c',.7));ring(1.15,.09,1.5,mat('ffe08a',.4),rot=(.45,.25,0));[ball((x,-.62,z),(s,.12,s*.8),mat('e0703c',.8)) for x,z,s in((-.25,1.7,.2),(.25,1.4,.15),(.0,1.15,.17))]
def torre():
    s=mat('d9d2e6',.85);cone((0,0,1.4),.75,.68,2.8,s);cone((0,0,2.85),.85,.85,.3,s)
    for i in range(8):a=i*math.tau/8;box((.76*math.cos(a),.76*math.sin(a),3.1),(.28,.28,.3),s,rot=(0,0,a),bev=.03)
    box((0,-.7,1.9),(.3,.1,.55),mat('4a3f6b'),bev=.05);ball((0,-.7,2.18),(.15,.05,.12),mat('4a3f6b'));cone((0,0,3.7),.03,.03,1.3,mat('8a5a34'),bev=0,v=8);box((.3,0,4.1),(.55,.03,.36),mat('e3263a'),bev=.01)
def botte():
    b=mat('a8683a',.7);ball((0,0,.48),(.44,.44,.62),b);cone((0,0,.03),.34,.36,.1,b);cone((0,0,.95),.36,.34,.08,mat('8a5230'));[ring(r,.03,z,mat('77838f',.3)) for z,r in((.2,.4),(.48,.445),(.76,.4))]
def tenda():
    cone((0,0,.8),1.3,1.3,1.6,mat('ffffff'),v=24,bev=0)
    for i in range(12):
        a=i*math.tau/12
        if i%2:box((1.27*math.cos(a),1.27*math.sin(a),.8),(.06,.64,1.6),mat('e3263a'),rot=(0,0,a),bev=.01)
    o=cone((0,0,2.2),1.55,.05,1.3,mat('ffffff'),v=24,bev=0);o.data.materials.append(mat('e3263a'))
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*12)%2
    ball((0,0,2.95),.14,mat('ffc52e'));box((0,-1.28,.55),(.6,.1,1.1),mat('4a1220'),bev=.05)
def palloncini():
    for x,y,z,c in((-.4,0,1.9,'e3263a'),(.4,.05,2.0,'2f7fd6'),(0,-.1,2.5,'ffc52e'),(.05,.2,1.6,'58c46a')):ball((x,y,z),(.36,.36,.43),mat(c,.2));tube([(x,y,z-.42),(x*.5,y*.5,z*.45),(0,0,.1)],.014,mat('ffffff'))
    box((0,0,.1),(.3,.3,.2),mat('ff8fc0'))
def carota():
    cone((0,0,.38),.06,.3,.76,mat('ff8a2b',.5));ball((0,0,.76),(.3,.3,.12),mat('ff8a2b',.5));[ring(r,.014,z,mat('e06f14')) for z,r in((.3,.17),(.48,.225),(.62,.27))]
    for i in range(5):a=i*1.257;ball((.14*math.cos(a),.14*math.sin(a),1.08),(.07,.07,.3),mat('4cae4a'),rot=(.35*-math.sin(a),.35*math.cos(a),0))
def cavolo():
    ball((0,0,.4),.33,mat('c9e89a'));[ball((.33*math.cos(a),.33*math.sin(a),.3+.06*(i%2)),(.1,.3,.3),mat('7cc35a' if i%2 else '9ad672',.7),rot=(0,.35,a)) for i,a in enumerate([k*math.tau/8 for k in range(8)])]
def palazzo(c='ffb35c',t='e3263a'):
    box((0,0,1.6),(1.7,1.4,3.2),mat(c,.85),bev=.06);box((0,0,3.28),(1.9,1.6,.2),mat(t),bev=.05)
    for x in(-.45,.45):
        for z in(1.35,2.1,2.85):box((x,-.71,z),(.42,.05,.48),mat('ffffff'),bev=.02);box((x,-.735,z),(.32,.03,.38),mat('8fdcf5',.1,.2),bev=.01)
    box((0,-.72,.45),(.5,.06,.9),mat('8a5a34'),bev=.03);ball((.15,-.77,.45),.035,mat('ffc52e'));box((0,-.85,1.0),(.8,.35,.07),mat(t),bev=.02)
def semaforo():
    cone((0,0,.8),.06,.06,1.6,mat('5a6b8c'),v=12,bev=0);box((0,0,2.0),(.46,.34,1.15),mat('3a4460'),bev=.08);[ball((0,-.17,z),(.15,.06,.15),mat(c,.2,.4)) for z,c in((2.36,'ff4f5e'),(2.0,'ffd34d'),(1.64,'58d46a'))]
def cono():
    box((0,0,.05),(.75,.75,.1),mat('ff7a2b'),bev=.04);cone((0,0,.5),.27,.05,.85,mat('ff7a2b'));cone((0,0,.42),.235,.18,.18,mat('ffffff'),bev=0);cone((0,0,.7),.145,.1,.12,mat('ffffff'),bev=0)
def monte():
    for x,y,h,r in((0,0,3.2,1.6),(1.1,.3,2.2,1.1),(-1.1,.2,1.9,1.0)):cone((x,y,h/2),r,.05,h,mat('8d8fa3',.95),v=9,bev=.05);cone((x,y,h*.84),r*.45,.03,h*.4,mat('ffffff',.9),v=9,bev=.03)
def trottola():
    cone((0,0,.13),.03,.1,.26,mat('ffc52e'));cone((0,0,.42),.1,.5,.36,mat('2f7fd6',.2));cone((0,0,.68),.5,.2,.2,mat('e3263a',.2));ring(.5,.05,.6,mat('ffc52e',.2));cone((0,0,.92),.05,.05,.35,mat('ffffff'),bev=0);ball((0,0,1.1),.09,mat('e3263a'))
def anguria():
    ball((0,0,.5),.5,mat('3f9b3a',.3));[tube([(.5*math.sin(t)*math.cos(a+.08*math.sin(t*9)),.5*math.sin(t)*math.sin(a+.08*math.sin(t*9)),.5+.5*math.cos(t)) for t in[.25+2.6*k/9 for k in range(10)]],.035,mat('1f6b2c',.3)) for a in[i*math.tau/8 for i in range(8)]]
def ananas():
    ball((0,0,.75),(.45,.45,.62),mat('f0ae2e',.6));[ball((.45*math.cos(i*2.4)*math.sqrt(1-z*z),.45*math.sin(i*2.4)*math.sqrt(1-z*z),.75+.62*z),(.06,.06,.05),mat('c47c1a')) for i,z in enumerate([-.85+1.6*k/39 for k in range(40)])]
    for i in range(12):a=i*2.4;t=.7-.05*i;ball((.16*t*math.cos(a)*1.6,.16*t*math.sin(a)*1.6,1.45+.03*i),(.08,.08,.32),mat('4cae4a' if i%2 else '3c9640'),rot=(-t*math.sin(a),t*math.cos(a),0))
def vulcano():
    cone((0,0,1.2),1.7,.5,2.4,mat('7a5a50',.95),v=14,bev=.08);cone((0,0,2.42),.46,.46,.08,mat('ff7a2b',.4,.6),bev=0)
    for a,l in((-1.9,1.5),(-1.2,1.0),(.5,1.2)):tube([((.45+.52*t)*math.cos(a),(.45+.52*t)*math.sin(a),2.45-t*1.0) for t in(0,.5*l,l)],.11,mat('ff7a2b',.4,.6))
    for x,z,s in((0,2.9,.3),(.25,3.3,.38),(-.1,3.8,.45)):ball((x,0,z),s,mat('d8d2dc',.95))
def uovo():
    o=ball((0,0,.5),(.42,.42,.5),mat('fff3d6',.5));[ball((.41*math.sin(b)*math.cos(a),.41*math.sin(b)*math.sin(a),.5+.49*math.cos(b)),(.09,.09,.09),mat(c)) for a,b,c in((-1.6,1.1,'58c46a'),(-1.1,1.9,'6fc4f0'),(-2.2,1.9,'ff8fc0'),(.3,1.3,'58c46a'),(1.6,1.6,'6fc4f0'),(2.8,1.1,'ff8fc0'),(-.4,.8,'6fc4f0'))]
def osso():
    w=mat('fff6e0',.6);cone((0,0,.3),.13,.13,.95,w,rot=(0,math.pi/2,0),bev=0);[ball((s*.5,y,.3+z),.19,w) for s in(-1,1) for y,z in((0,.13),(0,-.12))]
def tulipano(c='ff5a7a'):
    tube([(0,0,0),(.05,0,.7),(0,0,1.45)],.055,mat('3f9b3a'));[ball((s*.2,0,.5),(.12,.06,.45),mat('4cae4a'),rot=(0,s*.45,0)) for s in(-1,1)]
    for i in range(6):a=i*math.pi/3;ball((.17*math.cos(a),.17*math.sin(a),1.72),(.13,.19,.36),mat(c,.5),rot=(0,.12,a))
def molla():
    r=mat('e3263a',.35);cone((0,0,.07),.42,.42,.14,mat('34406b'));tube([(.24*math.cos(t),.24*math.sin(t),.14+.022*t) for t in[k*.7 for k in range(24)]],.035,mat('b9c2cc',.2));cone((0,0,.56),.55,.55,.13,r);cone((0,0,.63),.4,.4,.03,mat('ffd34d'),bev=0);star((0,0,.655),.27,mat('ffffff'),.012,rot=(math.pi/2,0,0))
# ---- animali nuovi
def scimmia():
    peluche('8a5a38','f0cfa0',ore='tonde',ic='f0cfa0');f=mat('f0cfa0',.8);ball((0,-.27,.93),(.25,.16,.19),f);[ball((s*.12,-.3,1.05),(.12,.09,.12),f) for s in(-1,1)]
    for s in(-1,1):ball((s*.12,-.395,1.05),(.045,.03,.065),mat('1d100c',.15));ball((s*.12+.015,-.42,1.08),.015,mat('ffffff'));ball((s*.36,.0,1.0),(.12,.06,.13),f)
    ball((0,-.435,.96),(.045,.02,.025),mat('5a3420'));bocca(.87,-.425);coda([(0,.3,.25),(.35,.45,.2),(.5,.45,.55),(.35,.45,.7)],.045,'8a5a38')
def delfino():
    b=mat('4f9fdc',.3);w=mat('eaf6ff',.4);ball((0,.05,.55),(.36,.36,.5),b);ball((0,-.12,.5),(.26,.24,.4),w);ball((0,-.06,1.0),(.33,.33,.3),b);ball((0,-.42,.93),(.13,.2,.075),b);ball((0,-.4,.88),(.11,.17,.05),w)
    for s in(-1,1):ball((s*.17,-.33,1.06),(.04,.03,.06),mat('1d100c',.15));ball((s*.17+.013,-.355,1.09),.014,mat('ffffff'));ball((s*.4,-.08,.6),(.2,.08,.09),b,rot=(0,s*.6,0));ball((s*.2,.05,.07),(.22,.16,.06),b,rot=(0,0,s*.5))
    cone((0,.38,.78),.13,.02,.34,b,rot=(-.9,0,0),bev=0,v=14)
def pesce():
    o=mat('ffd23c',.35);w=mat('4f7fe0',.4);ball((0,0,.6),(.38,.45,.42),o);[ring(r,.05,.6,w,l=(0,y),rot=(math.pi/2,0,0)) for y,r in((-.12,.38),(.18,.36))]
    for s in(-1,1):ball((s*.17,-.38,.74),.1,mat('ffffff'));ball((s*.18,-.46,.75),(.055,.03,.065),mat('1d100c',.15));ball((s*.43,-.02,.52),(.17,.05,.11),mat('4f7fe0'),rot=(0,s*.5,0));ball((0,.55,.6+s*.16),(.05,.18,.16),mat('4f7fe0'),rot=(s*.5,0,0))
    ball((0,.05,1.03),(.05,.24,.13),mat('4f7fe0'));ball((0,-.45,.55),(.07,.04,.04),mat('c94f3a'))
def foca():
    g=mat('a9b8cc',.4);ball((0,.18,.36),(.4,.55,.34),g);ball((0,-.12,.62),(.28,.26,.4),g);ball((0,-.18,1.0),(.29,.28,.27),g);[ball((s*.09,-.42,.92),(.11,.08,.08),mat('eef4fb')) for s in(-1,1)];naso(z=.98,y=-.48)
    for s in(-1,1):ball((s*.13,-.41,1.08),(.045,.03,.065),mat('1d100c',.15));ball((s*.13+.015,-.437,1.11),.015,mat('ffffff'));ball((s*.42,-.15,.12),(.24,.15,.06),g,rot=(0,s*.2,s*.4));ball((s*.15,.75,.15),(.12,.2,.05),g,rot=(0,0,-s*.5));[tube([(s*.14,-.47,.91+k*.03),(s*.36,-.47,.92+k*.08)],.008,mat('5a6b8c')) for k in(-1,1)]
def drago():
    peluche('6cc46a','ffe9a8',ore=None,piedi='4fae58');v=mat('4fae58',.6);y=mat('ffc52e',.4);ball((0,-.36,.9),(.2,.16,.13),mat('8fdc86',.7));[ball((s*.07,-.51,.94),(.022,.015,.022),mat('2f5a2a')) for s in(-1,1)];bocca(.84,-.5)
    for s in(-1,1):cone((s*.17,.02,1.35),.06,0,.24,y,rot=(0,s*.25,0),bev=0,v=14);[ball((s*(.42+.13*k),.25,.72+.1*k),(.17,.03,.2-.04*k),mat('ff9a5c'),rot=(0,s*-.6,0)) for k in(0,1)]
    [cone((0,.05+.1*i,1.32-.06*i*i),.06,0,.16,y,rot=(-.3*i,0,0),bev=0,v=8) for i in range(3)];coda([(0,.25,.2),(.3,.5,.12),(.55,.45,.3)],.09,'6cc46a');cone((.6,.44,.38),.1,0,.18,y,rot=(0,.4,0),bev=0,v=8)
def topo():
    peluche('a8adb8','e6e8ee',ore=None,piedi='ffb3c0');[(ball((s*.3,.02,1.3),(.21,.07,.21),mat('a8adb8')),ball((s*.3,-.04,1.3),(.14,.04,.14),mat('ffb3c0'))) for s in(-1,1)];cone((0,-.38,.92),.13,.03,.18,mat('c4c8d2'),rot=(math.pi/2,0,0),bev=0);naso('ff7f8c',.92,-.49);coda([(0,.3,.2),(.3,.5,.15),(.5,.45,.45)],.025,'ffb3c0');[tube([(s*.08,-.44,.9+k*.03),(s*.34,-.44,.9+k*.09)],.008,mat('5a5f6b')) for s in(-1,1) for k in(-1,1)]
def capra():
    peluche('f4f1ea','ffffff',muso='ffffff',ore='giu',oc='d8d2c4',piedi='6b5a4a');naso('c98a8a');bocca(.86,-.435);cone((0,-.33,.72),.08,0,.22,mat('ffffff'),rot=(math.pi,0,0),bev=0,v=12);[tube([(s*.13,.0,1.25),(s*.2,.05,1.45),(s*.3,.18,1.52)],.045,mat('b39a7a')) for s in(-1,1)]
def dinosauro():
    peluche('5cb8a8','d9f5e0',ore=None,piedi='3f9a8c',testa=(.38,.38,.34));ball((0,-.36,.92),(.24,.2,.17),mat('7ccfc0',.7));[ball((s*.08,-.54,.98),(.02,.015,.02),mat('1f5a50')) for s in(-1,1)];tube([(-.14,-.5,.88),(0,-.56,.84),(.14,-.5,.88)],.013,mat('1f5a50'))
    [cone((0,y,z),.1,0,.2,mat('ff9a5c'),rot=(r,0,0),bev=0,v=8) for y,z,r in((-.05,1.37,0),(.17,1.3,-.5),(.32,1.08,-1),(.34,.75,-1.4),(.4,.45,-1.4))];coda([(0,.25,.25),(.1,.6,.15),(.3,.85,.25)],.13,'5cb8a8')
def farfalla():
    k=mat('4a3a5a',.6);ball((0,0,.75),(.1,.1,.36),k);ball((0,-.03,1.18),.19,k);[tube([(s*.06,-.05,1.33),(s*.12,-.08,1.52),(s*.22,-.08,1.58)],.018,k) for s in(-1,1)]
    for s in(-1,1):
        ball((s*.45,.05,1.08),(.4,.05,.38),mat('ff8fc0',.4),rot=(0,s*-.4,0));ball((s*.38,.05,.55),(.3,.05,.28),mat('b48cf0',.4),rot=(0,s*.4,0));ball((s*.5,0,1.12),(.18,.05,.17),mat('ffd34d'));ball((s*.4,0,.55),(.12,.05,.12),mat('ffffff'));ball((s*.07,-.2,1.2),(.04,.03,.055),mat('ffffff'));ball((s*.07,-.225,1.2),(.022,.015,.035),mat('1d100c'))
    tube([(-.05,-.2,1.1),(0,-.215,1.08),(.05,-.2,1.1)],.01,mat('ffffff'))
def polpo():
    v=mat('b06fd6',.45);ball((0,0,.85),(.42,.4,.45),v)
    for i in range(8):a=i*math.tau/8+.2;tube([(.25*math.cos(a),.25*math.sin(a),.55),(.45*math.cos(a),.45*math.sin(a),.2),(.62*math.cos(a),.62*math.sin(a),.06),(.74*math.cos(a+.25),.74*math.sin(a+.25),.14)],.085,v)
    occhi(-.38,.9,.15,.055);[ball((s*.26,-.34,.76),(.06,.03,.04),mat('ff9cc6')) for s in(-1,1)];tube([(-.07,-.4,.75),(0,-.415,.71),(.07,-.4,.75)],.014,mat('5a2a6b'))
OG2=dict(felce=felce,corallo=corallo,alga=alga,conchiglia=conchiglia,igloo=igloo,ghiaccio=ghiaccio,pianeta=pianeta,torre=torre,botte=botte,tenda=tenda,palloncini=palloncini,carota=carota,cavolo=cavolo,palazzo=palazzo,semaforo=semaforo,cono=cono,monte=monte,trottola=trottola,anguria=anguria,ananas=ananas,vulcano=vulcano,uovo=uovo,osso=osso,tulipano=tulipano,molla=molla,razzo=razzo,matita=matita)
AN2=dict(scimmia=scimmia,delfino=delfino,pesce=pesce,foca=foca,drago=drago,topo=topo,capra=capra,dinosauro=dinosauro,farfalla=farfalla,polpo=polpo)
TUTTI2={**TUTTI,**AN2}
# ---- dodici vestiti
def cappello(h,c,b=None,z=.98,r=.62):ball((0,.02,z),(r,r*.95,.05),mat(b or c,.7),h);ball((0,.04,z+.03),(.46,.44,.3),mat(c,.7),h)
def croce(p,x,y,z,k,c='e3263a',rot=(0,0,0)):box((x,y,z),(k,.03,k*.32),mat(c),p,rot=rot,bev=.01);box((x,y,z),(k*.32,.03,k),mat(c),p,rot=rot,bev=.01)
def s_ballerina(h,b):
    cone((0,0,.3),.2,.17,.5,mat('ffb8d6'),b);ball((0,0,.5),(.21,.17,.12),mat('ffb8d6'),b)
    for z,r,c in((.1,.6,'ffd9ea'),(.16,.54,'ffc4de'),(.21,.46,'ffaed2')):[ball((r*.7*math.cos(a),r*.7*math.sin(a),z),(r*.36,r*.26,.03),mat(c),b,rot=(0,.12,a)) for a in[i*math.tau/12 for i in range(12)]]
    ball((0,.12,1.2),(.24,.24,.2),mat('241611',.4),h);ring(.2,.05,1.1,mat('ff8fc0'),l=(0,.12),par=h);fiocco(h,'ff8fc0','ffffff')
def s_cuoca(h,b):
    abito(b,'ffffff',coll='e3263a');[ball((s*.07,-rad(z)-.01,z),.026,mat('34406b'),b) for s in(-1,1) for z in(.12,.24,.36)]
    w=mat('ffffff',.8);cone((0,.03,1.13),.42,.44,.3,w,h);[ball((.26*math.cos(a),.03+.26*math.sin(a),1.4),.23,w,h) for a in[i*math.tau/7 for i in range(7)]];ball((0,.03,1.5),.28,w,h);fiocco(h,'e3263a')
def s_dottoressa(h,b):
    abito(b,'f7fbff',bande=((.43,.07,'6fc4f0'),));box((0,-.42,.0),(.02,.02,.2),mat('b9d6ef'),b);tube([(-.13,-.12,.55),(-.12,-.27,.42),(0,-.33,.33),(.12,-.27,.42),(.13,-.12,.55)],.022,mat('34406b'),b);ball((0,-.36,.3),(.055,.03,.055),mat('b9c2cc',.2),b)
    cone((0,.0,1.08),.42,.36,.2,mat('ffffff'),h);croce(h,0,-.41,1.09,.17);fiocco(h,'6fc4f0','ffffff')
def s_pompiera(h,b):
    abito(b,'c8232c',bande=((-.02,.08,'ffe05c'),(.26,.07,'ffe05c')));r=mat('d8232f',.25);ball((0,.06,.97),(.68,.7,.05),r,h);ball((0,.04,1.02),(.5,.5,.34),r,h);[ball((0,.04+.34*math.sin(a),1.05+.33*math.cos(a)),(.05,.12,.06),mat('ffc52e',.3),h) for a in[-1.1+.37*i for i in range(7)]];star((0,-.46,1.08),.13,mat('ffc52e',.2),.03,par=h);fiocco(h,'ffc52e','d8232f')
def s_sirena(h,b):
    abito(b,'2fb8a8')
    for row,z in enumerate((-.02,.09,.2,.31)):
        n=13-row*2;[ball((rad(z)*math.cos((i+row*.5)*math.tau/n),rad(z)*math.sin((i+row*.5)*math.tau/n),z),(.085,.085,.06),mat('4fd6c4' if (i+row)%2 else '239a8d',.25),b) for i in range(n)]
    for x,c in((-.3,'ffb8c9'),(.3,'ffd9e0')):[ball((x+.06*math.sin(a),-.5,.98+.1*math.cos(a)),(.04,.05,.11),mat(c,.3),h,rot=(0,a,0)) for a in(-.8,-.4,0,.4,.8)]
    star((0,-.5,1.0),.13,mat('ffb35c'),.035,par=h);fiocco(h,'2fb8a8','ffb8c9')
def s_fata(h,b):
    abito(b,'c9f0b8','ffffff',.026,'7cc35a');ali(b,'e6d9ff',1.35);[ball((.52*math.cos(a),.02+.5*math.sin(a),1.0),(.09,.09,.07),mat(c),h) for a,c in[(i*math.tau/12,('ff8fc0','ffffff','ffd34d','b48cf0')[i%4]) for i in range(12)]];fiocco(h,'7cc35a','ffffff')
def s_strega(h,b):
    abito(b,'5a3a8c','ffc52e',.028,None,((-.05,.07,'ff8a2b'),));p=mat('4a2f7a',.8);ball((0,.02,.99),(.8,.76,.05),p,h);cone((0,.04,1.3),.46,.2,.62,p,h);cone((.07,.05,1.72),.2,.04,.36,p,h,rot=(0,.4,0));cone((0,.04,1.06),.475,.445,.11,mat('ff8a2b'),h,bev=0);box((0,-.43,1.06),(.14,.04,.13),mat('ffc52e',.2),h,bev=.02);fiocco(h,'ff8a2b')
def s_panda(h,b):
    w=mat('ffffff',.8);k=mat('2b2b35',.8);abito(b,'ffffff',bande=((.38,.18,'2b2b35'),));ball((0,-.3,.12),(.2,.15,.18),w,b);[ball((s*.4,.02,1.07),(.19,.12,.19),k,h) for s in(-1,1)];ring(.61,.045,.8,w,l=(0,.04),rot=(.15,0,0),par=h);fiocco(h,'58c46a','2b2b35')
def s_dino(h,b):
    abito(b,'58b86a','d9f5c0',.045,None,(),(7,6,0));o=mat('ff9a3c');[cone((0,.05+.62*math.sin(a),.55+.62*math.cos(a)),.12,0,.24,o,h,rot=(-a,0,0),bev=0,v=8) for a in(-.35,.05,.45,.85,1.25,1.65)];tube([(0,.3,.05),(0,.6,-.1),(.1,.85,-.05)],.11,mat('58b86a'),b);ring(.62,.05,.82,mat('58b86a'),l=(0,.04),rot=(.15,0,0),par=h)
def s_esploratrice(h,b):
    abito(b,'c9a66b',coll='a8854c',bande=((.22,.07,'6b4a2f'),));box((0,-.38,.22),(.11,.04,.1),mat('ffc52e',.2),b,bev=.01);box((0,.33,.32),(.42,.24,.46),mat('7a9a4a'),b,bev=.07);cone((0,.33,.6),.12,.12,.5,mat('d86f4a'),b,rot=(0,math.pi/2,0));cappello(h,'d9bd85','c9a66b',.97,.76);ring(.46,.035,1.02,mat('6b4a2f'),l=(0,.04),par=h);fiocco(h,'d86f4a')
def s_calciatrice(h,b):
    abito(b,'2f7fd6',bande=((-.05,.1,'ffffff'),));w=mat('ffffff');t=.3;box((-.03,-rad(.24)-.012,.32),(.17,.02,.045),w,b,rot=(-t,0,0),bev=.005);box((.02,-rad(.2)-.02,.22),(.045,.02,.2),w,b,rot=(-t,0,.0),bev=.005);ring(.62,.05,.78,w,l=(0,.04),rot=(.18,0,0),par=h);ball((.48,-.3,-.02),.15,w,b);[ball((.48+.14*math.cos(a)*math.sin(e),-.3+.14*math.sin(a)*math.sin(e),-.02+.14*math.cos(e)),.045,mat('2b2b35'),b) for a,e in((-1.6,1.3),(-.5,.9),(-2.8,1),(.5,1.8),(-1.2,2.2))];fiocco(h,'2f7fd6','ffffff')
def s_stella(h,b):
    abito(b,'2b2b45');[star(((rad(z)+.01)*math.cos(a),(rad(z)+.01)*math.sin(a),z),.075,mat(c,.2,.2),.012,rot=(0,0,a+math.pi/2),par=b) for a,z,c in[(-1.57+i*.9,(.05,.24)[i%2],('ffc52e','ff5fa2','6fc4f0')[i%3]) for i in range(7)]]
    for x in(-.2,.2):star((x,-.56,.52),.2,mat('ff5fa2',.2),.02,par=h);ball((x,-.585,.52),(.09,.02,.09),mat('2b2b45',.05),h)
    tube([(-.05,-.57,.53),(.05,-.57,.53)],.015,mat('ff5fa2'),h);fiocco(h,'ffc52e','ff5fa2');star((.3,-.35,1.02),.17,mat('ffc52e',.2,.2),.04,rot=(-.3,.2,0),par=h)
SK2=dict(ballerina=(s_ballerina,'ffb8d6','ff8fc0'),cuoca=(s_cuoca,'ffffff','34406b'),dottoressa=(s_dottoressa,'f7fbff','6fc4f0'),pompiera=(s_pompiera,'c8232c','2b2b35'),sirena=(s_sirena,'4fd6c4','ffb8c9'),fata=(s_fata,'c9f0b8','7cc35a'),strega=(s_strega,'5a3a8c','ff8a2b'),panda=(s_panda,'2b2b35','2b2b35'),dino=(s_dino,'58b86a','ff9a3c'),esploratrice=(s_esploratrice,'c9a66b','6b4a2f'),calciatrice=(s_calciatrice,'2f7fd6','ffffff'),stella_=(s_stella,'2b2b45','ff5fa2'))
IC2=[('m10',felce,.6,2.0),('m11',corallo,.8,1.9),('m12',igloo,.55,3.0),('m13',razzo,.78,1.8),('m14',torre,2.2,4.8),('m15',tenda,1.5,3.6),('m16',carota,.7,1.6),('m17',palazzo,1.7,3.9),('m18',monte,1.6,4.0),('m19',trottola,.6,1.4),('m20',ananas,.95,2.1),('m21',vulcano,2.0,4.8),('m22',tulipano,1.05,2.3),('m23',palloncini,1.5,3.2)]
if __name__=='__main__':
    from PIL import Image
    D='/home/claude/gioco/';p=D+'pr/i.png';C=128
    def rnd_(W,i,c,n=10,q=16):bpy.context.scene.cycles.samples=q;bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True);W.paste(Image.open(p),(i%n*c,i//n*c))
    A=Image.new('RGBA',(1400,420));A.paste(Image.open(D+'web4/animali.webp').convert('RGBA').crop((0,0,1400,280)),(0,0))
    for i,(k,fn) in enumerate(AN2.items()):h={'polpo':1.75,'foca':1.6,'pesce':1.4,'farfalla':1.9,'delfino':1.5,'capra':1.8,'topo':1.7,'drago':1.8,'dinosauro':1.7}.get(k,1.65);reset();cam({'polpo':.62,'pesce':.6,'farfalla':.95}.get(k,h*.45),h,140);fn();rnd_(A,20+i,140)
    A.save(D+'web4/animali.webp',quality=86)
    W=Image.new('RGBA',(1280,7*C));old=Image.open(D+'web4/icone.webp').convert('RGBA')
    cell=lambda i:old.crop((i%10*C,i//10*C,i%10*C+C,i//10*C+C))
    if old.height==4*C:
        for i in range(27):W.paste(cell(i),(i%10*C,i//10*C))
        for i in range(12):j=41+i;W.paste(cell(27+i),(j%10*C,j//10*C))
    else:
        W.paste(old,(0,0))
    for i,(k,fn,z,h) in enumerate(IC2):reset();cam(z,h,C);fn();rnd_(W,27+i,C)
    H=('Foglia','Picciolo','Fiocco','Nastro','Nodo','Vestito','Busto','Colletto','Semino');b=lambda o:o.name.split('.')[0]
    for j,k in enumerate(SK2):
        s=sara(True);cam(1.42,2.62,C)
        for o in s['allv']:o.hide_render=not(o in s['g']['normale'] and b(o) not in H)
        SK2[k][0](s['head'],s['body'])
        for L in s['L'].values():
            for o in L.children:
                if b(o)=='Manica':o.data.materials[0]=mat(SK2[k][1])
                if b(o)=='Scarpetta':o.data.materials[0]=mat(SK2[k][2],.25)
        s['root'].rotation_euler=(0,0,.35);rnd_(W,53+j,C)
    W.save(D+'web4/icone.webp',quality=86)
    O=Image.new('RGBA',(1400,280))
    for i,(k,fn) in enumerate([x for x in OG2.items() if x[0] not in('razzo','matita','felce','corallo','igloo','torre','tenda','carota','palazzo','monte','trottola','ananas','vulcano','tulipano','palloncini')]):reset();h={'alga':2.4,'pianeta':3,'semaforo':3}.get(k,1.5);cam(h*.42,h,140);fn();rnd_(O,i,140,10,8)
    B=Image.new('RGB',(1400,1600),'#9fd6ea');B.paste(W,(0,0),W);B.paste(A.crop((0,280,1400,420)),(0,900),A.crop((0,280,1400,420)));B.paste(O,(0,1050),O);B.crop((0,0,1400,1340)).save(D+'t.png')
