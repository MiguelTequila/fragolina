from cose import *
from cose import P as VECCHI
def star(l,r,m,d=.1,rot=(0,0,0),par=None):
    # stella a 5 punte morbida
    v=[];n=10
    for y in(-d,d):
        for i in range(n):
            t=math.pi/2+i*math.pi/5;q=r if i%2==0 else r*.52;v.append((q*math.cos(t),y,q*math.sin(t)))
    f=[tuple(range(n-1,-1,-1))[::-1],tuple(range(n,2*n))[::-1]]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    me=bpy.data.meshes.new('Stella');me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new('Stella',me);bpy.context.scene.collection.objects.link(o);o.location=l;o.rotation_euler=rot;me.materials.append(m)
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    for p in me.polygons:p.use_smooth=True
    b=o.modifiers.new('b','BEVEL');b.width=min(.06,d*.8);b.segments=2
    if par:o.parent=par
    return o
def ring(R1,r,z,m,l=(0,0),rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_torus_add(major_segments=30,minor_segments=10,major_radius=R1,minor_radius=r,location=(l[0],l[1],z),rotation=rot);return fin(bpy.context.object,m,par,'Anello')
def palma():
    t=mat('b07a48',.8)
    for i in range(8):cone((.05*i*i*.12,0,.2+i*.36),.19-.008*i,.15-.008*i,.42,t,v=16,bev=.02)
    for i in range(8):
        a=i*math.tau/8
        for k,(d,h,w) in enumerate(((.35,.1,.32),(.8,.08,.38),(1.22,-.16,.3))):ball((.3+d*math.cos(a),d*math.sin(a),3.02+h),(w*1.05,.17-.03*k,.06),mat('3fa64a'),rot=(0,(-.25,.2,.8)[k],a))
    for x,y in((.18,-.2),(.42,-.15),(.3,.18)):ball((x,y,2.82),.15,mat('6b3f1f'))
def ombrellone():
    cone((0,0,1.1),.05,.05,2.2,mat('fff3df'),v=12,bev=0)
    o=ball((0,0,1.85),(1.15,1.15,.62),mat('ffffff'));bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.05],context='VERTS');bm.to_mesh(o.data);bm.free()
    o.data.materials.append(mat('ff5a4e'))
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*8)%2
    ball((0,0,2.5),.08,mat('ffc52e'))
def castello():
    s=mat('ecc27a',.95);box((0,0,.25),(1.0,.75,.5),s)
    for x in(-.42,.42):cone((x,0,.42),.24,.2,.84,s);cone((x,0,.92),.23,.0,.28,mat('e0ac5c',.95),bev=0)
    cone((0,0,.62),.2,.17,.5,s);cone((0,-.38,.16),.13,.13,.06,mat('a87838'),rot=(math.pi/2,0,0),bev=0);cone((0,0,1.02),.015,.015,.4,mat('ffffff'),bev=0);box((.12,0,1.14),(.22,.02,.14),mat('ff5a4e'),bev=0)
def granchio():
    r=mat('ff6a3d',.35);ball((0,0,.36),(.48,.34,.27),r)
    for s in(-1,1):
        for k in range(3):tube([(s*.35,.1-.13*k,.3),(s*.6,.1-.16*k,.36),(s*.68,.1-.2*k,.05)],.04,r)
        tube([(s*.35,-.2,.42),(s*.58,-.34,.5)],.06,r);ball((s*.62,-.36,.62),(.17,.11,.19),r);ball((s*.16,-.18,.66),.09,mat('ffffff'));ball((s*.16,-.26,.67),.045,mat('1d100c'))
    tube([(-.12,-.33,.36),(0,-.36,.31),(.12,-.33,.36)],.018,mat('7a2412'))
