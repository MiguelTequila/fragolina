import bpy,math,bmesh,sys
from mathutils import Vector
OUT='/home/claude/gioco/spr/'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES';s.cycles.samples=20;s.cycles.use_denoising=True;s.cycles.max_bounces=4
    s.render.film_transparent=True;s.view_settings.view_transform='Standard'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('W');s.world=w;w.use_nodes=True
    b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    o=w.node_tree.nodes.get('World Output') or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(b.outputs[0],o.inputs[0])
    b.inputs[0].default_value=(.85,.9,1,1);b.inputs[1].default_value=.62
    for n,e,r,a in(('Sole',2.6,(math.radians(48),0,math.radians(-32)),.25),('Controluce',1.1,(math.radians(60),0,math.radians(150)),.3)):
        l=bpy.data.lights.new(n,'SUN');l.energy=e;l.angle=a;l.color=(1,.95,.87)
        o=bpy.data.objects.new(n,l);o.rotation_euler=r;s.collection.objects.link(o)
    c=bpy.data.cameras.new('Camera');c.type='ORTHO';o=bpy.data.objects.new('Camera',c);s.collection.objects.link(o);s.camera=o
    M.clear()
def cam(cz,scale,px,py=None,el=8):
    s=bpy.context.scene;o=s.camera;e=math.radians(el)
    o.location=(0,-10*math.cos(e),cz+10*math.sin(e));o.rotation_euler=(math.pi/2-e,0,0);o.data.ortho_scale=scale
    s.render.resolution_x=px;s.render.resolution_y=py or px
M={}
SEG=[(30,18),(18,12),(10,7)]
def mat(h,rough=.55,em=0):
    k=(h,rough,em)
    if k in M:return M[k]
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];c=[x/12.92 if x<.04 else((x+.055)/1.055)**2.4 for x in c]
    m=bpy.data.materials.new(h);m.use_nodes=True;b=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]
    b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    M[k]=m;return m
def fin(o,m,par,name):
    for p in o.data.polygons:p.use_smooth=True
    o.data.materials.append(m);o.name=name
    if par:o.parent=par
    return o
def ball(l,s,m,par=None,name='palla',rot=(0,0,0)):
    big=max(s) if not isinstance(s,(int,float)) else s;sg=SEG[0] if big>.3 else SEG[1] if big>.09 else SEG[2];bpy.ops.mesh.primitive_uv_sphere_add(segments=sg[0],ring_count=sg[1],location=l,rotation=rot);o=bpy.context.object
    o.scale=(s,s,s) if isinstance(s,(int,float)) else s;return fin(o,m,par,name)
def cone(l,r1,r2,d,m,par=None,name='cono',rot=(0,0,0),bev=.04,v=48):
    bpy.ops.mesh.primitive_cone_add(vertices=v,radius1=r1,radius2=r2,depth=d,location=l,rotation=rot);o=bpy.context.object
    fin(o,m,par,name)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;b.limit_method='ANGLE'
    return o
def box(l,s,m,par=None,name='box',rot=(0,0,0),bev=.05):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot);o=bpy.context.object;o.scale=s
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;return fin(o,m,par,name)
def tube(pts,r,m,par=None,name='linea'):
    c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.use_fill_caps=True
    sp=c.splines.new('NURBS');sp.points.add(len(pts)-1);sp.use_endpoint_u=True;sp.order_u=3
    for p,q in zip(sp.points,pts):p.co=(*q,1)
    o=bpy.data.objects.new(name,c);bpy.context.scene.collection.objects.link(o);c.materials.append(m)
    if par:o.parent=par
    return o
def empty(n,l,par=None):
    o=bpy.data.objects.new(n,None);o.location=l;o.empty_display_size=.1;bpy.context.scene.collection.objects.link(o)
    if par:o.parent=par
    return o
def shot(n):
    bpy.context.scene.render.filepath=OUT+n+'.png';bpy.ops.render.render(write_still=True)

