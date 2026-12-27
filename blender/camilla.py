from mondi2 import *
SK_='d79a6e';HR='2a1813';TOP='dcf2ec';JE='222d4a';PK='ff9cc4';BO='a5835f';SO='6a5745'
def arco(x,y,z,w,d,r,m,h,n):return tube([(x-w,y+.02,z),(x-w*.4,y-.02,z+d),(x+w*.4,y-.02,z+d),(x+w,y+.02,z)],r,m,h,n)
def camilla(f='normale'):
    """Camilla: capelli lisci corti con la frangetta rada, canottiera chiara col disegno rosa, jeans a pallini, stivaletti, braccialetto"""
    reset();cam(1.18,3.0,300);sk=mat(SK_,.6);hr=mat(HR,.38);ey=mat('1d100c',.15);wh=mat('ffffff',.3);mt=mat('9a4238',.6);gold=mat('ffc52e',.25)
    form=f if f in('buona','monella') else 'normale'
    root=empty('CAM',(0,0,0));body=empty('Corpo',(0,0,.5),root);h=empty('Testa',(0,0,.55),body)
    # testa tonda con le guanciotte
    v=ball((0,0,.5),(.57,.53,.52),sk,h)
    for q in v.data.vertices:
        c=q.co;k=math.exp(-((c.z+.42)/.38)**2);c.x*=1+.17*k;c.y*=1+(.1*k if c.y<0 else 0)
        if c.z<-.6:c.z=-.6+(c.z+.6)*.75
    cone((0,0,.02),.12,.12,.16,sk,h,bev=0)
    for s in(-1,1):ball((s*.565,.0,.43),(.07,.08,.11),sk,h);ball((s*.6,-.03,.34),.026,gold,h)
    c=ball((0,.06,.56),(.63,.6,.59),hr,h);bm=bmesh.new();bm.from_mesh(c.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.y<-.1 and v.co.z<.36) or v.co.z<-.55],context='VERTS');bm.to_mesh(c.data);bm.free();c.modifiers.new('s','SOLIDIFY').thickness=.055
    ball((0,.32,.27),(.5,.25,.42),hr,h)
    # frangetta liscia, a ciocche sottili e con lo spazio in mezzo
    for x,z,l,t in((-.43,.7,.24,.3),(-.31,.73,.23,.2),(-.2,.76,.2,.1),(-.1,.78,.15,-.1),(.07,.78,.16,.12),(.17,.76,.21,-.06),(.28,.74,.23,-.18),(.4,.71,.24,-.3)):ball((x,-.47+abs(x)**1.6*.62,z+.05),(.068,.06,l+.06),hr,h,rot=(-.2,t,0))
    for s in(-1,1):
        for x,y,z,l in((.55,-.16,.42,.36),(.585,-.04,.4,.38),(.56,.1,.36,.34)):ball((s*x,y,z),(.07,.1,l),hr,h,rot=(0,s*-.1,0))
    for s in(-1,1):ball((s*.5,-.17,.62),(.085,.2,.33),hr,h,rot=(.0,s*-.12,0))
    [ball(p,(.03,.03,.1),hr,h,rot=r) for p,r in(((-.08,-.05,1.16),(.4,-.7,0)),((.1,.02,1.16),(.2,.6,0)))]
    if form=='monella':[ball((x,y,1.1-abs(x)*.3),(.05,.05,.17),hr,h,rot=(-a,b,0)) for x,y,a,b in((-.14,.1,.3,-.7),(.1,.2,.8,.4),(0,-.12,-.6,.1),(-.32,.22,.7,-1.05),(.33,.1,.2,1.1))]
    ball((0,-.56,.385),(.058,.05,.04),mat('c78660'),h);[ball((s*.36,-.45,.31),(.1,.04,.065),mat('ee8d78',.8),h,rot=(0,0,s*.65)) for s in(-1,1)]
    if f in('normale','monella','ops'):
        for s in(-1,1):x=s*.215;ball((x,-.485,.49),(.098,.055,.128),ey,h,rot=(0,0,s*.36));ball((x+.032,-.54,.54),.034,wh,h);ball((x-.034,-.535,.445),.016,wh,h)
    else:[arco(s*.215,-.515,.465,.105,.1,.023,ey,h,'o') for s in(-1,1)]
    if f=='monella':
        for s in(-1,1):tube([(s*.09,-.55,.62),(s*.2,-.545,.69),(s*.33,-.48,.75)],.027,hr,h)
        tube([(-.13,-.53,.2),(-.04,-.565,.19),(.07,-.56,.21),(.15,-.53,.27)],.022,mt,h)
    else:
        for s in(-1,1):tube([(s*.215-.1,-.505,.665),(s*.215,-.53,.69),(s*.215+.1,-.505,.665)],.016,hr,h)
    if f=='normale':tube([(-.08,-.545,.225),(-.03,-.565,.24),(.03,-.565,.24),(.08,-.545,.225)],.02,mt,h);tube([(-.05,-.55,.2),(0,-.565,.19),(.05,-.55,.2)],.018,mat('c96f62'),h)
    if f=='buona':tube([(-.12,-.52,.25),(-.06,-.56,.18),(.06,-.56,.18),(.12,-.52,.25)],.021,mt,h)
    if f=='felice':ball((0,-.5,.21),(.12,.055,.085),mt,h);ball((0,-.55,.175),(.07,.025,.04),mat('f08a86'),h);[box((x,-.553,.262),(.045,.015,.035),wh,h,bev=.008) for x in(-.025,.025)]
    if f=='ops':ball((0,-.535,.2),(.06,.04,.08),mt,h)
    if form=='buona':
        for i in range(7):
            t=math.radians(200+i*140/6);z=1.0+.12*math.sin(math.pi*i/6);p=(.43*math.cos(t),.06+.43*math.sin(t));cone((*p,z+.05),.075,0,.26,gold,h,bev=0,v=14);ball((*p,z+.2),.04,mat('58c9b0',.2),h)
    # canottiera col disegno rosa, jeans
    top=mat({'normale':TOP,'buona':'ffd9ea','monella':'5a4a66'}[form],.75);je=mat(JE,.85)
    cone((0,0,.27),.27,.2,.5,top,body,bev=.05);ball((0,-.03,.2),(.27,.23,.2),top,body);ball((0,0,.53),(.17,.14,.06),sk,body);[ball((s*.13,0,.5),(.055,.13,.1),top,body) for s in(-1,1)]
    tr=(0,1,2,3,4)
    if form=='normale':
        # medusa: testolina e tentacoli
        ball((0,-.253,.345),(.09,.02,.045),mat('f2a7cf'),body,rot=(-.25,0,0));ball((-.045,-.262,.36),.021,mat('e8505f'),body)
        for x,l in((-.13,.09),(-.065,.12),(0,.13),(.065,.12),(.13,.08)):tube([(x*.5,-.258,.32),(x*.9,-.268,.26),(x*1.25,-.262,.32-l*1.5)],.011,mat('d987b8' if int(x*100)%2 else 'b58ad0'),body)
    if form=='buona':star((0,-.255,.27),.12,gold,.03,par=body)
    if form=='monella':tube([(-.1,-.262,.32),(-.03,-.27,.24),(.03,-.27,.32),(.1,-.262,.24)],.016,mat('a03a4e'),body)
    ball((0,0,.02),(.275,.235,.15),je,body);cone((0,0,.11),.262,.25,.06,mat('2d3a5e',.85),body,bev=.015);ball((0,-.255,.11),.022,gold,body);[tube([(s*.12,-.225,.12),(s*.16,-.215,.05),(s*.24,-.15,.05)],.007,mat('c98f4a'),body) for s in(-1,1)]
    for x,y,z in((-.1,-.232,.02),(.09,-.232,.0),(.2,-.165,.02),(-.21,-.155,-.01),(.0,-.215,-.06),(.14,.2,.02),(-.12,.205,.02)):ball((x,y,z),.017,mat(PK),body)
    if form=='buona':
        o=box((0,.29,.12),(.62,.035,.78),mat('58c9b0'),body,rot=(.22,0,0),bev=.015);[ball((s*.16,.1,.53),(.07,.09,.05),mat('58c9b0'),body) for s in(-1,1)]
    L={}
    for s,x in(('S',-1),('D',1)):
        a=empty('B'+s,(x*.19,0,.47),body);L['a'+s]=a;ball((x*.02,0,-.02),(.085,.085,.09),sk,a);ball((x*.04,0,-.15),(.082,.082,.19),sk,a,rot=(0,-x*.17,0));ball((x*.07,0,-.33),(.09,.085,.09),sk,a)
        if x<0:o=ring(.082,.011,-.255,gold,l=(x*.058,0),par=a)
        l=empty('G'+s,(x*.15,0,.48),root);L['g'+s]=l;cone((0,0,-.13),.135,.13,.32,je,l,bev=.03);cone((0,0,-.285),.145,.145,.055,mat('2d3a5e',.85),l,bev=.015)
        for q,(t,z) in enumerate(((-1.57,-.05),(-1.0,-.17),(-2.2,-.15),(-.3,-.08),(3.4,-.09),(1.5,-.12),(-1.5,-.225))):ball((.135*math.cos(t),.135*math.sin(t),z),.017,mat(PK),l)
        b=mat(BO,.8);ball((0,-.0,-.35),(.125,.13,.1),b,l);ball((0,-.09,-.39),(.13,.185,.095),b,l);tube([(x*.128,-.0,-.3),(x*.135,-.0,-.36),(x*.13,-.02,-.4)],.012,mat('d8c3a0'),l)
        ball((0,-.07,-.455),(.137,.21,.04),mat(SO,.9),l);[box((0,y,-.49),(.2,.035,.03),mat('57483a',.9),l,bev=.008) for y in(-.2,-.12,-.04,.04)]
    bpy.context.view_layer.update();return dict(root=root,body=body,head=h,L=L)
