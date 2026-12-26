from scuola import *
def peluche(c,pancia,muso=None,ore='tonde',oc=None,ic=None,h=1.0,testa=(.36,.33,.32),piedi=None,braccia=True):
    """animale di pezza visto di fronte: corpo, testa, orecchie, muso"""
    m=mat(c,.75);p=mat(pancia,.8);ball((0,.02,.42),(.34,.3,.39),m);ball((0,-.18,.4),(.22,.14,.27),p);ball((0,-.05,.98),testa,m)
    oc=mat(oc or c,.75);ic=mat(ic or pancia,.8);f=mat(piedi or c,.75)
    for s in(-1,1):
        ball((s*.17,-.22,.07),(.13,.2,.085),f)
        if braccia:ball((s*.34,-.13,.6),(.08,.08,.21),m,rot=(0,s*1.0,0))
        ball((s*.13,-.36,1.03),(.045,.03,.065),mat('1d100c',.15));ball((s*.13+.015,-.388,1.06),.015,mat('ffffff'))
        if ore=='tonde':ball((s*.27,.0,1.25),(.13,.07,.13),oc);ball((s*.27,-.05,1.25),(.075,.04,.075),ic)
        if ore=='punta':cone((s*.22,.0,1.31),.14,0,.28,oc,rot=(0,s*.28,0),bev=0,v=24);cone((s*.215,-.06,1.28),.085,0,.18,ic,rot=(.08,s*.28,0),bev=0,v=20)
        if ore=='giu':ball((s*.36,-.04,.98),(.09,.12,.24),oc,rot=(0,s*-.25,0))
        if ore=='triangolo':cone((s*.23,-.05,1.27),.12,0,.22,oc,rot=(.5,s*.5,0),bev=.0,v=20)
    if muso:ball((0,-.32,.89),(.17,.12,.12),mat(muso,.8))
def naso(c='2a1c18',z=.95,y=-.44,s=(.05,.035,.038)):ball((0,y,z),s,mat(c,.3))
def bocca(z=.85,y=-.42):tube([(-.07,y,z+.02),(0,y-.015,z-.015),(.07,y,z+.02)],.012,mat('5a2a2a'))
def coda(pts,r,c):tube(pts,r,mat(c,.75))
def grugno(c,z=.93):
    cone((0,-.39,z),.13,.12,.12,mat(c,.6),rot=(math.pi/2,0,0),bev=.03)
    for s in(-1,1):ball((s*.045,-.455,z),(.022,.012,.032),mat('8a3f4c'))
def maialino():peluche('ffb3c6','ffd3de',ore='triangolo',oc='ff9cb5',piedi='ff9cb5');grugno('ff8fab');bocca(.8,-.37);tube([(.0,.3,.4),(.1,.42,.45),(.0,.46,.55),(-.06,.42,.45),(.06,.5,.42)],.03,mat('ff9cb5'))
def cinghiale():
    peluche('7a5238','a87c58',ore='triangolo',oc='5e3d28',piedi='4a2f20');grugno('c49a80')
    for s in(-1,1):tube([(s*.13,-.4,.86),(s*.2,-.44,.9),(s*.21,-.43,1.0)],.028,mat('fff6e0',.3))
    [cone((0,.02+.11*i,1.29-.045*i*i),.07,0,.22,mat('3f281b'),rot=(-.25*i,0,0),bev=0,v=10) for i in range(-1,4)]