def pallone():
    o=ball((0,0,.5),.5,mat('ffffff',.3));cs=['ffffff','ff5a4e','ffc52e','2f9ce0','ffffff','38b3a4']
    for c in cs[1:]:o.data.materials.append(mat(c,.3))
    for p in o.data.polygons:p.material_index=int((math.atan2(p.center.y,p.center.x)+math.pi)/math.tau*6)%6
    o.rotation_euler=(.6,.35,0)
def covone():
    y=mat('e3b23c',.95);cone((0,0,.5),.5,.5,.95,y,rot=(0,math.pi/2,0),bev=.08)
    for x in(-.485,.485):
        for r in(.12,.25,.37):ring(r,.025,.5,mat('b98722',.95),l=(x,0),rot=(0,math.pi/2,0))
    for x in(-.25,.25):ring(.505,.025,.5,mat('c8492f'),l=(x,0),rot=(0,math.pi/2,0))
def zucca():
    for i in range(8):a=i*math.tau/8;ball((.25*math.cos(a),.25*math.sin(a),.42),(.3,.3,.41),mat('f0842c',.45))
    tube([(0,0,.75),(0,0,.95),(.1,0,1.05)],.06,mat('5a8a35'))
def mucca():
    w=mat('ffffff',.7);b=mat('4a3434',.7);ball((0,.15,.8),(.5,.75,.45),w);ball((0,-.75,1.15),(.32,.3,.32),w);ball((0,-.98,1.05),(.24,.16,.17),mat('ffb3b0'))
    for l,s in(((.35,.3,.95),(.2,.3,.25)),((-.38,0,.85),(.17,.25,.22)),((.2,-.82,1.3),(.15,.18,.17))):ball(l,s,b)
    for x in(-.27,.27):
        cone((x,.6,.22),.11,.1,.45,w);cone((x,-.3,.22),.11,.1,.45,w);cone((x,.6,.05),.12,.12,.1,b);cone((x,-.3,.05),.12,.12,.1,b);ball((x*1.4,-.72,1.25),(.16,.06,.09),w,rot=(0,x,0));ball((x*.5,-1.02,1.22),(.045,.03,.06),mat('1d100c'));ball((x*.35,-1.13,1.07),.025,mat('b0605c'));cone((x*.6,-.7,1.5),.05,.0,.18,mat('f0d8a8'),bev=0)
def leccalecca(c='ff5fa2',d='ffffff'):
    cone((0,0,.95),.06,.06,1.9,mat('ffffff'),v=12,bev=0);o=ball((0,0,2.2),(.62,.17,.62),mat(c,.2))
    pts=[((.05+.5*t)*math.cos(t*13),-.165*math.sqrt(max(0,1-(.05+.5*t)**2/.4)),2.2+(.05+.5*t)*math.sin(t*13)) for t in[i/36 for i in range(37)]];tube(pts,.05,mat(d,.2))
def bastoncino():
    pts=[(0,0,z) for z in(0,.5,1.0,1.5)]+[(.32+.32*math.cos(math.pi*(1-i/7)),0,1.75+.32*math.sin(math.pi*(1-i/7))) for i in range(8)]+[(.64,0,1.55)]
    tube(pts,.12,mat('ffffff',.25))
    for z in(.18,.5,.82,1.14,1.46):ring(.105,.05,z,mat('e3263a',.25),rot=(.45,0,0))
    for i in(2,4,6):a=math.pi*(1-i/7);ring(.105,.05,1.78+.32*math.sin(a),mat('e3263a',.25),l=(.32+.32*math.cos(a),0),rot=(0,math.pi/2-a+.0+math.pi/2,0))
def cupcake():
    cone((0,0,.25),.3,.42,.5,mat('5fc4d8'));ball((0,0,.6),(.47,.47,.2),mat('ff9ccb',.4));ball((0,0,.78),(.34,.34,.17),mat('ffb4d8',.4));ball((0,0,.93),(.2,.2,.14),mat('ffcbe4',.4));ball((0,0,1.08),.1,mat('e3263a',.2))
    for i in range(12):a=i*2.4;ball((.4*math.cos(a),.4*math.sin(a),.7),(.03,.03,.05),mat(('ffc52e','ffffff','38b3a4')[i%3]))