def polpa(r,seed=0):
    m=mat('8f5430',.85);d=mat('6f3d20',.9);ball((0,0,0),r,m)
    for i in range(26):
        z=1-2*(i+.5)/26;t=i*2.4+seed;q=math.sqrt(1-z*z);ball((r*.93*q*math.cos(t),r*.93*q*math.sin(t),r*.93*z),(r*.2,r*.2,r*.17),m if i%3 else d)
def su(dz):
    for o in bpy.context.scene.objects:
        if o.type in('MESH','CURVE'):o.location.z+=dz
def polpetta():
    polpa(.36);s=mat('e0342b',.25);ball((0,0,.17),(.34,.34,.22),s);[ball((.27*math.cos(a),.27*math.sin(a),.1-.05*(i%2)),(.1,.1,.17),s) for i,a in enumerate([k*1.05 for k in range(6)])]
    [ball((.1*math.cos(a),.1*math.sin(a),.42),(.13,.065,.03),mat('3f9b3a'),rot=(0,-.35,a)) for a in(.3,2.4,4.5)];su(.42)
def polpettona():polpa(.47);s=mat('e0342b',.25);[ball((.4*math.cos(a)*c,.4*math.sin(a)*c,z),(.16,.16,.13),s) for a,c,z in((0,.9,.2),(2,.9,-.15),(4,.8,.25),(5.2,.95,-.1),(1,.3,.4),(3,.4,-.4))];su(.5)
def pera():
    g=mat('b9cf3e',.4);ball((0,0,.36),(.34,.32,.34),g);ball((0,0,.62),(.24,.23,.27),g);ball((0,0,.8),(.17,.165,.16),g);tube([(0,0,.93),(.01,0,1.02),(.07,0,1.1)],.03,mat('6b4526'));ball((.15,0,1.05),(.13,.05,.035),mat('4cae4a'),rot=(0,-.4,0));ball((.2,-.2,.4),(.12,.1,.16),mat('e09a3c',.5))
    e=mat('1d100c',.15)
    for s in(-1,1):ball((s*.11,-.285,.52),(.045,.03,.062),e);ball((s*.11+.015,-.31,.545),.014,mat('ffffff'));tube([(s*.05,-.3,.59),(s*.11,-.3,.625),(s*.18,-.26,.66)],.018,mat('5b3a1c'))
    tube([(-.1,-.32,.35),(-.03,-.345,.335),(.05,-.345,.345),(.13,-.31,.395)],.018,mat('6d2a1a'))
