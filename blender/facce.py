from sara import *
from PIL import Image
s=sara(True);cam(1.62,1.5,120)
W=Image.new('RGBA',(600,120))
for i,(f,y) in enumerate((('normale',.35),('buona',.45),('monella',.45),('ops',.35),('felice',.3))):
    v=[o for o in s['g'][f] if not(f in('normale','ops','felice') and o.name.split('.')[0] in('Foglia','Picciolo'))]
    for o in s['allv']:o.hide_render=o not in v
    s['root'].rotation_euler=(0,0,y);shot('f');W.paste(Image.open(OUT+'f.png'),(i*120,0))
W.save('web4/facce.webp',quality=88)