def ciambella():
    ring(.36,.2,.56,mat('dca25a'),rot=(math.pi/2,0,0));ring(.36,.19,.57,mat('ff7fb5',.25),l=(0,-.045),rot=(math.pi/2,0,0))
    for i in range(16):a=i*2.4;r=.36+.08*math.sin(i*3);ball((r*math.cos(a),-.235,.57+r*math.sin(a)),(.045,.02,.02),mat(('ffffff','ffc52e','5fc4d8')[i%3]),rot=(0,i,0))
def caramella():
    ball((0,0,.42),(.4,.36,.4),mat('8f5bd6',.2));[ring(.37,.035,.42,mat('ffffff',.2),l=(x,0),rot=(0,math.pi/2,0)) for x in(-.1,.1)]
    for s in(-1,1):cone((s*.55,0,.42),.05,.28,.34,mat('b48cf0',.3),rot=(0,s*math.pi/2,0),v=14,bev=.02)
def cactus():
    g=mat('4f9f52',.7);cone((0,0,.7),.27,.25,1.4,g,bev=.02,v=20);ball((0,0,1.4),.25,g)
    for s,z in((-1,.65),(1,.9)):tube([(0,0,z),(s*.5,0,z),(s*.55,0,z+.1),(s*.55,0,z+.5)],.13,g)
    ball((0,-.05,1.68),(.14,.14,.09),mat('ff7fb5'));[ball((.27*math.sin(a),-.27*math.cos(a),z),(.02,.03,.02),mat('ffffff')) for z in(.3,.6,.9,1.2) for a in(-.7,0,.7)]
def cristallo(c='7fd8ff',d='b89cff'):
    for x,y,h,r,t,k in((0,0,1.5,.26,0,c),(-.33,.05,.95,.2,-.35,d),(.32,-.05,1.05,.2,.32,d),(.1,-.25,.6,.14,.1,c)):
        m=mat(k,.12,.12);cone((x+math.sin(t)*h*.33,y,h*.33),r,r*1.05,h*.66,m,rot=(0,t,0),v=6,bev=.02);cone((x+math.sin(t)*h*.78,y,h*.78*math.cos(t)+h*.0),r*1.05,0,h*.3,m,rot=(0,t,0),v=6,bev=0)
def nuvola():
    w=mat('ffffff',.9)
    for l,s in(((0,0,.38),.4),((-.42,.02,.28),.29),((.44,0,.3),.31),((.15,-.12,.62),.27)):ball(l,s,w)
    for x in(-.12,.12):ball((x,-.39,.44),(.035,.02,.055),mat('1d100c'));
    tube([(-.06,-.4,.34),(0,-.41,.31),(.06,-.4,.34)],.013,mat('1d100c'))
def stella():
    star((0,0,.55),.55,mat('ffc52e',.3),.14)
    for x in(-.12,.12):ball((x,-.17,.6),(.035,.02,.06),mat('1d100c'))
    tube([(-.07,-.17,.47),(0,-.18,.43),(.07,-.17,.47)],.015,mat('1d100c'))
def arcobaleno():
    for i,c in enumerate(('ff4f5e','ff9a3c','ffd94a','58c46a','4aa8f0','9a6be0')):
        r=4.6-.24*i;tube([(r*math.cos(math.pi*k/22),0,r*math.sin(math.pi*k/22)) for k in range(23)],.135,mat(c,.4))
    for s in(-1,1):
        for d,q in((-.5,.55),(0,.7),(.55,.55)):ball((s*4+d,-.05,.3),q,mat('ffffff',.9))