def pentola():
    m=mat('e3463f',.25);cone((0,0,.36),.42,.46,.6,m,bev=.07);ring(.46,.035,.66,mat('ffffff',.2));cone((0,0,.64),.42,.42,.04,mat('d8392c',.3),bev=0);[ball((x,y,.68),.13,mat('8f5430',.85)) for x,y in((-.15,-.1),(.16,-.12),(.02,.15),(-.2,.17),(.24,.14))];[ball((s*.54,0,.52),(.11,.07,.05),mat('3b3f4a')) for s in(-1,1)];[ball((x,-.44,.36),.05,mat('ffffff')) for x in(-.18,.0,.18)]
def pomodoro():
    r=mat('e5382c',.2);[ball((.12*math.cos(a),.12*math.sin(a),.4),(.34,.34,.36),r) for a in(0,1.26,2.51,3.77,5.03)];[ball((.16*math.cos(a),.16*math.sin(a),.76),(.17,.05,.03),mat('3f9b3a'),rot=(0,.25,a)) for a in(.2,1.4,2.7,3.9,5.2)];tube([(0,0,.74),(.02,0,.88)],.03,mat('3f9b3a'))
def spaghetti():
    cone((0,0,.12),.5,.95,.24,mat('ffffff',.2),bev=.05);cone((0,0,.24),.86,.86,.03,mat('6fc4f0',.3),bev=0);y=mat('f6d36b',.5)
    [ring(r,.075,z,y,l=(.05*math.cos(r*9),.05*math.sin(r*9)),rot=(.08*math.sin(r*7),.08*math.cos(r*5),0)) for r,z in((.7,.3),(.55,.38),(.62,.42),(.42,.5),(.5,.54),(.3,.6),(.36,.66),(.18,.7))];ball((0,0,.42),(.6,.6,.25),y);ball((0,0,.74),(.42,.42,.13),mat('e0342b',.25))
    [ball((x,y_,z),.19,mat('8f5430',.85)) for x,y_,z in((-.2,-.1,.92),(.2,-.08,.92),(0,.18,.93),(.0,.0,1.14))]