def sara(solo=False):
    reset();cam(1.18,3.0,300)
    sk=mat('d99a6c',.6);hr=mat('241611',.4);wh=mat('ffffff',.3);ey=mat('1d100c',.15);pk=mat('ee7f72',.8);mt=mat('8a2c2c');gr=mat('3f9b3a')
    root=empty('SARA',(0,0,0));root.rotation_euler=(0,0,math.radians(47))
    body=empty('Corpo',(0,0,.5),root);head=empty('Testa',(0,0,.55),body)   # testa: pivot z=1.05
    g={'normale':[],'buona':[],'monella':[],'felice':[],'ops':[]}
    # testa (coordinate locali: centro faccia z=.5)
    ball((0,0,.5),(.56,.52,.53),sk,head,'Viso')
    for x in(-.55,.55):ball((x,.02,.45),(.08,.07,.1),sk,head,'Orecchio')
    h=ball((0,.05,.55),(.62,.6,.6),hr,head,'Capelli')
    bm=bmesh.new();bm.from_mesh(h.data)
    bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.co.y<-.12 and v.co.z<.42) or v.co.z<-.62],context='VERTS');bm.to_mesh(h.data);bm.free()
    sm=h.modifiers.new('s','SOLIDIFY');sm.thickness=.06
    ball((0,.33,.18),(.5,.26,.52),hr,head,'CapelliDietro')
    for i,x in enumerate((-.42,-.27,-.1,.08,.25,.41)):
        ball((x,-.44+abs(x)*.42,.74+(.0 if i%2 else .03)),(.12,.085,.18),hr,head,'Frangia',(math.radians(-14),math.radians(x*38),0))
    for x in(-.54,.54):ball((x,-.08,.33),(.1,.13,.34),hr,head,'Ciocca',(0,math.radians(-x*12),0))
    ball((0,-.535,.41),(.045,.04,.035),mat('c98558'),head,'Naso')
    for x in(-.32,.32):ball((x,-.43,.33),(.1,.035,.065),pk,head,'Guancia',(0,0,math.radians(x*110)))
    def eyes(ks):
        r=[]
        for x in(-.2,.2):
            r+=[ball((x,-.475,.5),(.088,.05,.125),ey,head,'Occhio',(0,0,math.radians(x*100))),ball((x+.03,-.525,.55),.03,wh,head,'Luce'),ball((x-.03,-.522,.455),.015,wh,head,'Luce')]
        for k in ks:g[k]+=r
    eyes(('normale','monella','ops'))
    for x in(-.2,.2):
        a=tube([(x-.1,-.49,.47),(x-.05,-.54,.56),(x+.05,-.54,.56),(x+.1,-.49,.47)],.022,ey,head,'OcchioFelice');g['felice'].append(a);g['buona'].append(a)
        s=1 if x>0 else -1
        a=tube([(x-.1,-.5,.67+(.0)),(x,-.53,.7),(x+.1,-.5,.67)],.017,hr,head,'Sopracciglio');[g[k].append(a) for k in('normale','felice','buona','ops')]
        g['monella'].append(tube([(s*.09,-.545,.6),(s*.2,-.54,.67),(s*.32,-.48,.73)],.027,hr,head,'SopraccigliaMonella'))
    a=tube([(-.12,-.515,.29),(-.06,-.54,.22),(.06,-.54,.22),(.12,-.515,.29)],.02,mt,head,'Sorriso');[g[k].append(a) for k in('normale','buona')]
    a=ball((0,-.475,.25),(.12,.045,.085),mt,head,'BoccaAperta');b=ball((0,-.525,.215),(.07,.025,.04),mat('f08a86'),head,'Lingua');g['felice']+=[a,b]
    g['monella'].append(tube([(-.13,-.51,.24),(-.04,-.545,.23),(.07,-.54,.25),(.15,-.51,.32)],.022,mt,head,'Ghigno'))
    g['ops'].append(ball((0,-.51,.24),(.06,.04,.08),mt,head,'BoccaOps'))
    # copricapo: fragola con foglie / coroncina
    for i in range(6):
        t=i*math.pi/3;o=ball((.17*math.cos(t),.05+.17*math.sin(t),1.13),(.16,.07,.035),gr,head,'Foglia',(0,math.radians(18),t));[g[k].append(o) for k in('normale','felice','ops')]
    o=tube([(0,.05,1.12),(0,.05,1.22),(.06,.05,1.29)],.03,gr,head,'Picciolo');[g[k].append(o) for k in('normale','felice','ops')]
    gold=mat('ffc52e',.25)
    for i in range(7):
        t=math.radians(200+i*140/6);z=.98+.13*math.sin(math.pi*i/6);p=(.42*math.cos(t),.05+.42*math.sin(t),z)
        g['buona']+=[cone((p[0],p[1],z+.05),.075,.0,.26,gold,head,'Punta',bev=0,v=16),ball((p[0],p[1],z+.2),.04,mat('ff6fa5',.2),head,'Gemma')]
    for x,y,rx,ry in((-.12,.1,20,-40),(.1,.2,45,25),(0,-.12,-35,8),(-.3,.25,40,-60),(.32,.1,10,62)):g['monella'].append(ball((x,y,1.1-abs(x)*.3),(.05,.05,.16),hr,head,'Ciuffo',(math.radians(-rx),math.radians(ry),0)))
    for c,ks in(('e3263a',('normale','felice','ops')),('ff8fc0',('buona',)),('8f1d2c',('monella',))):
        q=[ball((x,.63,.62),(.2,.07,.14),mat(c),head,'Fiocco',(0,math.radians(x*100),0)) for x in(-.19,.19)]+[ball((x,.61,.38),(.07,.05,.17),mat(c),head,'Nastro',(0,math.radians(-x*220),0)) for x in(-.09,.09)]+[ball((0,.67,.6),.085,mat('ffc52e',.25),head,'Nodo')]
        for k in ks:g[k]+=q
    # vestiti
    def dress(col,dot,ks,collar):
        r=[cone((0,0,.24),.46,.17,.68,mat(col),body,'Vestito',bev=.05),ball((0,0,.5),(.21,.17,.12),mat(col),body,'Busto')]
        for i in range(6):
            t=i*math.pi/3;r.append(ball((.13*math.cos(t),.13*math.sin(t),.57),(.12,.06,.03),mat(collar),body,'Colletto',(0,math.radians(25),t)))
        for row,(z,n) in enumerate(((.05,11),(.21,9),(.37,7))):
            rad=.46-(z+.1)/.68*.29+.005
            for i in range(n):
                t=(i+row*.5)*2*math.pi/n;r.append(ball((rad*math.cos(t),rad*math.sin(t),z),(.022,.022,.035),mat(dot),body,'Semino'))
        for k in ks:g[k]+=r
    dress('e3263a','ffe9a8',('normale','felice','ops'),'3f9b3a');dress('ff8fc0','ffffff',('buona',),'ffd9ec');dress('6d1526','a8394a',('monella',),'3a0d17')
    for x in(-1,1):
        for k,(dz,ry,sz) in enumerate(((.42,-35,.42),(.2,10,.3))):g['buona'].append(ball((x*.36,.3,dz),(sz*.75,.03,.17),mat('eaf6ff',.2,.25),body,'Ala',(0,math.radians(ry*x),math.radians(18*x))))
    L={}
    for s,x in(('S',-1),('D',1)):
        a=empty('Braccio'+s,(x*.19,0,.47),body);L['a'+s]=a
        ball((x*.03,0,-.15),(.075,.075,.2),sk,a,'Braccio',(0,math.radians(-x*10),0));ball((x*.06,0,-.34),.088,sk,a,'Mano')
        for col,ks in(('e3263a',('normale','felice','ops')),('ff8fc0',('buona',)),('6d1526',('monella',))):
            o=ball((0,0,-.02),(.125,.12,.12),mat(col),a,'Manica');[g[k].append(o) for k in ks]
        l=empty('Gamba'+s,(x*.15,0,.48),root);L['g'+s]=l
        ball((0,0,-.12),(.09,.09,.24),sk,l,'Gamba');ball((0,0,-.3),(.1,.1,.06),wh,l,'Calzino')
        ball((0,-.06,-.39),(.12,.19,.1),mat('e3263a',.25),l,'Scarpetta');ball((0,-.06,-.45),(.125,.2,.04),wh,l,'Suola')
    allv={o for v in g.values() for o in v}
    if solo:return dict(root=root,body=body,head=head,L=L,g=g,allv=allv)
    f=[0];names=[]
    def pose(n,form,z=0,lean=0,aS=0,aD=0,oS=0,oD=0,gS=0,gD=0,nod=0,tilt=0,yaw=47):
        f[0]+=1;fr=f[0];names.append(n);R=math.radians
        root.location=(0,0,z);root.rotation_euler=(0,0,R(yaw));body.rotation_euler=(R(lean),0,0);head.rotation_euler=(R(nod),R(tilt),0)
        L['aS'].rotation_euler=(R(aS),R(oS),0);L['aD'].rotation_euler=(R(aD),R(-oD),0);L['gS'].rotation_euler=(R(gS),0,0);L['gD'].rotation_euler=(R(gD),0,0)
        for o in(root,):o.keyframe_insert('location',frame=fr)
        for o in(root,body,head,*L.values()):o.keyframe_insert('rotation_euler',frame=fr)
        vis=set(g[form])
        for o in allv:
            o.hide_render=o.hide_viewport=o not in vis;o.keyframe_insert('hide_render',frame=fr);o.keyframe_insert('hide_viewport',frame=fr)
        bpy.context.scene.timeline_markers.new(n,frame=fr)
    for form in('normale','buona','monella'):
        for i in range(8):
            t=i*math.pi/4;s=math.sin(t);k=1.15 if form=='monella' else 1
            pose(f'{form}{i}',form,z=.09*abs(math.cos(t)),lean=-9*k if form!='buona' else -4,aS=-55*s*k,aD=55*s*k,oS=18,oD=18,gS=55*s*k,gD=-55*s*k,nod=5,tilt=3*s)
        pose(form+'_salto',form,z=.1,lean=-6,aS=20,aD=-20,oS=98,oD=98,gS=-45,gD=38,nod=-6)
    pose('ops','ops',z=.05,lean=14,aS=-30,aD=-30,oS=75,oD=75,gS=-35,gD=-15,nod=10)
    pose('ferma','normale',oS=22,oD=22,yaw=22)
    for i in range(4):pose(f'saluto{i}','felice',z=[0,.06,.1,.06][i],oS=100,oD=[92,108,120,108][i],tilt=[-5,0,5,0][i],yaw=15)
    s=bpy.context.scene;s.frame_start=1;s.frame_end=f[0]
    return names
if __name__=='__main__':
    names=sara();s=bpy.context.scene
    only=sys.argv[1:] 
    for i,n in enumerate(names):
        if only and n not in only:continue
        s.frame_set(i+1);shot('s_'+n)
    if not only:
        s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath='/home/claude/gioco/Sara Fragolina.blend')
