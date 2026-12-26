from nuovi import *
def occhi(y,z,d,r=.05):
    for x in(-d,d):ball((x,y,z),(r,r*.6,r*1.4),mat('1d100c',.15));ball((x+r*.35,y-r*.55,z+r*.5),r*.35,mat('ffffff'))
def ape():
    y=mat('ffc83a',.5);k=mat('33241f',.5);ball((.1,0,.6),(.5,.36,.36),y)
    for x in(-.02,.24,.46):ring((.36*math.sqrt(max(.1,1-((x-.1)/.5)**2))),.05,.6,k,l=(x,0),rot=(0,math.pi/2,0))
    ball((-.42,-.02,.66),.27,y);[ball((-.42+s*.1,-.25,.7),(.045,.03,.065),mat('1d100c',.15)) for s in(-1,1)];tube([(-.5,-.26,.58),(-.42,-.28,.55),(-.34,-.26,.58)],.014,k)
    for s in(-1,1):tube([(-.45,s*.08,.9),(-.55,s*.12,1.08)],.02,k);ball((-.56,s*.12,1.1),.045,k);ball((.12,s*.2,1.05),(.2,.07,.3),mat('eaf6ff',.2,.2),rot=(s*-.4,0,0))
def banana():
    for i in range(13):
        t=math.radians(200+140*i/12);r=.17*(.5+.5*math.sin(math.pi*i/12))+.05;ball((.62*math.cos(t),0,1.05+.72*math.sin(t)),(r*1.15,r,r*1.15),mat('ffd93b',.45))
    ball((-.6,0,.84),(.05,.05,.1),mat('6b4a1f'));ball((.6,0,.84),(.05,.05,.08),mat('6b4a1f'))
def dado():
    box((0,0,.45),(.85,.85,.85),mat('ffffff',.3),rot=(0,0,.5),bev=.12);k=mat('e3263a',.3);c,s=math.cos(.5),math.sin(.5)
    for a,b in((-.2,-.2),(.2,.2),(0,0),(-.2,.2),(.2,-.2)):x,y=a,-.43;ball((c*x-s*y,s*x+c*y,.45+b),(.075,.03,.075),k,rot=(0,0,.5))
    for a,b in((-.18,-.18),(0,0),(.18,.18)):x,y=-.43,a;ball((c*x-s*y,s*x+c*y,.45+b),(.03,.075,.075),k,rot=(0,0,.5))
    ball((0,0,.885),(.1,.1,.03),k)
def elefante():
    g=mat('9fb0c8',.7);ball((0,.25,.75),(.52,.62,.5),g);ball((0,-.4,1.05),(.4,.36,.38),g);[ball((s*.5,-.3,1.1),(.3,.08,.36),g,rot=(0,0,s*.4)) for s in(-1,1)];[ball((s*.5,-.36,1.08),(.2,.05,.25),mat('f3b6c0'),rot=(0,0,s*.4)) for s in(-1,1)]
    for i in range(8):ball((0,-.72-.05*math.sin(i*.5),.98-i*.1),.13-.006*i,g)
    ball((0,-.86,.2),(.09,.13,.08),g);occhi(-.72,1.15,.17);[cone((s*.27,y,.2),.15,.14,.4,g) for s in(-1,1) for y in(-.05,.55)]
def hamburger():
    ball((0,0,.2),(.55,.55,.2),mat('d9923f'));cone((0,0,.36),.57,.57,.14,mat('6b3a22'),bev=.05);cone((0,0,.47),.6,.6,.04,mat('ffc52e'),v=4,rot=(0,0,.4),bev=.01)
    [ball((.52*math.cos(i*.52),.52*math.sin(i*.52),.53),(.16,.16,.05),mat('5fae3f')) for i in range(12)];cone((0,0,.6),.5,.5,.09,mat('e3263a'));ball((0,0,.72),(.57,.57,.34),mat('e2a04c'));[ball((.4*math.cos(i*2.4)*(.3+.05*i),.4*math.sin(i*2.4)*(.3+.05*i),1.05-.012*i),(.04,.025,.02),mat('fff3df')) for i in range(12)]
def isola():
    ball((0,0,.05),(1.0,.8,.12),mat('3fb2ec',.2));ball((0,0,.12),(.7,.55,.26),mat('f0d28e'));t=mat('b07a48')
    for i in range(6):cone((.02*i*i*.4,0,.42+i*.17),.075,.065,.2,t,v=12,bev=0)
    for i in range(7):a=i*math.tau/7;ball((.2+.28*math.cos(a),.28*math.sin(a),1.42),(.3,.09,.04),mat('3fa64a'),rot=(0,.35,a))
