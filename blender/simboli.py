from animali import *
def masc_corpo():
    """il maialino di Sara: sciarpa a fragola e cappellino di foglie; i piedi sono a parte per farlo correre"""
    b=set(bpy.context.scene.objects);maialino()
    for o in list(set(bpy.context.scene.objects)-b):
        if abs(o.location.z-.07)<.001 and abs(abs(o.location.x)-.17)<.001:bpy.data.objects.remove(o)
    r=mat('e3263a',.4);ring(.24,.085,.7,r,l=(0,-.02));ball((.17,-.33,.52),(.09,.05,.19),r,rot=(0,-.25,0))
    for i in range(9):t=-math.pi*.95+i*math.pi*.9/8;ball((.32*math.cos(t),-.02+.32*math.sin(t),.71),(.018,.018,.028),mat('ffe9a8'))
    for x,z in((.15,.58),(.2,.5),(.17,.42)):ball((x,-.382,z),(.014,.01,.022),mat('ffe9a8'))
    for i in range(6):t=i*math.pi/3;ball((.13*math.cos(t),-.03+.13*math.sin(t),1.3),(.13,.06,.03),mat('3f9b3a'),rot=(0,.35,t))
    tube([(0,-.03,1.29),(0,-.03,1.38),(.05,-.03,1.44)],.025,mat('3f9b3a'))
def masc_piede():ball((0,-.03,0),(.13,.2,.085),mat('ff9cb5',.75))
def mascotte():
    masc_corpo()
    for s in(-1,1):ball((s*.17,-.22,.07),(.13,.2,.085),mat('ff9cb5',.75))
MASC=dict(masc_corpo=masc_corpo,masc_piede=masc_piede)
# ---- simboli del menu
def gr(fn,x=0,y=0,z=0,k=1,rz=0,ry=0):
    sc=bpy.context.scene;b=set(sc.objects);fn();e=bpy.data.objects.new('g',None);sc.collection.objects.link(e)
    for o in set(sc.objects)-b-{e}:
        if not o.parent:o.parent=e
    e.location=(x,y,z);e.scale=(k,k,k);e.rotation_euler=(0,ry,rz)
def matita():
    r=lambda:(cone((0,0,.75),.13,.13,.9,mat('ffc52e',.4),v=6,bev=.01),cone((0,0,.18),.02,.13,.25,mat('f3d3a0'),v=6,bev=0),cone((0,0,.07),.0,.03,.07,mat('33241f'),v=8,bev=0),cone((0,0,1.23),.135,.135,.08,mat('b9c2cc',.2),v=20,bev=.01),ball((0,0,1.32),(.13,.13,.12),mat('ff7f9f')))
    gr(r,-.42,0,.1,1,0,.6)
def libro():
    for s in(-1,1):box((s*.42,0,.42),(.8,.1,.95),mat('2f7fd6',.4),rot=(0,0,s*.28),bev=.03);box((s*.41,-.09,.44),(.74,.08,.86),mat('ffffff'),rot=(0,0,s*.28),bev=.02)
    for s,c in((-1,'e3263a'),(1,'2f9a48')):
        for z in(.68,.5,.32):box((s*.42,-.19-abs(.0),z),(.46,.02,.055),mat(c),rot=(0,0,s*.28),bev=.005)
def scuola_():libro();gr(matita,.62,-.35,.0,.85)
def livelli_():
    ball((0,0,.12),(.85,.5,.3),mat('58b04c',.8));ball((-.38,.05,.2),(.42,.4,.32),mat('6cc05c',.8));tube([(-.7,-.42,.14),(-.2,-.46,.27),(.1,-.36,.36),(.18,-.1,.45)],.07,mat('f0cf94'))
    cone((.2,0,.9),.04,.04,1.1,mat('ffffff'),v=12,bev=0);me=bpy.data.meshes.new('b');me.from_pydata([(0,-.02,1.42),(0,-.02,.95),(.62,-.02,1.18),(0,.02,1.42),(0,.02,.95),(.62,.02,1.18)],[],[(0,1,2),(5,4,3),(0,2,5,3),(1,4,5,2),(0,3,4,1)]);o=bpy.data.objects.new('b',me);me.materials.append(mat('e3263a',.4));o.location=(.22,0,0);bpy.context.scene.collection.objects.link(o)
def vestito_():
    e=empty('v',(0,0,.35));abito(e,'e3263a','ffe9a8',.026,'3f9b3a');[ball((s*.2,0,.44),(.13,.12,.12),mat('e3263a'),e) for s in(-1,1)];tube([(-.3,0,.98),(0,0,1.12),(.3,0,.98)],.022,mat('c98a3a'));tube([(0,0,1.12),(0,0,1.22),(.08,0,1.3),(.0,0,1.36),(-.07,0,1.32)],.018,mat('8d949e',.2))
