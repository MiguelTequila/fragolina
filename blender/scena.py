from cose import *
import os
S=sara(True);root,body,head,L,g,allv=[S[k] for k in('root','body','head','L','g','allv')]
sc=bpy.context.scene;R=math.radians
sc.render.film_transparent=False;sc.render.resolution_x=800;sc.render.resolution_y=450;sc.render.fps=24;sc.cycles.samples=8;sc.render.use_persistent_data=True;sc.cycles.max_bounces=2
sc.frame_start=1;sc.frame_end=288
bg=[n for n in sc.world.node_tree.nodes if n.type=='BACKGROUND'][0];bg.inputs[0].default_value=(.3,.68,.95,1);bg.inputs[1].default_value=.95
def coll(n):
    c=bpy.data.collections.new(n);sc.collection.children.link(c);return c
CS,CA,CO=coll('Sara'),coll('Ambiente'),coll('Oggetti')
def mv(o,c):
    for k in list(o.users_collection):k.objects.unlink(o)
    c.objects.link(o)
for o in [root]+list(root.children_recursive):mv(o,CS)
T={}
def tpl(n,fn):
    before=set(sc.objects);fn();new=[o for o in sc.objects if o not in before]
    bpy.ops.object.select_all(action='DESELECT')
    for o in new:o.select_set(True)
    bpy.context.view_layer.objects.active=new[0];bpy.ops.object.convert(target='MESH');new=[o for o in sc.objects if o not in before]
    bpy.context.view_layer.objects.active=new[0];bpy.ops.object.join();o=bpy.context.view_layer.objects.active;bpy.ops.object.transform_apply(location=True,rotation=True,scale=True);T[n]=o.data;o.data.name=n;bpy.data.objects.remove(o)
for n,fn in(('Fragola',fragola),('Fagiolo',fagiolo),('Grata',grata),('Vaso',vaso),('Sasso',sasso),('Coniglio',coniglio),('Casetta',casa),('Albero',albero),('Cespuglio',cespuglio),('Steccato',steccato),('Girasole',girasole)):tpl(n,fn)
def put(n,x,y,z=0,s=1,rz=0,c=CO):
    o=bpy.data.objects.new(n,T[n]);o.location=(x,y,z);o.scale=(s,s,s);o.rotation_euler=(0,0,rz);c.objects.link(o);return o
V=4.6;Y=lambda f:-V*(f-1)/24
END=Y(244)
o=box((0,END/2,-.1),(140,220,.2),mat('58b04c',.95),name='Prato',bev=0);mv(o,CA)
o=box((0,END/2,-.03),(3.6,110,.08),mat('f0cf94',.95),name='Sentiero',bev=.03);mv(o,CA)
random.seed(8)
for i in range(60):o=ball((random.uniform(-1.6,1.6),random.uniform(END-20,14),.0),(random.uniform(.08,.2),random.uniform(.08,.16),.025),mat('dcb274',.95),name='Sassolino');mv(o,CA)
for i in range(-10,32):
    for x in(-2.3,2.3):
        y=-i*2;
        if y<END-1 or(x>0 and END-2<y<END+7):continue
        put('Steccato',x,y,0,1,math.pi/2,CA)
for i in range(-6,24):
    for sx in(-1,1):
        y=-i*2.9+random.uniform(-.8,.8)
        if sx>0 and END-4<y<END+9:continue
        put('Albero',sx*random.uniform(5,8.5),y,0,random.uniform(.85,1.25),random.uniform(-.5,.5),CA)
        put(random.choice(('Cespuglio','Girasole','Cespuglio')),sx*random.uniform(3.1,4),y+1.3,0,random.uniform(.8,1.05),sx*-.6,CA)
for i in range(16):
    a=i*math.tau/16;o=ball((62*math.cos(a),END/2+80*math.sin(a),-3),(20,20,random.uniform(8,14)),mat(random.choice(('7cc97a','8fd48a','6dbd70')),.95),name='Collina');mv(o,CA)
for i in range(9):
    a=i*math.tau/9+.3;q=(48*math.cos(a),END/2+62*math.sin(a),random.uniform(15,22))
    for d,rr in((-3,2.2),(0,3),(3,2.3)):o=ball((q[0]+d*math.sin(a),q[1]+d*math.cos(a),q[2]),(rr,rr,rr*.75),mat('ffffff',1,.35),name='Nuvola');mv(o,CA)
for l in(o for o in sc.objects if o.type=='LIGHT'):l.data.energy*=1.15
put('Casetta',4.9,END+4.2,0,1.3,-.35,CA)
def key(o,f,**k):
    for a,v in k.items():setattr(o,a,v);o.keyframe_insert(a,frame=f)