def secchiello():
    m=mat('2f9fe0',.3);cone((0,0,.32),.27,.38,.6,m,bev=.03);ring(.385,.035,.62,mat('ffd34d'));tube([(-.38,0,.62),(-.33,0,1.0),(0,0,1.1),(.33,0,1.0),(.38,0,.62)],.025,mat('ffd34d'));ball((0,0,.62),(.35,.35,.13),mat('f0d08c',.9));star((0,-.345,.34),.12,mat('ffd34d'),.03)
def sdraio():
    w=mat('c98f56',.7);[box((s*.42,-.1,.3),(.07,1.5,.07),w,bev=.02) for s in(-1,1)];[box((s*.42,y,.14),(.07,.07,.3),w,bev=.02) for s in(-1,1) for y in(-.75,.5)]
    for i in range(5):box((-.32+i*.16,-.25,.36),(.16,1.05,.05),mat('ffffff' if i%2 else '38b3d4'),bev=.01);box((-.32+i*.16,.52,.66),(.16,.05,.8),mat('ffffff' if i%2 else '38b3d4'),rot=(-.5,0,0),bev=.01)
def sara_mare():
    """Sara in vacanza: cappello di paglia, occhiali da sole, costume e salvagente"""
    s=sara(True);b=lambda o:o.name.split('.')[0];H=('Foglia','Picciolo','Fiocco','Nastro','Nodo','Vestito','Busto','Colletto','Semino','Manica','OcchioFelice','Calzino')
    for o in s['allv']:
        if o not in s['g']['felice'] or b(o) in H:bpy.data.objects.remove(o)
    for l in s['L'].values():
        for o in list(l.children):
            if b(o)=='Calzino':bpy.data.objects.remove(o)
            elif b(o)=='Scarpetta':o.data.materials[0]=mat('ffd34d')
    h,bd=s['head'],s['body'];cappello(h,'f3d58a',r=.86);ring(.47,.045,1.03,mat('e3263a'),l=(0,.04),par=h)
    for x in(-.21,.21):ball((x,-.505,.5),(.17,.05,.135),mat('2a2f45',.08),h,rot=(0,0,x*1.1));ball((x-.05,-.555,.55),(.045,.012,.025),mat('ffffff'),h)
    tube([(-.08,-.55,.53),(0,-.57,.55),(.08,-.55,.53)],.022,mat('e3263a'),h)
    cone((0,0,.3),.25,.17,.56,mat('e3263a'),bd,bev=.05);[ball((.215*math.cos(t),.215*math.sin(t),z),.022,mat('ffe9a8'),bd) for z,k in((.36,7),(.45,7)) for t in[i*math.tau/k+z*9 for i in range(k)]]
    for i in range(12):a=i*math.tau/12;ball((.4*math.cos(a),.4*math.sin(a),.12),(.16,.16,.135),mat('ffffff' if i%2 else 'ff7a59',.25),bd)
    L=s['L'];s['root'].rotation_euler=(0,0,0);L['aS'].rotation_euler=(0,math.radians(105),0);L['aD'].rotation_euler=(0,math.radians(-120),0);bpy.context.view_layer.update()