def quadro():
    box((0,0,.62),(1.15,.1,.95),mat('c98a3a',.4),bev=.04);box((0,-.05,.62),(.93,.05,.73),mat('9fdcf5'),bev=.01);ball((.22,-.08,.8),(.1,.02,.1),mat('ffd34d'));ball((-.18,-.075,.36),(.3,.02,.18),mat('58b04c'));ball((.2,-.07,.32),(.26,.02,.14),mat('3f9b3a'))
def rana():
    g=mat('58c04c',.4);ball((0,0,.4),(.48,.42,.36),g);ball((0,-.12,.33),(.36,.33,.26),mat('d8f0b0'))
    for s in(-1,1):ball((s*.24,-.12,.76),.16,g);ball((s*.24,-.24,.79),.1,mat('ffffff'));ball((s*.24,-.32,.79),.055,mat('1d100c',.15));ball((s*.46,.05,.2),(.2,.3,.17),g);ball((s*.42,-.35,.06),(.17,.14,.05),g)
    tube([(-.25,-.41,.45),(-.1,-.46,.38),(.1,-.46,.38),(.25,-.41,.45)],.022,mat('2a5a24'))
def gatto():
    o=mat('f29a3f',.6);w=mat('fff3df');ball((0,.05,.38),(.32,.3,.38),o);ball((0,-.18,.36),(.19,.12,.25),w);ball((0,-.05,.95),(.4,.35,.34),o);ball((0,-.35,.85),(.17,.09,.12),w)
    for s in(-1,1):cone((s*.24,-.03,1.27),.14,0,.26,o,rot=(0,s*.25,0),bev=0);ball((s*.16,-.25,.07),(.12,.17,.08),w);[tube([(s*.14,-.42,.86+k*.04),(s*.42,-.42,.86+k*.09)],.01,mat('6b4a3a')) for k in(-1,1)]
    occhi(-.37,1.0,.15);ball((0,-.44,.9),(.04,.03,.03),mat('ff7f8c'));tube([(.2,.3,.15),(.55,.35,.2),(.6,.3,.6)],.07,o)
def torta():
    cone((0,0,.25),.62,.62,.4,mat('f7dca8'),bev=.06);cone((0,0,.46),.64,.64,.1,mat('ff8fc0'),bev=.04);cone((0,0,.66),.4,.4,.32,mat('fff3df'),bev=.05);cone((0,0,.83),.42,.42,.08,mat('ff8fc0'),bev=.03)
    [ball((.62*math.cos(i*.7),.62*math.sin(i*.7),.42),.07,mat('ffffff')) for i in range(9)]
    for x in(-.18,0,.18):cone((x,0,1.0),.03,.03,.28,mat('5fc4d8'),bev=0,v=10);ball((x,0,1.2),(.04,.04,.075),mat('ffb52e',.3,.5))
def uva():
    for r,(z,n,q) in enumerate(((1.0,6,.3),(.8,6,.32),(.6,5,.24),(.4,3,.14),(.22,1,0))):[ball((q*math.cos(i*math.tau/n+r),q*math.sin(i*math.tau/n+r),z),.165,mat('8a4fc8' if (i+r)%2 else '9d63da',.25)) for i in range(n)]
    ball((0,0,.95),.2,mat('8a4fc8',.25));tube([(0,0,1.1),(0,0,1.32),(.08,0,1.42)],.035,mat('6b4a1f'));ball((.22,0,1.25),(.24,.05,.14),mat('4a9c3d'),rot=(0,-.4,0))
SC=dict(ape=ape,banana=banana,dado=dado,elefante=elefante,hamburger=hamburger,isola=isola,quadro=quadro,rana=rana,gatto=gatto,torta=torta,uva=uva)
if __name__=='__main__':
    from PIL import Image
    W=Image.new('RGB',(11*150,150),'#9fd6ea')
    for i,(n,fn) in enumerate(SC.items()):
        reset();cam(.72,1.9,150);fn();bpy.context.scene.cycles.samples=8;bpy.context.scene.render.filepath=f'/home/claude/gioco/pr/x_{n}.png';bpy.ops.render.render(write_still=True);im=Image.open(f'/home/claude/gioco/pr/x_{n}.png');W.paste(im,(i*150,0),im)
    W.save('/home/claude/gioco/t.png')
