import sara as _s
_s.SEG[:]=[(24,14),(14,9),(8,6)]
from alti import *
import array,base64,json
buf=bytearray();IDX={};TX={}
def add(name,objs):
    dg=bpy.context.evaluated_depsgraph_get();P=[];N=[];C=[];I=[];pal=[]
    for o in objs:
        e=o.evaluated_get(dg);m=e.to_mesh();m.calc_loop_triangles();X=o.matrix_basis;Q=X.to_3x3().inverted().transposed();ms=[s.material.name[:6] for s in o.material_slots] or [o.data.materials[0].name[:6]];flip=X.determinant()<0
        seen={}
        for t in m.loop_triangles:
            c=ms[min(t.material_index,len(ms)-1)]
            if c not in pal:pal.append(c)
            q=[]
            for v in t.vertices:
                k=(v,c)
                if k not in seen:
                    seen[k]=len(P)//3;p=X@m.vertices[v].co;n=(Q@m.vertices[v].normal).normalized();P.extend((p.x,p.z,-p.y));N.extend((n.x,n.z,-n.y));C.append(pal.index(c))
                q.append(seen[k])
            I.extend(q[::-1] if flip else q)
        e.to_mesh_clear()
    mx=max(abs(x) for x in P);nv=len(C);assert nv<65536
    def put(a):
        while len(buf)%4:buf.append(0)
        o=len(buf);buf.extend(a.tobytes());return o
    IDX[name]=[nv,len(I),round(mx,5),put(array.array('h',[round(x/mx*32767) for x in P])),put(array.array('b',[round(x*127) for x in N])),put(array.array('B',C)),put(array.array('H',I)),''.join(pal)]
HAT=('Foglia','Picciolo','Fiocco','Nastro','Nodo')
def isn(o):return o.name.split('.')[0] in HAT
def fresh():
    s=sara(True)
    for o in s['allv']:o.hide_viewport=o.hide_render=False
    bpy.context.view_layer.update();return s
def kids(s,e,f):return [o for o in e.children if o.type!='EMPTY' and(o not in s['allv'] or o in s['g'][f])]
s=fresh()
for f in s['g']:
    k=kids(s,s['head'],f);base=f in('normale','felice','ops')
    add(f+'_testa',[o for o in k if not(base and isn(o))])
    if f=='normale':add('fragolina_cap',[o for o in k if isn(o)])
for f,n in(('normale','fragolina'),('buona','buona'),('monella','monella')):
    add(n+'_corpo',kids(s,s['body'],f))
    for p in('aS','aD','gS','gD'):add(n+'_'+p,kids(s,s['L'][p],f))
for n,(fn,man,sca) in SK.items():
    s=fresh();old=set(s['head'].children)|set(s['body'].children);fn(s['head'],s['body']);bpy.context.view_layer.update()
    add(n+'_cap',[o for o in s['head'].children if o not in old]);add(n+'_corpo',[o for o in s['body'].children if o not in old and o.type!='EMPTY'])
    for p in('aS','aD','gS','gD'):
        k=kids(s,s['L'][p],'normale')
        for o in k:
            b=o.name.split('.')[0]
            if b=='Manica':o.data.materials[0]=mat(man)
            if b=='Scarpetta':o.data.materials[0]=mat(sca,.25)
        add(n+'_'+p,k)
for n,fn in[(p[0],p[1]) for p in VECCHI]+[('steccato',steccato),('lampione',lampione),('girasole',girasole)]+list(N.items())+list(SC.items())+list(AN.items())+list(MASC.items())+list(ALTI.items()):
    reset();fn();bpy.context.view_layer.update();add(n,[o for o in bpy.context.scene.objects if o.type in('MESH','CURVE')])
import os
os.makedirs('web4',exist_ok=True)
open('web4/models.js','w').write('window.MODELS={i:'+json.dumps(IDX,separators=(',',':'))+',b:"'+base64.b64encode(bytes(buf)).decode()+'"};\n')
print(len(buf),len(IDX),max((v[1]//3,k) for k,v in IDX.items()))