def altoparlante():
    m=mat('e3263a',.25);y=mat('ffc52e',.25);o=cone((.02,0,.62),.17,.46,.5,m,rot=(0,math.pi/2,0),bev=.03);cone((.28,0,.62),.4,.4,.03,mat('4a1220'),rot=(0,math.pi/2,0),bev=0);box((-.33,0,.62),(.26,.3,.34),y,bev=.06)
    for r in(.3,.52):tube([(.42+r*math.cos(a)*.75,0,.62+r*math.sin(a)) for a in(-.85,-.4,0,.4,.85)],.05,mat('2f7fd6',.3))
def zitto():
    m=mat('9aa0aa',.35);cone((.02,0,.62),.17,.46,.5,m,rot=(0,math.pi/2,0),bev=.03);cone((.28,0,.62),.4,.4,.03,mat('4a4f5a'),rot=(0,math.pi/2,0),bev=0);box((-.33,0,.62),(.26,.3,.34),mat('c3c8d0'),bev=.06)
    for a in(.785,-.785):box((.68,0,.62),(.5,.12,.12),mat('e3263a',.3),rot=(0,a,0),bev=.05)
def cena_corpo():
    """Cena, la gatta di Camilla: tricolore, col fiocco menta e la medaglietta a polpetta; i piedi sono a parte"""
    w=mat('fff6ea',.7);a=mat('f0983f',.7);d=mat('4a3a3c',.7);pk=mat('ff8fa6',.5);mn=mat('58c9b0',.35);ey=mat('1d100c',.15);gr=mat('7ccf5a',.2)
    ball((0,.03,.4),(.31,.29,.34),w);ball((.17,.12,.46),(.2,.22,.24),a);ball((-.16,.16,.4),(.18,.18,.22),d)
    ball((0,-.03,.97),(.43,.36,.36),w);ball((.2,.01,1.07),(.255,.33,.285),a);ball((-.21,.03,1.08),(.25,.325,.28),d);ball((0,-.3,.86),(.17,.11,.12),w);ball((0,.2,.95),(.36,.24,.3),w)
    for s,m in((-1,d),(1,a)):
        cone((s*.27,-.01,1.32),.15,0,.28,m,rot=(0,s*.28,0),bev=0);cone((s*.265,-.07,1.3),.085,0,.18,pk,rot=(.12,s*.28,0),bev=0)
        ball((s*.165,-.335,1.0),(.08,.045,.095),gr,rot=(0,0,s*.3));ball((s*.165,-.367,1.0),(.045,.03,.075),ey);ball((s*.165+.02,-.392,1.035),.02,mat('ffffff'))
        for k in(-1,0,1):tube([(s*.13,-.39,.86+k*.03),(s*.42,-.36,.87+k*.075)],.009,mat('6b4a3a'))
        for k in(0,1):tube([(s*(.21+k*.05),-.35+k*.02,1.08),(s*(.25+k*.055),-.33+k*.02,1.115)],.012,ey)
        ball((s*.27,-.1,.5),(.09,.1,.17),w,rot=(.5,s*-.5,0))
        ball((s*.12,-.12,.695),(.13,.055,.085),mn,rot=(0,s*.3,0)) if 0 else None
    ball((0,-.415,.9),(.045,.03,.032),pk);[tube([(0,-.415,.87),(s*.03,-.415,.83),(s*.085,-.395,.845)],.012,mat('6b4a3a')) for s in(-1,1)]
    ring(.25,.045,.7,mn,l=(0,-.01));ball((0,-.3,.64),.062,mat('8f5430',.8));ball((0,-.315,.675),(.05,.045,.03),mat('e0342b',.3))
    # fiocco sull'orecchio
    for s in(-1,1):ball((.27+s*.1,-.13,1.33),(.095,.05,.075),mn,rot=(0,s*.45,0))
    ball((.27,-.16,1.33),.042,mat('3aa892',.35))
    # coda a punto interrogativo
    tube([(0,.28,.3),(.05,.5,.36),(.12,.56,.62),(.1,.5,.86)],.065,a);tube([(.1,.5,.84),(.06,.42,1.0),(-.02,.44,1.06)],.062,d)
