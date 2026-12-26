from sara import *
import random
def go(n,f,cz,sc,px,py=None,el=8):
    reset();cam(cz,sc,px,py,el);f();shot(n)
def fragola():
    r=mat('e3263a',.3);o=ball((0,0,.5),(.4,.4,.48),r)
    for v in o.data.vertices:
        if v.co.z<0:v.co.x*=1-.35*v.co.z**2;v.co.y*=1-.35*v.co.z**2
    for i in range(34):
        z=-.8+1.45*i/33;t=i*2.4;q=math.sqrt(1-z*z)*(1-.35*z*z if z<0 else 1);ball((.405*q*math.cos(t),.405*q*math.sin(t),.5+.48*z),(.02,.02,.035),mat('ffe9a8'))
    for i in range(6):
        t=i*math.pi/3;ball((.17*math.cos(t),.17*math.sin(t),.96),(.17,.07,.03),mat('3f9b3a'),rot=(0,.35,t))
    tube([(0,0,.95),(0,0,1.07),(.07,0,1.14)],.03,mat('3f9b3a'))
def faccia(y,z,d,mon=0):
    for x in(-d,d):
        ball((x,y,z),(.05,.03,.075),mat('1d100c',.15));ball((x+.018,y-.03,z+.03),.017,mat('ffffff'))
        if mon:
            s=1 if x>0 else -1;tube([(x-s*.07,y-.02,z+.08),(x+s*.08,y-.01,z+.15)],.018,mat('1d100c'))
    tube([(-.07,y-.005,z-.12),(0,y-.02,z-.15),(.07,y-.005,z-.12)] if not mon else [(-.08,y,z-.14),(0,y-.02,z-.14),(.09,y,z-.09)],.014,mat('1d100c'))
def fagiolo():
    m=mat('8f1d2c',.18)
    for i in range(15):
        t=math.radians(-75+150*i/14);r=.29+.05*abs(math.sin(t))+(-.0)
        ball((.34*math.cos(t)-.17,0,.5+.34*math.sin(t)),(r*.8,.24,r*.8),m)
    ball((-.13,-.14,.5),(.05,.06,.12),mat('f3dcc0'));faccia(-.25,.62,.11,1) if 0 else None
    for x in(.05,.25):
        ball((x,-.25,.56),(.05,.03,.075),mat('1d100c',.15));ball((x+.018,-.28,.59),.017,mat('ffffff'))
    tube([(-.02,-.27,.7),(.1,-.28,.64)],.02,mat('1d100c'));tube([(.2,-.28,.64),(.32,-.25,.7)],.02,mat('1d100c'));tube([(.07,-.27,.42),(.15,-.28,.41),(.25,-.26,.46)],.015,mat('1d100c'))
def scarpetta():
    for y,x in((.16,-.1),(-.16,.1)):
        r=mat('e3263a',.22);ball((x+.15,y,.24),(.36,.17,.17),r);ball((x-.17,y,.3),(.2,.165,.22),r);ball((x-.12,y,.44),(.17,.12,.08),mat('ffe0e0'));box((x+.04,y,.08),(.8,.32,.09),mat('ffffff'),bev=.045);tube([(x-.03,y-.165,.3),(x+.0,y-.12,.44),(x+.02,y,.47),(x+.0,y+.12,.44)],.03,mat('ffffff'));ball((x+.02,y-.14,.42),.045,mat('ffc52e',.2))
def grata():
    m=mat('77838f',.35);d=mat('2a2f36')
    box((0,0,.03),(1.6,.8,.08),d);[box((0,y,.1),(1.75,.09,.13),m,bev=.03) for y in(-.42,.42)];[box((x,0,.1),(.09,.84,.13),m,bev=.03) for x in[-.83+i*.2767 for i in range(7)]]
    for x in(-.55,0,.55):cone((x,-.3,.24),.05,0,.2,mat('ffb52e'),bev=0)
def vaso():
    t=mat('d2683c',.7);cone((0,0,.32),.27,.4,.64,t);cone((0,0,.66),.45,.45,.14,t);cone((0,0,.72),.38,.38,.06,mat('4a2b1c'))
    for a,(x,h,c) in enumerate(((-.2,1.15,'ffc52e'),(.05,1.35,'ff8fc0'),(.25,1.08,'ffffff'))):
        tube([(x*.5,0,.7),(x,0,h)],.03,mat('3f9b3a'));[ball((x+.12*math.cos(i*1.257),-.05,h+.12*math.sin(i*1.257)),(.08,.04,.08),mat(c)) for i in range(5)];ball((x,-.09,h),.06,mat('e88a1a'))
        ball((x*.8+.1,0,h*.72),(.12,.03,.05),mat('3f9b3a'),rot=(0,-.5,0))