def eat(o,f):
    key(o,1,hide_render=False,hide_viewport=False);key(o,f-3,scale=(o.scale[0],)*3);key(o,f,hide_render=True,hide_viewport=True,scale=(.1,.1,.1))
    key(o,f-1,hide_render=False,hide_viewport=False)
put('Grata',0,Y(58),.02)
for i,f in enumerate((78,84,90,96,102)):
    o=put('Fragola',0,Y(f)-.35,.75,.7,.4);eat(o,f)
eat(put('Fagiolo',0,Y(160)-.4,.65,1,0),160)
v=put('Vaso',0,Y(184)-.5,0,.95)
key(v,183,location=v.location,rotation_euler=(0,0,0))
for k in range(1,26):t=k/24;key(v,183+k,location=(3.5*t+.3,Y(184)-.5-5*t,5.5*t-7*t*t if t<.75 else 0),rotation_euler=(-7*min(t,.75),4*min(t,.75),0))
eat(put('Fragola',0,Y(214)-.35,.75,.9,.4),214)
def form(f):return 'normale' if f<104 else 'buona' if f<160 else 'monella' if f<214 else 'normale' if f<246 else 'felice'
jumps=((50,68,1.35),(118,146,1.9))
last=None;cam_=sc.camera;cam_.data.type='PERSP';cam_.data.lens=40
for f in range(1,289):
    fm=form(f);z=0;rz=0;y=Y(min(f,244));ph=(f/12)*math.tau;k=1.15 if fm=='monella' else 1;s=math.sin(ph)
    p=dict(b=(-9*k,0),h=(5,3*s),aS=(-55*s*k,18),aD=(55*s*k,18),gS=55*s*k,gD=-55*s*k);z=.09*abs(math.cos(ph))
    for a,b,h in jumps:
        if a<=f<=b:u=(f-a)/(b-a);z=h*4*u*(1-u);p=dict(b=(-6,0),h=(-6,0),aS=(20,98),aD=(-20,98),gS=-45,gD=38)
    if f>=246:
        w=math.sin((f-246)*.55);z=.22*abs(math.sin((f-246)*.27));p=dict(b=(0,0),h=(0,6*w),aS=(0,100),aD=(0,106+14*w),gS=0,gD=0)
    pop=1
    for c in(104,160,214,246):
        if 0<=f-c<8:u=(f-c)/8;pop=1+.28*math.sin(u*math.pi)
        if 0<=f-c<10 and c in(104,):rz=math.tau*(f-c)/10
    key(root,f,location=(0,y,z),rotation_euler=(0,0,rz),scale=(pop,)*3);key(body,f,rotation_euler=(R(p['b'][0]),0,0));key(head,f,rotation_euler=(R(p['h'][0]),R(p['h'][1]),0))
    key(L['aS'],f,rotation_euler=(R(p['aS'][0]),R(p['aS'][1]),0));key(L['aD'],f,rotation_euler=(R(p['aD'][0]),-R(p['aD'][1]),0));key(L['gS'],f,rotation_euler=(R(p['gS']),0,0));key(L['gD'],f,rotation_euler=(R(p['gD']),0,0))
    if fm!=last:
        vis=set(g[fm])
        for o in allv:key(o,f,hide_render=o not in vis,hide_viewport=o not in vis)
        last=fm;sc.timeline_markers.new(fm,frame=f)
    u=(f-1)/287;e=u*u*(3-2*u);C=Vector((3.4-6.0*e,y-7.3,2.1+.5*math.sin(u*math.pi)));
    cam_.location=C;cam_.keyframe_insert('location',frame=f);cam_.rotation_mode='QUATERNION';cam_.rotation_quaternion=(Vector((0,y+.4,1.25+z*.7))-C).to_track_quat('-Z','Y');cam_.keyframe_insert('rotation_quaternion',frame=f)
for x in(-1.35,1.35):
    b=put('Coniglio',x,END+.1,0,.8,0)
    for f in range(1,289):b.location.z=.35*abs(math.sin(f*.22+x));b.keyframe_insert('location',index=2,frame=f)
if __name__=='__main__':
    sc.frame_set(1);sc.render.resolution_x=1920;sc.render.resolution_y=1080;sc.cycles.samples=64;bpy.ops.wm.save_as_mainfile(filepath='/home/claude/gioco/Fragolina - Il giardino.blend')
    sc.render.image_settings.color_mode='RGB';sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=94
    import time
    sc.render.resolution_x=800;sc.render.resolution_y=450;sc.cycles.samples=8
    fs=[int(x) for x in sys.argv[1:]] or [*range(1,289,2)]
    for f in fs:
        if os.path.exists(f'/home/claude/gioco/film/{f:04}.jpg') and len(sys.argv)<2:continue
        t=time.time();sc.frame_set(f);sc.render.filepath=f'/home/claude/gioco/film/{f:04}.jpg';bpy.ops.render.render(write_still=True);print('T',f,round(time.time()-t,1),flush=True)
