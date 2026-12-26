from animali import *
s=sara(True)
for o in s['allv']:o.hide_render=o not in s['g']['felice']
R=math.radians;s['root'].rotation_euler=(0,0,R(8));s['L']['aS'].rotation_euler=(0,R(100),0);s['L']['aD'].rotation_euler=(0,-R(112),0);s['head'].rotation_euler=(0,R(4),0);s['root'].location=(1.7,-.4,.0);s['root'].scale=(1.25,)*3
sc=bpy.context.scene;sc.render.film_transparent=False;bg=[n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.16,.52,.86,1);bg.inputs[1].default_value=.95
def g(fn,x,y,k,rz=0,z=0):
    b=set(sc.objects);fn();e=bpy.data.objects.new('g',None);sc.collection.objects.link(e)
    for o in set(sc.objects)-b-{e}:
        if not o.parent:o.parent=e
    e.location=(x,y,z);e.scale=(k,k,k);e.rotation_euler=(0,0,rz)
box((0,20,-.1),(160,90,.2),mat('58b04c',.95),bev=0);box((1.7,20,-.03),(4.4,70,.08),mat('f0cf94',.95),bev=.03)
for a in((maialino,3.15,-.7,.8,-.2),(gatto,.15,-.8,.8,.2),(volpe,4.45,.1,.85,-.3),(coniglio,-1.1,.0,.85,.25),(gallina,-2.35,-.7,.75,.35),(cane,5.6,-.8,.85,-.35),(papera,-3.7,-.1,.75,.4),(mucca,7.2,1.6,1.3,-.5),(leone,6.8,-.5,.85,-.4),(rana,-5.0,-.9,.7,.4),(elefante,-6.2,1.6,1.35,.4),(gufo,-7.0,-.5,.75,.4)):g(*a)
g(casa,5.6,8,1.7,-.25)
for x,y,k in((-9,6,1.3),(-6,10,1.4),(-2.6,12,1.2),(-12,9,1.5),(10,7,1.4),(13,10,1.5),(8.8,12,1.3),(-9.5,14,1.4),(-4.5,17,1.5),(-.8,20,1.4),(15,5,1.4),(-14,5,1.5)):g(albero,x,y,k,x)
for x,y in((-4.4,4),(-7.6,3.6),(8.6,4),(-1.2,5.5)):g(girasole,x,y,1.1)
for x,y in((-9.6,2.6),(10,2.6),(-2.4,8)):g(cespuglio,x,y,1.3)
for i in range(9):
    for x in(-.9,4.3):g(steccato,x,3.4+i*2,1,math.pi/2)
for x,y,z,k in((-22,60,-6,18),(4,70,-8,20),(30,60,-6,18),(-44,56,-6,20),(50,58,-6,20)):ball((x,y,z),(k,k,k*.9),mat('7cc97a',.95))
for x,z in((-17,17),(3,20),(22,16),(-34,21)):
    for d,q in((-2.6,2),(0,2.7),(2.7,2.1)):ball((x+d,50,z+(q-2)),(q,q,q*.75),mat('ffffff',1,.3))
c=sc.camera;c.data.type='PERSP';c.data.lens=34;C=Vector((.4,-9.6,2.5));c.location=C;c.rotation_mode='QUATERNION';c.rotation_quaternion=(Vector((.4,0,2.55))-C).to_track_quat('-Z','Y')
sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.cycles.samples=int(sys.argv[1]);sc.render.resolution_percentage=int(sys.argv[2]);sc.render.filepath='/home/claude/gioco/pr/cop.png';bpy.ops.render.render(write_still=True)