def gallina():
    w=mat('fffaf0',.8);r=mat('e3263a',.4);y=mat('ffab2e',.4);ball((0,.05,.5),(.4,.46,.4),w);ball((0,-.18,.98),(.26,.25,.3),w)
    for i,x in enumerate((-.1,0,.1)):ball((0,-.24+x*1.3,1.28+.03*(i==1)),(.05,.08,.1),r)
    cone((0,-.47,.98),.075,0,.18,y,rot=(math.pi/2,0,0),bev=0,v=16);ball((0,-.42,.83),(.05,.04,.09),r)
    for s in(-1,1):ball((s*.11,-.37,1.06),(.035,.03,.055),mat('1d100c',.15));ball((s*.4,.05,.55),(.08,.27,.22),mat('f0e2c8',.8));tube([(s*.13,0,.2),(s*.13,-.02,.03)],.03,y);[tube([(s*.13,-.02,.03),(s*.13+d,-.17,.02)],.022,y) for d in(-.08,0,.08)]
    [ball((d*.6,.5,.75),(.07,.14,.22),mat('f0e2c8',.8),rot=(-.5,d,0)) for d in(-.25,0,.25)]
def cane():peluche('d9a066','fff0dc',muso='fff0dc',ore='giu',oc='8a5a34',piedi='fff0dc');naso();bocca(.86,-.435);ball((.0,-.42,.8),(.04,.02,.055),mat('ff7f8c'));cone((0,-.02,.71),.24,.24,.07,mat('e3263a'));ball((0,-.27,.68),.05,mat('ffc52e',.2));coda([(0,.28,.3),(0,.45,.4),(.05,.5,.62)],.06,'d9a066')
def volpe():
    peluche('f0762b','fff6ea',ore='punta',oc='f0762b',ic='3a2018',piedi='3a2018');[ball((s*.2,-.27,.89),(.17,.12,.12),mat('fff6ea',.8)) for s in(-1,1)];cone((0,-.39,.9),.1,.02,.2,mat('fff6ea',.8),rot=(math.pi/2,0,0),bev=0);naso(z=.91,y=-.49)
    ball((.36,.24,.42),(.15,.17,.36),mat('f0762b',.8),rot=(0,.45,0));ball((.5,.24,.72),(.1,.11,.15),mat('fff6ea',.8),rot=(0,.45,0))
def pecora():
    w=mat('fffaf0',.95);f=mat('4a3d3a',.7)
    for i in range(26):z=-.9+1.8*i/25;t=i*2.4;q=math.sqrt(1-z*z);ball((.33*q*math.cos(t),.33*q*math.sin(t)+.04,.55+.32*z),.15,w)
    ball((0,-.24,.98),(.24,.2,.28),f);[ball((x,-.12+abs(x)*.3,1.26),.13,w) for x in(-.18,0,.18)]
    for s in(-1,1):ball((s*.32,-.15,1.05),(.15,.06,.07),f,rot=(0,s*.4,0));ball((s*.1,-.41,1.05),(.05,.025,.065),mat('ffffff'));ball((s*.1,-.43,1.05),(.028,.02,.042),mat('1d100c'));[cone((s*.17,y,.13),.07,.06,.28,f) for y in(-.14,.2)]
    ball((0,-.43,.9),(.05,.025,.03),mat('ffb3b8'))
def cavallo():
    b=mat('b5763f',.7);d=mat('4a2c1c',.8);peluche('b5763f','d9a670',ore=None,piedi='4a2c1c',testa=(.27,.3,.36));ball((0,-.36,.84),(.18,.2,.16),mat('e8c49a',.8))
    for s in(-1,1):ball((s*.07,-.55,.87),(.022,.015,.03),d);cone((s*.15,-.0,1.37),.07,0,.2,b,rot=(0,s*.2,0),bev=0,v=16)
    [ball((0,.02+.27*math.sin(.35*i),1.02+.36*math.cos(.35*i)),(.08,.1,.12),d) for i in range(-1,6)];coda([(0,.3,.5),(0,.5,.45),(.05,.55,.15)],.08,'4a2c1c');ball((0,-.345,1.12),(.05,.03,.1),mat('ffffff'))