def tronco():
    b=mat('8a5a34',.8);cone((0,0,.36),.36,.36,1.3,b,rot=(0,math.pi/2,.45))
    a=.45;[ (cone((-math.cos(a)*k,-math.sin(a)*k,.36),r,r,.03,mat(c),rot=(0,math.pi/2,a),bev=0)) for k,r,c in((.655,.32,'e2b57e'),(.67,.22,'c98f56'),(.685,.12,'e2b57e'))]
    ball((.1,-.05,.72),(.4,.24,.07),mat('5fae3f'));cone((.3,-.05,.82),.04,.05,.18,mat('fff3df'),bev=0);ball((.3,-.05,.92),(.15,.15,.1),mat('e3263a'));ball((.27,-.18,.95),.03,mat('ffffff'))
def sasso():
    random.seed(3);m=mat('8d949e',.85)
    for l,s in(((0,0,.32),(.5,.38,.38)),((.36,-.05,.2),(.28,.26,.22)),((-.36,.02,.18),(.26,.24,.2))):ball(l,s,m)
    ball((-.05,-.08,.62),(.32,.2,.08),mat('5fae3f'))
def neve():
    w=mat('f4faff',.6);ball((0,0,.42),.44,w);ball((0,0,1.02),.31,w);ball((0,-.3,1.0),(.035,.035,.035),w);cone((0,-.4,1.0),.05,0,.26,mat('ff8a2b'),rot=(math.pi/2,0,0),bev=0)
    for x in(-.11,.11):ball((x,-.28,1.1),.036,mat('1d100c'))
    for z in(.55,.38):ball((0,-.43,z),.04,mat('1d100c'))
    cone((0,0,.79),.27,.27,.1,mat('e3263a'));box((.17,-.24,.62),(.12,.06,.3),mat('e3263a'),rot=(0,-.2,0));cone((0,0,1.31),.3,.3,.04,mat('34406b'));cone((0,0,1.45),.2,.2,.28,mat('34406b'))
def pacco():
    box((0,0,.42),(.95,.75,.82),mat('2f9c8f'),rot=(0,0,.3));box((0,0,.84),(1.03,.82,.16),mat('38b3a4'),rot=(0,0,.3));y=mat('ffc52e',.3)
    box((0,0,.47),(.17,.84,.92),y,rot=(0,0,.3),bev=.02);box((0,0,.47),(1.05,.17,.92),y,rot=(0,0,.3),bev=.02)
    for x in(-.17,.17):ball((x,0,1.03),(.2,.09,.12),y,rot=(0,x*2.4,0))
    ball((0,-.04,1.0),.08,y)
def coniglio():
    w=mat('fbf1e4',.8);p=mat('ffb3b8');ball((0,0,.4),(.33,.3,.38),w);ball((0,-.05,.95),(.35,.32,.31),w);ball((0,-.2,.38),(.2,.13,.25),mat('ffffff'))
    for x in(-.15,.15):ball((x,0,1.42),(.09,.06,.32),w,rot=(0,x*.9,0));ball((x,-.05,1.42),(.05,.03,.23),p,rot=(0,x*.9,0));ball((x*1.1,-.22,.07),(.13,.2,.08),w)
    for s in(-1,1):ball((s*.34,-.12,.6),(.08,.08,.22),w,rot=(0,s*1.9,0));ball((s*.13,-.35,1.0),(.045,.03,.065),mat('1d100c',.15));ball((s*.13+.015,-.375,1.03),.015,mat('ffffff'));ball((s*.22,-.31,.88),(.055,.02,.035),p)
    ball((0,-.38,.92),(.04,.03,.03),mat('ff7f8c'));tube([(-.06,-.36,.86),(0,-.375,.83),(.06,-.36,.86)],.012,mat('7a3b3b'));cone((0,-.02,.68),.23,.23,.07,mat('38b3a4'))
def casa():
    c=mat('fff0d2',.8);r=mat('e3263a',.45);cone((0,0,.95),1.0,1.05,1.9,c,bev=.1)
    o=ball((0,0,2.0),(1.45,1.45,1.15),r)
    bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.15],context='VERTS');bm.to_mesh(o.data);bm.free()
    for i in range(46):
        z=.02+.9*((i*.618)%1);t=i*2.4;q=math.sqrt(1-z*z);ball((1.45*q*math.cos(t),1.45*q*math.sin(t),2+1.15*z),(.05,.05,.075),mat('ffe9a8'))
    for i in range(7):
        t=i*2*math.pi/7;ball((.4*math.cos(t),.4*math.sin(t),3.12),(.42,.15,.05),mat('3f9b3a'),rot=(0,.3,t))
    tube([(0,0,3.1),(0,0,3.35),(.15,0,3.5)],.07,mat('3f9b3a'))
    d=mat('8a5a34',.7);ball((0,-.86,.85),(.4,.2,.4),d);box((0,-.93,.45),(.8,.24,.85),d,bev=.03);ball((.24,-1.08,.6),.05,mat('ffc52e',.2))
    for s in(-1,1):ball((s*.68,-.72,1.1),(.2,.1,.22),mat('ffffff'),rot=(0,0,s*.75));ball((s*.7,-.77,1.1),(.15,.09,.17),mat('8fdcf5',.1,.2),rot=(0,0,s*.75))
