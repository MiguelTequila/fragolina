from simboli import *
def pali(c,h=2.0,r=.075):
    for s in(-1,1):cone((s*.7,0,h/2),r,r*.9,h,mat(c,.7),v=14,bev=.02);cone((s*.7,0,.06),.15,.13,.12,mat(c,.7),v=14,bev=.02)
def alto_ramo():
    pali('7a4f2e',1.75);b=mat('8a5a34',.8);cone((0,0,1.55),.19,.17,1.75,b,rot=(0,math.pi/2,0),v=20,bev=.03);[cone((s*.885,0,1.55),.14,.14,.03,mat('e2b57e'),rot=(0,math.pi/2,0),bev=0) for s in(-1,1)]
    [ball((x,-.05,1.55+.17*d),(.24,.2,.15),mat(c,.85)) for x,d,c in((-.5,1,'5fae3f'),(-.1,1.1,'4a9c3d'),(.35,1,'5fae3f'),(.62,.9,'4a9c3d'))];[ball((x,-.2,1.62),.05,mat('e3263a',.3)) for x in(-.4,.0,.45)]
    [ball((x,-.05,1.31),(.05,.05,.14),mat('5fae3f')) for x in(-.4,.1,.48)]
def alto_sbarra():
    pali('ffffff',1.85);box((0,0,1.52),(1.6,.12,.34),mat('ffffff',.3),bev=.04);[box((x,-.005,1.52),(.17,.125,.345),mat('e3263a',.3),rot=(0,.45,0),bev=.01) for x in(-.55,-.18,.18,.55)];[ball((s*.7,0,1.9),.12,mat('ffc52e',.3,.4)) for s in(-1,1)]
def alto_festa():
    pali('ff8fc0',1.95);[ball((s*.7,0,2.0),.13,mat('ffc52e',.3)) for s in(-1,1)]
    tube([(-.7,0,1.9),(0,0,1.72),(.7,0,1.9)],.025,mat('ffffff'));box((0,0,1.5),(1.42,.07,.36),mat('6fc4f0',.5),bev=.03);[star((x,-.045,1.5),.13,mat(c,.3),.015) for x,c in((-.45,'ffc52e'),(0,'ff5fa2'),(.45,'ffc52e'))]
    [cone((x,0,1.24),.1,0,.18,mat(c),rot=(math.pi,0,0),v=4,bev=0) for x,c in((-.54,'e3263a'),(-.27,'ffc52e'),(0,'58c46a'),(.27,'ff8fc0'),(.54,'e3263a'))]
def alto_neve():
    pali('8fb8dc',1.75);box((0,0,1.55),(1.65,.24,.28),mat('a9dcf7',.1),bev=.07);[ball((x,0,1.72),(.27,.17,.1),mat('ffffff',.8)) for x in(-.6,-.2,.2,.6)];[cone((x,0,1.33),.055,0,h,mat('d5f0ff',.08),rot=(math.pi,0,0),v=10,bev=0) for x,h in((-.55,.2),(-.3,.28),(-.05,.18),(.22,.27),(.5,.2))]
ALTI=dict(alto_ramo=alto_ramo,alto_sbarra=alto_sbarra,alto_festa=alto_festa,alto_neve=alto_neve)
if __name__=='__main__':
    from PIL import Image
    W=Image.new('RGB',(1000,250),'#9fd6ea')
    for i,(k,f) in enumerate(ALTI.items()):reset();cam(1.0,2.3,250);f();bpy.context.scene.cycles.samples=10;bpy.context.scene.render.filepath='/home/claude/gioco/pr/z.png';bpy.ops.render.render(write_still=True);z=Image.open('/home/claude/gioco/pr/z.png');W.paste(z,(i*250,0),z)
    W.save('/home/claude/gioco/t.png')