def animali_():gr(coniglio,-.42,.1,0,.78,.1);gr(gatto,.42,-.1,0,.82,-.1)
def valori_():gr(fragola,-.45,0,.2,1.05,0,-.12);gr(fagiolo,.45,-.1,.0,1.0,0,.1)
def razzo():
    def r():
        ball((0,0,.85),(.3,.3,.72),mat('ffffff',.3));o=ball((0,0,.86),(.306,.306,.725),mat('e3263a',.3));bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<.5],context='VERTS');bm.to_mesh(o.data);bm.free()
        ring(.13,.035,.95,mat('ffc52e',.2),l=(0,-.27),rot=(math.pi/2,0,0));ball((0,-.255,.95),(.12,.05,.12),mat('6fc4f0',.1))
        for a in(0,2.1,4.2):ball((.33*math.sin(a),.33*math.cos(a),.36),(.09,.17,.24),mat('e3263a',.3),rot=(0,0,-a))
        ball((0,0,.12),(.19,.19,.3),mat('ff8a2b',.5,.5));ball((0,-.03,.17),(.11,.17,.18),mat('ffe05c',.5,.7))
    gr(r,-.45,0,.02,1,0,.6)
def ciliegio():
    tube([(0,0,0),(0,0,1.2),(.05,0,2)],.17,mat('8a5a34',.8))
    for l,s in(((0,0,2.6),.95),((-.65,.1,2.2),.65),((.68,.05,2.25),.68),((.1,-.3,3.2),.65)):ball(l,s,mat('ffa3c7',.85))
IC=[('scuola',scuola_,.55,1.9),('livelli',livelli_,.68,1.95),('vestiti',vestito_,.82,1.5),('animali',animali_,.68,1.85),('valori',valori_,.72,1.95),('v0',tartaruga,.5,1.4),('v1',coniglio,.85,1.9),('v2',cavallo,.75,1.7),('v3',razzo,.78,1.8),('matita',matita,.75,1.6),
 ('m0',girasole,.95,1.9),('m1',funghi,.62,1.7),('m2',neve,.82,1.8),('m3',palma,1.75,3.8),('m4',mucca,.78,1.9),('m5',cupcake,.6,1.35),('m6',ciliegio,2,4.1),('m7',cactus,.9,1.95),('m8',luna,.5,1.15),('m9',arcobaleno,2.3,10.6),
 ('fragola',fragola,.57,1.45),('zucca',zucca,.5,1.3),('ape',ape,.68,1.5),('gallina',gallina,.68,1.55),('gatto',gatto,.72,1.65),('torta',torta,.62,1.45),('mascotte',mascotte,.72,1.62)]
if __name__=='__main__':
    from PIL import Image
    C=128;n=len(IC)+12;W=Image.new('RGBA',(10*C,((n+9)//10)*C));p='/home/claude/gioco/pr/i.png'
    def fine(i):bpy.context.scene.cycles.samples=16;bpy.context.scene.render.filepath=p;bpy.ops.render.render(write_still=True);W.paste(Image.open(p),(i%10*C,i//10*C))
    for i,(k,fn,z,h) in enumerate(IC):reset();cam(z,h,C);fn();fine(i)
    H=('Foglia','Picciolo','Fiocco','Nastro','Nodo','Vestito','Busto','Colletto','Semino')
    for j,k in enumerate(['fragolina','ape','mirtillo','coccinella','anguria','natale','gattina','pirata','unicorno','super','astronauta','regina']):
        s=sara(True);cam(1.42,2.62,C);b=lambda o:o.name.split('.')[0]
        for o in s['allv']:o.hide_render=not(o in s['g']['normale'] and(k=='fragolina' or b(o) not in H))
        if k!='fragolina':
            SK[k][0](s['head'],s['body'])
            for L in s['L'].values():
                for o in L.children:
                    if b(o)=='Manica':o.data.materials[0]=mat(SK[k][1])
                    if b(o)=='Scarpetta':o.data.materials[0]=mat(SK[k][2],.25)
        s['root'].rotation_euler=(0,0,.35);fine(len(IC)+j)
    W.save('/home/claude/gioco/web4/icone.webp',quality=86);B=Image.new('RGB',W.size,'#fff4d9');B.paste(W,(0,0),W);B.save('/home/claude/gioco/t.png');print([k[0] for k in IC])