def cena_piede():ball((0,-.03,0),(.115,.18,.085),mat('fff6ea',.7))
def pongo_fermo():
    from simboli import mascotte;mascotte()
CAMS=dict(cena_corpo=cena_corpo,cena_piede=cena_piede,pongo_fermo=pongo_fermo,altoparlante=altoparlante,zitto=zitto,polpetta=polpetta,polpettona=polpettona,pera=pera,pentola=pentola,pomodoro=pomodoro,spaghetti=spaghetti,secchiello=secchiello,sdraio=sdraio)
if __name__=='__main__':
    from PIL import Image
    p='/home/claude/gioco/pr/z.png';T=[]
    def R_(z,h):
        cam(z,h,260);bpy.context.scene.cycles.samples=10;bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True);T.append(Image.open(p).copy())
    for f in('normale','felice','buona','monella','ops'):s=camilla(f);s['root'].rotation_euler=(0,0,.25);s['L']['aS'].rotation_euler=(0,.35,0);s['L']['aD'].rotation_euler=(0,-.35,0);R_(1.15,2.6)
    s=camilla();s['root'].rotation_euler=(0,0,2.6);R_(1.15,2.6);reset();sara_mare();R_(1.25,2.9)
    for f in CAMS.values():reset();f();R_(.55,1.5 if f not in(spaghetti,sdraio) else 2.1)
    W=Image.new('RGB',(5*260,3*260),'#9fd6ea')
    for i,t in enumerate(T):W.paste(t,(i%5*260,i//5*260),t)
    W.save('/home/claude/gioco/t.png')