def pallaneve():ball((0,0,.5),.5,mat('f4faff',.7));[ball((.44*math.sin(i*2.1)*math.cos(i),.44*math.sin(i*2.1)*math.sin(i),.5+.44*math.cos(i*2.1)),.1,mat('dbe9fb',.7)) for i in range(9)]
def sassone():ball((0,0,.5),.5,mat('b5835a',.95));[ball((.42*math.sin(i*2.1)*math.cos(i),.42*math.sin(i*2.1)*math.sin(i),.5+.42*math.cos(i*2.1)),(.17,.17,.15),mat('996a44',.95)) for i in range(10)]
def luna():ball((0,0,.5),.5,mat('fff0b0',.8,.25));[ball((.46*math.sin(i*1.9)*math.cos(i),.46*math.sin(i*1.9)*math.sin(i),.5+.46*math.cos(i*1.9)),.1,mat('e6cf7c',.9)) for i in range(9)]
N=dict(palma=palma,ombrellone=ombrellone,castello=castello,granchio=granchio,pallone=pallone,covone=covone,zucca=zucca,mucca=mucca,leccalecca=leccalecca,bastoncino=bastoncino,cupcake=cupcake,ciambella=ciambella,caramella=caramella,cactus=cactus,cristallo=cristallo,nuvola=nuvola,stella=stella,arcobaleno=arcobaleno,pallaneve=pallaneve,sassone=sassone,luna=luna)
# ---- vestiti: ogni funzione aggiunge pezzi a testa (cappello) e corpo
def rad(z):return .46-(z+.1)/.68*.29
def abito(b,col,dot=None,ds=.022,coll=None,bande=(),n=(11,9,7)):
    cone((0,0,.24),.46,.17,.68,mat(col),b,'V',bev=.05);ball((0,0,.5),(.21,.17,.12),mat(col),b)
    for z,h,c in bande:cone((0,0,z),rad(z-h/2)+.012,rad(z+h/2)+.012,h,mat(c),b,bev=0)
    if dot:
        for row,z in enumerate((.05,.21,.37)):
            for i in range(n[row]):t=(i+row*.5)*math.tau/n[row];r=rad(z)+.005;ball((r*math.cos(t),r*math.sin(t),z),(ds,ds,ds*1.3),mat(dot),b)
    if coll:
        for i in range(6):t=i*math.pi/3;ball((.13*math.cos(t),.13*math.sin(t),.57),(.12,.06,.03),mat(coll),b,rot=(0,math.radians(25),t))
def fiocco(h,c,n='ffc52e'):
    for x in(-.19,.19):ball((x,.63,.62),(.2,.07,.14),mat(c),h,rot=(0,math.radians(x*100),0));ball((x*.47,.61,.38),(.07,.05,.17),mat(c),h,rot=(0,math.radians(-x*100),0))
    ball((0,.67,.6),.085,mat(n,.25),h)
def antenne(h,c):
    for s in(-1,1):tube([(s*.14,-.05,1.1),(s*.18,-.08,1.3),(s*.3,-.12,1.42)],.025,mat('2a1c18'),h);ball((s*.31,-.12,1.44),.075,mat(c,.3),h)
def ali(b,c,k=1):
    for x in(-1,1):ball((x*.36,.3,.42),(.32*k,.03,.17),mat(c,.2,.2),b,rot=(0,math.radians(-35*x),math.radians(18*x)));ball((x*.34,.3,.2),(.23*k,.03,.13),mat(c,.2,.2),b,rot=(0,math.radians(10*x),math.radians(18*x)))
def corona(h,gem):
    g=mat('ffc52e',.25);ring(.4,.05,1.0,g,par=h)
    for i in range(9):t=i*math.tau/9;cone((.4*math.cos(t),.4*math.sin(t),1.11),.08,0,.24,g,h,bev=0,v=12);ball((.4*math.cos(t),.4*math.sin(t),1.24),.045,mat(gem[i%len(gem)],.2),h)
def orecchie(h,c,i):
    for s in(-1,1):cone((s*.32,.02,1.1),.17,.0,.34,mat(c),h,rot=(0,s*.32,0),bev=0,v=20);cone((s*.32,-.06,1.09),.1,0,.24,mat(i),h,rot=(.1,s*.32,0),bev=0,v=16)
