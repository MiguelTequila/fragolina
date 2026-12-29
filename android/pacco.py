"""python3 pacco.py N  -> prepara i file dell'app (versione N) e la copia per gli aggiornamenti nel sito"""
import sys,os,shutil,hashlib,re
N=int(sys.argv[1]);G='/home/claude/gioco/';A='/home/claude/app/assets/';S=G+'sito/app/'
shutil.rmtree(A,ignore_errors=True);os.makedirs(A);shutil.rmtree(S,ignore_errors=True);os.makedirs(S)
comuni=['gioco.js','models.js','models2.js','models3.js','models4.js','valori_a.webp','valori_e.webp','parole.webp','adesivi.webp','nanna.webp','riposo.webp',*[f'd{i:02d}.webp' for i in range(30)],'voce.js','facce.webp','valori.webp','animali.webp','icone.webp','quadri.webp','valori_c.webp','vacanza.webp']
for f in comuni:shutil.copy(G+'web4/'+f,A+f)
F=G+'nm/node_modules/@fontsource/';shutil.copy(F+'lilita-one/files/lilita-one-latin-400-normal.woff2',A+'lilita.woff2')
for w in(700,900):shutil.copy(F+f'nunito/files/nunito-latin-{w}-normal.woff2',A+f'nunito{w}.woff2')
shutil.copy(G+'nm/node_modules/three/build/three.min.js',A+'three.js')
h=open(G+'web4/index.html').read()
h,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>',"<style>@font-face{font-family:'Lilita One';src:url(lilita.woff2)}@font-face{font-family:Nunito;font-weight:700;src:url(nunito700.woff2)}@font-face{font-family:Nunito;font-weight:900;src:url(nunito900.woff2)}</style>",h);assert n==1
h,n=re.subn(r'https://cdnjs[^"]*three\.min\.js','three.js',h);assert n==1
SH="""<script>
// nelle app la pagina non ha la voce del telefono: passa da qui
if(window.FragolinaVoce){const V=window.FragolinaVoce;Object.defineProperty(window,'speechSynthesis',{configurable:true,value:{cancel(){V.zitta()},speak(u){V.tono&&V.tono(u.pitch||1,u.rate||.92);V.di(String(u.text))},getVoices(){return V.pronta()?[{lang:'it-IT',name:'Italiano'}]:[{lang:'xx',name:''}]}}});window.SpeechSynthesisUtterance=class{constructor(t){this.text=t}}}
</script>
"""
i=h.index('<script src="three.js">');h=h[:i]+SH+h[i:]
assert 'https://' not in re.sub(r'http://www.w3.org\S*','',h),re.findall(r'https://\S+',h)
open(A+'index.html','w').write(h)
righe=[str(N)]
for f in sorted(os.listdir(A)):
    b=open(A+f,'rb').read();loc=f if f in comuni else 'app/'+f
    if f not in comuni:open(S+f,'wb').write(b)
    righe.append(f'{hashlib.sha256(b).hexdigest()} {f} {loc}')
t='\n'.join(righe)+'\n';open(A+'elenco.txt','w').write(t);open(S+'elenco.txt','w').write(t);print('versione',N,len(righe)-1,'file')
