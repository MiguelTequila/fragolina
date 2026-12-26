from animali import *
from PIL import Image
def sc_(forma,yaw,armi,extra,out,px=360,cz=1.25,w=3.1):
    s=sara(True);cam(cz,w,px)
    for o in s['allv']:o.hide_render=o not in s['g'][forma]
    s['root'].rotation_euler=(0,0,yaw);R=math.radians;a,b=armi
    s['L']['aS'].rotation_euler=(R(a[0]),R(a[1]),0);s['L']['aD'].rotation_euler=(R(b[0]),-R(b[1]),0);s['root'].location.x=-.45 if extra else 0
    if extra:extra()
    bpy.context.scene.cycles.samples=24;bpy.context.scene.render.filepath='/home/claude/gioco/pr/'+out;bpy.ops.render.render(write_still=True)
def grp(fn,x,y,s,z=0):
    b=set(bpy.context.scene.objects);fn();e=bpy.data.objects.new('g',None);bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.context.scene.objects)-b-{e}:
        if not o.parent:o.parent=e
    e.location=(x,y,z);e.scale=(s,s,s)
sc_('buona',.3,((0,30),(0,75)),lambda:(grp(coniglio,.75,-.2,.72),grp(fragola,-1.25,-.3,.55,.9)),'v0.png')
def rotto():grp(vaso,.85,-.1,.7);[ball((.5+.3*math.sin(i*2),-.7,.05+.05*(i%3)),.07,mat('d2683c')) for i in range(6)];grp(fagiolo,-1.25,-.3,.6,.9)
sc_('monella',.35,((-20,70),(-20,70)),rotto,'v1.png')
W=Image.new('RGBA',(720,360));[W.paste(Image.open(f'/home/claude/gioco/pr/v{i}.png'),(i*360,0)) for i in(0,1)];W.save('web4/valori.webp',quality=88)
s=sara(True);cam(1.63,1.75,512)
for o in s['allv']:o.hide_render=o not in s['g']['felice']
s['root'].rotation_euler=(0,0,.28);bpy.context.scene.cycles.samples=32;bpy.context.scene.render.filepath='/home/claude/gioco/pr/ic.png';bpy.ops.render.render(write_still=True)
i=Image.open('/home/claude/gioco/pr/ic.png');B=Image.new('RGBA',(512,512),'#ffd34d');k=i.resize((440,440));B.paste(k,(36,62),k);B.convert('RGB').save('icona-512.png');B.resize((192,192)).convert('RGB').save('icona-192.png')