def s_ape(h,b):abito(b,'ffc83a',bande=((.02,.12,'33241f'),(.24,.1,'33241f'),(.43,.08,'33241f')));antenne(h,'ffc83a');ali(b,'eaf6ff');fiocco(h,'33241f','ffc83a')
def s_mirtillo(h,b):
    abito(b,'4a6fdc','ffffff',.026,'2c4699');fiocco(h,'4a6fdc','ffffff')
    for i in range(6):t=i*math.pi/3;cone((.16*math.cos(t),.05+.16*math.sin(t),1.2),.09,0,.2,mat('2c4699'),h,rot=(-.5*math.sin(t),.5*math.cos(t),0),bev=0,v=10)
def s_coccinella(h,b):
    abito(b,'e02f2f','2a1c1c',.06,'2a1c1c',n=(8,7,0));antenne(h,'2a1c1c');fiocco(h,'2a1c1c','e02f2f')
    for s in(-1,1):ball((s*.17,.3,.28),(.2,.13,.36),mat('e02f2f',.25),b,rot=(0,s*-.2,0));ball((s*.2,.42,.38),.055,mat('2a1c1c'),b);ball((s*.2,.42,.16),.05,mat('2a1c1c'),b)
def s_anguria(h,b):
    abito(b,'ff5d6c','3a1a1a',.022,None,((-.03,.13,'2f9a48'),(.06,.05,'e8f7d0')),(0,9,7));fiocco(h,'2f9a48','ff5d6c')
    ball((0,.02,1.2),(.36,.09,.25),mat('ff5d6c'),h);tube([(-.36,.02,1.22),(-.28,.02,1.04),(0,.02,.95),(.28,.02,1.04),(.36,.02,1.22)],.06,mat('2f9a48'),h);[ball((x,-.07,z),(.025,.015,.04),mat('3a1a1a'),h) for x,z in((-.18,1.24),(0,1.32),(.18,1.24),(0,1.14))]
def s_pirata(h,b):
    abito(b,'f7f1e6',bande=((.0,.1,'d23b3b'),(.18,.09,'d23b3b'),(.36,.08,'d23b3b')));ring(.33,.045,.28,mat('3b2a22'),par=b);box((0,-.35,.28),(.13,.05,.11),mat('ffc52e',.2),b,bev=.02)
    k=mat('2b2b3d',.6);ball((0,.02,.98),(.74,.52,.1),k,h);ball((0,.02,1.08),(.46,.42,.26),k,h);ball((0,-.36,1.12),(.52,.09,.25),k,h);star((0,-.47,1.13),.15,mat('ffc52e',.2),.03,par=h);fiocco(h,'d23b3b')
def s_gattina(h,b):
    abito(b,'9aa3b8','ffffff',.03,'ffb3c4');orecchie(h,'6c7488','ffb3c4');fiocco(h,'ffb3c4','ffffff');tube([(0,.3,.05),(0,.62,.0),(.08,.8,.3),(.0,.78,.62)],.06,mat('6c7488'),b);ball((.0,.78,.64),.08,mat('ffffff'),b)
def s_natale(h,b):
    w=mat('ffffff',.9);abito(b,'d8232f',bande=((-.04,.13,'ffffff'),));ring(.17,.07,.56,w,par=b);[ball((0,-rad(z)-.01,z),.035,w,b) for z in(.15,.28,.41)]
    r=mat('d8232f',.7);ring(.5,.1,.92,w,par=h);cone((0,.03,1.2),.5,.2,.55,r,h);cone((.1,.03,1.55),.2,.06,.36,r,h,rot=(0,.5,0));ball((.24,.03,1.72),.12,w,h);fiocco(h,'2f8a45')