def albero():
    tube([(0,0,0),(0,0,1.2),(.05,0,2)],.17,mat('8a5a34',.8))
    for l,s in(((0,0,2.6),.95),((-.65,.1,2.2),.65),((.68,.05,2.25),.68),((.1,-.3,3.2),.65)):ball(l,s,mat('58ad45',.85))
    for l in((-.5,-.75,2.4),(.4,-.85,2.7),(.75,-.6,2.2),(0,-.85,3.3),(-.2,-.93,2.85)):ball(l,.1,mat('e3263a',.3))
def pino():
    cone((0,0,.3),.16,.16,.6,mat('6b452b',.8))
    for i,(r,z) in enumerate(((1.05,.95),(.85,1.65),(.62,2.3),(.38,2.85))):cone((0,0,z),r,.06,.95,mat('2f7d5b',.85),bev=.09);cone((0,0,z+.24),r*.56,.05,.5,mat('f4faff',.7),bev=.06)
def cespuglio():
    for l,s in(((0,0,.35),.5),((-.5,0,.25),.38),((.5,0,.28),.4)):ball(l,s,mat('4a9c3d',.85))
    for l in((-.3,-.42,.45),(.15,-.48,.55),(.5,-.38,.4)):[ball((l[0]+.07*math.cos(i*1.257),l[1],l[2]+.07*math.sin(i*1.257)),(.05,.03,.05),mat('ffffff')) for i in range(5)];ball((l[0],l[1]-.03,l[2]),.035,mat('ffc52e'))
def funghi():
    for x,h,r in((-.25,.9,.5),(.45,.5,.32)):cone((x,0,h/2),.16*r*2,.12*r*2,h,mat('fff3df'),bev=.03);ball((x,0,h),(r,r,r*.62),mat('e5742f',.4));[ball((x+r*.8*math.sin(a),-r*.6,h+r*.62*b),(.07,.04,.06),mat('ffffff')) for a,b in((-.7,.45),(.1,.55),(.75,.4))]
def steccato():
    w=mat('fffaf0',.7)
    for x in(-.75,-.25,.25,.75):box((x,0,.42),(.2,.09,.84),w,bev=.03);cone((x,0,.9),.13,0,.2,w,rot=(0,0,math.pi/4),bev=0,v=4)
    for z in(.28,.62):box((0,.07,z),(2,.06,.11),w,bev=.02)
def lampione():
    d=mat('34406b',.4);cone((0,0,.08),.24,.17,.16,d);cone((0,0,1.2),.06,.05,2.3,d,bev=.01);ball((0,0,2.5),(.25,.25,.29),mat('ffe08a',.3,.9));cone((0,0,2.82),.3,.04,.24,d);cone((0,0,2.24),.12,.22,.12,d);ball((0,0,2.96),(.2,.2,.07),mat('f4faff'))
def girasole():
    tube([(0,0,0),(.03,0,.7),(0,0,1.4)],.045,mat('3f9b3a'))
    for i in range(12):t=i*math.pi/6;ball((.3*math.cos(t),-.02,1.45+.3*math.sin(t)),(.15,.04,.07),mat('ffc52e'),rot=(0,-t,0))
    ball((0,-.05,1.45),(.21,.09,.21),mat('6b3f1f',.9))
    for s in(-1,1):ball((s*.2,0,.65),(.22,.05,.09),mat('4a9c3d'),rot=(0,-s*.5,0))
P=[('fragola',fragola,.55,1.35,130),('fagiolo',fagiolo,.5,1.35,130),('scarpetta',scarpetta,.35,1.35,130),('grata',grata,.25,2.0,220,90,22),('vaso',vaso,.75,1.6,170),('tronco',tronco,.5,1.6,190,140),('sasso',sasso,.36,1.5,170,110),('neve',neve,.82,1.8,170),('pacco',pacco,.6,1.55,170),('coniglio',coniglio,.88,1.9,200),('casa',casa,1.8,4.1,420),('albero',albero,2,4.1,400),('pino',pino,1.7,3.7,360),('cespuglio',cespuglio,.45,1.95,220,130),('funghi',funghi,.62,1.7,170)]
if __name__=='__main__':
    for p in P:go(*p)