def papera():
    y=mat('ffd93b',.5);o=mat('ff8a2b',.4);ball((0,.06,.42),(.38,.46,.34),y);ball((0,-.16,.92),(.3,.29,.29),y);ball((0,-.46,.86),(.15,.14,.045),o);ball((0,-.44,.82),(.12,.11,.035),mat('e8701f',.4));cone((0,.5,.6),.15,0,.3,y,rot=(-.9,0,0),bev=0)
    for s in(-1,1):ball((s*.12,-.41,1.0),(.04,.03,.06),mat('1d100c',.15));ball((s*.12+.012,-.435,1.02),.013,mat('ffffff'));ball((s*.36,.08,.46),(.08,.26,.18),mat('ffc52e',.5));ball((s*.15,-.12,.05),(.12,.18,.04),o)
    [tube([(0,-.1,1.18),(d,-.08,1.32)],.02,y) for d in(-.06,0,.06)]
def riccio():
    f=mat('f0d2a8',.8);d=mat('6b4a35',.9);ball((0,.1,.5),(.46,.42,.46),d);ball((0,-.2,.46),(.32,.24,.36),f)
    for i in range(75):
        z=-.35+1.33*i/74;t=i*2.4;q=math.sqrt(max(0,1-z*z));x,y=q*math.cos(t),q*math.sin(t)
        if y<-.35 and z<.75:continue
        v=Vector((x,y,z));e=v.to_track_quat('Z','Y').to_euler();cone((.47*x,.1+.43*y,.5+.47*z),.055,0,.2,d if i%3 else mat('9a7350',.9),rot=e,bev=0,v=7)
    cone((0,-.47,.5),.09,.03,.18,f,rot=(math.pi/2,0,0),bev=0);ball((0,-.57,.5),.045,mat('1d100c',.3))
    for s in(-1,1):ball((s*.13,-.42,.62),(.04,.03,.06),mat('1d100c',.15));ball((s*.2,-.36,.44),(.05,.03,.035),mat('ffa8a0'));ball((s*.15,-.25,.05),(.09,.13,.06),f)
def orso():peluche('8a5a38','c99a6a',muso='e0bd92',ore='tonde',ic='c99a6a');naso(s=(.06,.04,.045));bocca(.86,-.435)
def leone():
    [ball((.4*math.cos(i*math.tau/12),.03,.98+.4*math.sin(i*math.tau/12)),(.16,.13,.16),mat('c2641f',.9)) for i in range(12)]
    peluche('f0b13f','ffe2a0',muso='ffeec8',ore='tonde',ic='ffe2a0');naso('7a3b20');bocca(.86,-.435);coda([(0,.28,.3),(.2,.48,.3),(.3,.5,.55)],.04,'f0b13f');ball((.31,.5,.6),.09,mat('c2641f',.9))
def tartaruga():
    g=mat('7cc35a',.6);s_=mat('3f8a4a',.5);o=ball((0,.12,.38),(.52,.58,.42),s_);[ball((.36*math.sin(a)*q,.12+.4*math.cos(a)*q,.38+.42*math.sqrt(1-(.72*q)**2)*.98),(.12,.12,.04),mat('5fae55',.5),rot=(-.6*math.cos(a)*q,.6*math.sin(a)*q,0)) for a,q in[(0,0)]+[(i*math.tau/6,1) for i in range(6)]]
    ring(.5,.06,.26,mat('d9c070',.6),l=(0,.12));ball((0,-.52,.66),(.24,.23,.24),g);ball((0,-.38,.45),(.13,.16,.2),g)
    for s in(-1,1):ball((s*.1,-.71,.73),(.04,.03,.06),mat('1d100c',.15));[ball((s*.42,y,.11),(.14,.17,.11),g) for y in(-.28,.45)]
    tube([(-.08,-.73,.6),(0,-.75,.56),(.08,-.73,.6)],.013,mat('2f5a2a'))