def s_unicorno(h,b):
    abito(b,'f6effc','c9a2f2',.03,'ffb8dc');orecchie(h,'ffffff','ffb8dc');cone((0,-.32,1.25),.1,0,.5,mat('ffc52e',.2),h,rot=(.45,0,0),bev=0,v=16)
    cs=('ff7f9f','ffb35c','ffe05c','6fd08a','6fb8f5','b48cf0')
    for i,c in enumerate(cs):a=.35+i*.36;ball((0,.05+.64*math.sin(a),.55+.64*math.cos(a)),(.17,.15,.17),mat(c),h)
    for i,c in enumerate(cs):x=(i-2.5)*.045;tube([(x,.3,.12),(x,.55,.1),(x*1.8,.68,-.15),(x*1.5,.62,-.32)],.04,mat(c),b)
def s_super(h,b):
    abito(b,'17a5a0',bande=((-.04,.1,'ffc83a'),(.3,.07,'ffc83a')));star((0,-.27,.45),.12,mat('ffc83a',.2),.03,rot=(-.35,0,0),par=b);ring(.6,.05,.76,mat('ffc83a',.3),l=(0,.04),rot=(.18,0,0),par=h);star((0,-.6,.88),.14,mat('ff5a4e',.2),.035,par=h)
    ball((0,.36,.12),(.44,.06,.52),mat('ff5a4e',.5),b,rot=(.22,0,0));ball((0,.2,.55),(.26,.12,.08),mat('ff5a4e',.5),b)
def s_astronauta(h,b):
    abito(b,'f4f6fa',bande=((-.03,.08,'ff7a3c'),(.3,.08,'5a6b8c')));box((0,-.33,.2),(.2,.08,.15),mat('5a6b8c'),b,rot=(-.4,0,0),bev=.02);[ball((x,-.385,.21),.024,mat(c,.3,.3),b) for x,c in((-.05,'ff5a4e'),(.0,'ffd94a'),(.05,'58c46a'))]
    box((0,.34,.32),(.42,.24,.5),mat('d5dbe6'),b,bev=.08);[cone((x,.36,.02),.09,.06,.14,mat('5a6b8c'),b) for x in(-.12,.12)]
    for s in(-1,1):cone((s*.62,.02,.52),.2,.17,.14,mat('f4f6fa'),h,rot=(0,s*math.pi/2,0));cone((s*.69,.02,.52),.11,.11,.05,mat('ff7a3c'),h,rot=(0,s*math.pi/2,0),bev=0)
    tube([(.62*math.cos(math.pi*k/10),.02,.55+.66*math.sin(math.pi*k/10)) for k in range(11)],.05,mat('f4f6fa'),h);tube([(.62,.02,.7),(.72,.02,1.1)],.02,mat('5a6b8c'),h);ball((.72,.02,1.14),.06,mat('ff5a4e',.2,.3),h)
def s_regina(h,b):
    abito(b,'9a6be0',bande=((-.05,.1,'ff4f5e'),(.05,.1,'ff9a3c'),(.15,.1,'ffd94a'),(.25,.1,'58c46a'),(.35,.1,'4aa8f0')),coll='ffffff');corona(h,('ff4f5e','4aa8f0','58c46a'));ali(b,'fff3c4',1.25);fiocco(h,'ff9a3c')
SK=dict(ape=(s_ape,'ffc83a','33241f'),mirtillo=(s_mirtillo,'4a6fdc','2c4699'),coccinella=(s_coccinella,'e02f2f','2a1c1c'),anguria=(s_anguria,'ff5d6c','2f9a48'),pirata=(s_pirata,'f7f1e6','3b2a22'),gattina=(s_gattina,'9aa3b8','ffb3c4'),natale=(s_natale,'d8232f','2a2a2a'),unicorno=(s_unicorno,'f6effc','c9a2f2'),super=(s_super,'17a5a0','ffc83a'),astronauta=(s_astronauta,'f4f6fa','ff7a3c'),regina=(s_regina,'9a6be0','ffc52e'))