def pinguino():
    k=mat('2b3550',.6);w=mat('ffffff',.7);o=mat('ff9a2b',.4);ball((0,.02,.58),(.38,.33,.56),k);ball((0,-.12,.5),(.29,.24,.43),w)
    for s in(-1,1):ball((s*.1,-.2,.93),(.13,.13,.14),w);ball((s*.1,-.33,.96),(.035,.025,.055),mat('1d100c',.15));ball((s*.4,-.02,.6),(.06,.13,.27),k,rot=(0,s*-.35,0));ball((s*.15,-.17,.04),(.12,.17,.045),o)
    cone((0,-.37,.86),.065,0,.16,o,rot=(math.pi/2,0,0),bev=0,v=16);cone((0,-.02,.74),.0,.0,.01,k,bev=0) if 0 else None
def scoiattolo():
    peluche('c9682f','fff0dc',muso='fff0dc',ore='punta',ic='fff0dc');naso();bocca(.86,-.435);[ball((.1+.12*math.sin(i*.55),.36+.05*math.sin(i),.25+.17*i),(.17,.17,.2),mat('b5551f' if i%2 else 'c9682f',.9)) for i in range(8)]
    ball((0,-.4,.56),(.09,.09,.1),mat('b07a48'));ball((0,-.4,.64),(.1,.1,.05),mat('6b4a2f'))
def gufo():
    b=mat('8a6242',.8);l=mat('e8cfa8',.8);ball((0,.02,.6),(.42,.36,.56),b);ball((0,-.14,.45),(.29,.25,.36),l);[ball((x,-.375+abs(x)*.25,z),(.05,.02,.035),mat('b58c62')) for x,z in((-.12,.5),(0,.42),(.12,.5),(-.08,.3),(.1,.32))]
    for s in(-1,1):ball((s*.16,-.24,.86),(.17,.12,.17),l);ball((s*.15,-.34,.87),(.1,.05,.1),mat('ffc52e',.3));ball((s*.15,-.385,.87),(.055,.03,.06),mat('1d100c',.15));ball((s*.15+.02,-.412,.89),.017,mat('ffffff'));cone((s*.25,0,1.14),.1,0,.24,b,rot=(0,s*.4,0),bev=0,v=16);ball((s*.4,.04,.55),(.09,.2,.32),mat('6b4a30',.8));ball((s*.13,-.2,.05),(.09,.12,.05),mat('ff9a2b'))
    cone((0,-.37,.78),.055,0,.13,mat('ff9a2b',.4),rot=(math.pi/2+.5,0,0),bev=0,v=14)
AN=dict(maialino=maialino,cinghiale=cinghiale,gallina=gallina,cane=cane,volpe=volpe,pecora=pecora,cavallo=cavallo,papera=papera,riccio=riccio,orso=orso,leone=leone,tartaruga=tartaruga,pinguino=pinguino,scoiattolo=scoiattolo,gufo=gufo)
TUTTI=dict(coniglio=coniglio,gatto=gatto,**AN,mucca=mucca,rana=rana,elefante=elefante)
if __name__=='__main__':
    from PIL import Image
    n=len(TUTTI);W=Image.new('RGBA',(10*140,((n+9)//10)*140))
    for i,(k,fn) in enumerate(TUTTI.items()):
        reset();h={'coniglio':1.8,'mucca':1.65,'rana':1.25,'elefante':1.6,'papera':1.5,'scoiattolo':2.0,'cavallo':1.75,'riccio':1.25,'tartaruga':1.35,'gallina':1.5,'volpe':1.6,'pinguino':1.4,'gufo':1.45}.get(k,1.6);cam(h*.45,h,140);fn();bpy.context.scene.cycles.samples=12;p=f'/home/claude/gioco/pr/a_{k}.png';bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True);W.paste(Image.open(p),(i%10*140,i//10*140))
    W.save('/home/claude/gioco/web4/animali.webp',quality=86);B=Image.new('RGB',W.size,'#9fd6ea');B.paste(W,(0,0),W);B.save('/home/claude/gioco/t.png')
