import html
BREVE="Corri, abbraccia gli animali e impara lettere e numeri con Sara e Pongo"
LUNGA="""Sara la Fragolina corre nei prati, nella neve, in fondo al mare e perfino nello spazio. Raccoglie le fragole, abbraccia gli animali e intanto impara lettere e numeri.

È un gioco educativo per bambini dai 3 ai 6 anni. Gratis, senza pubblicità, senza acquisti e senza internet.

UNA CORSA PIENA DI SORPRESE
• 130 livelli in 30 mondi diversi
• Si scorre per cambiare strada, si tocca per saltare, si scende per rotolare
• Quattro velocità, dalla più tranquilla alla più veloce
• Chi perde due volte di seguito riceve un piccolo aiuto

QUATTRO AMICI
Sara corre con il maialino Pongo, Alejandrito con il cane Thor. Più avanti arrivano Camilla con la gatta Gnam Gnam ed Enzo con il cagnolino Pancho. Ognuno ha i suoi vestiti da sbloccare.

LA SCUOLA DI FRAGOLINA
• 19 lezioni divise per età, da 3 a 6 anni
• Contare, riconoscere le lettere, i versi degli animali, le prime sillabe e le prime parole
• Lettere e numeri da scrivere con il dito
• Le domande sono lette a voce: si gioca anche senza saper leggere

CON CALMA
30 disegni da colorare, un album di adesivi e 30 animali da conoscere.

UNA STORIA SEMPLICE
Le fragole aiutano Sara a essere gentile, il fagiolo rosso le fa fare i capricci. Ma tutti possono sbagliare, e chiedere scusa rimette a posto le cose.

PER MAMMA E PAPÀ
• Pagina «Per i grandi», protetta da una moltiplicazione
• Pausa per gli occhi dopo 30 minuti di gioco, o meno se lo decidi tu
• Se il tempo finisce dopo le 19:30, il gioco va a nanna fino al mattino. Prima delle 8 resta chiuso
• L’app non raccoglie nessun dato: progressi e nome restano sul dispositivo

Buon divertimento!"""
NOTE="Prima versione di Sara la Fragolina: 130 livelli, 19 lezioni, 30 disegni da colorare e quattro amici con cui correre."
ACC="""No account or login is needed. This game for ages 3-6 has parental time limits. Before 8:00 am (device time), or after 30 minutes of play, a rest screen appears. To continue, tap "Per i grandi" (Grown-ups), solve the multiplication, tap "Concedi altri 10 minuti" (Allow 10 more minutes), then "Indietro" (Back). You can repeat this any number of times. The app has no internet access, ads or purchases."""
assert len(BREVE)<=80 and len(LUNGA)<=4000 and len(NOTE)<=500;print(len(BREVE),len(LUNGA),len(NOTE),len(ACC))
n=0
def copia(t,et):
    global n;n+=1
    return f'<div class="cp"><div class="ch"><b>{et}</b><button data-c="c{n}">Copia</button></div><pre id="c{n}">{html.escape(t)}</pre></div>'
def righe(r):return '<dl>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in r)+'</dl>'
S=[
('Prova sul tuo telefono',"<p>Si fa per primo: il gioco arriva sul tuo Pixel senza aspettare la revisione completa.</p><ol><li>Apri <b>☰ → Testa e rilascia → Test → Test interni</b> e tocca <b>Crea nuova release</b>.</li><li>Se chiede della firma, accetta che <b>la gestisca Google Play</b>.</li><li>Carica <b>Sara-la-Fragolina-Play-1.0.aab</b>.</li><li>Incolla le note qui sotto, salva e avvia la release.</li><li>Nella scheda <b>Tester</b> crea una lista con il Gmail che usi sul Pixel, poi apri il link di partecipazione dal telefono.</li></ol>"+copia('<it-IT>\n'+NOTE+'\n</it-IT>','Note della release')),
('Contenuti dell’app',"<p>Dashboard → <b>Configura la tua app</b>. Rispondi così:</p>"+copia('https://migueltequila.github.io/fragolina/privacy.html','Norme sulla privacy')+righe([
 ('Annunci','No, la mia app non contiene annunci'),
 ('Sicurezza dei dati','L’app raccoglie o condivide dati utente? <b>No</b>'),
 ('ID pubblicità','<b>No</b>'),
 ('App governativa','<b>No</b>'),
 ('Funzioni finanziarie','Nessuna'),
 ('Funzioni per la salute','Nessuna')])+"<h3>Accesso all’app</h3><p>Scegli che <b>alcune parti hanno limitazioni</b> e aggiungi un’istruzione. Nome: <b>Per i grandi</b>. Utente e password restano vuoti. Serve perché chi controlla l’app prima delle 8, o dopo 30 minuti, la troverebbe chiusa.</p>"+copia(ACC,'Istruzioni per Google')),
('Età e classificazione',"<h3>Pubblico di destinazione</h3>"+righe([('Fasce di età','<b>Fino a 5 anni</b> e <b>6-8 anni</b>, nessun’altra'),('Annunci ai bambini','<b>No</b>')])+"<h3>Classificazione dei contenuti</h3>"+righe([('Email','saralafragolina@gmail.com'),('Categoria','<b>Gioco</b>'),('Violenza, paura, sesso, parolacce, droghe, azzardo','<b>No</b> a tutto'),('Gli utenti comunicano tra loro','<b>No</b>'),('Condivide la posizione','<b>No</b>'),('Acquisti digitali','<b>No</b>')])+"<p>Se una domanda non è in questo elenco, non tirare a indovinare: mandamela.</p>"),
('Scheda dello Store',"<p>☰ → <b>Presenza sullo Store</b>.</p>"+righe([('Categoria','Giochi → <b>Istruzione</b>'),('Email di contatto','saralafragolina@gmail.com'),('Sito web','Lascialo vuoto: il sito contiene il tasto donazioni'),('Telefono','Lascialo vuoto')])+copia('Sara la Fragolina','Nome')+copia(BREVE,'Descrizione breve')+copia(LUNGA,'Descrizione completa')+righe([('Icona','Icona-512.png'),('Grafica in primo piano','Grafica-in-primo-piano.png'),('Telefono','le 7 immagini «Telefono»'),('Tablet 7 e 10 pollici','le stesse 7 immagini «Tablet» in entrambi')])),
('Test chiuso con 12 persone',"<ol><li>Apri <b>Test → Test chiusi</b>, poi crea la release e aggiungi lo stesso file dalla raccolta.</li><li>Paesi: <b>Italia</b>, più quelli dove vivono i tuoi tester.</li><li>Crea la lista con i Gmail dei tester, meglio 15.</li><li>Manda la release in revisione. Quando è approvata, invia a tutti il link di partecipazione.</li><li>Ognuno deve <b>accettare dal link e installare</b>.</li></ol><p>Dopo 14 giorni di fila con almeno 12 iscritti, nella Dashboard si attiva la richiesta di accesso alla produzione. Annota i commenti dei tester: Google ti chiederà che cosa hanno detto e che cosa hai migliorato.</p>")]
P=''.join(f'<section><label class="t"><input type="checkbox" data-k="{i}"><span class="n">{i+1}</span><h2>{t}</h2></label>{c}</section>' for i,(t,c) in enumerate(S))
open('scheda/guida.html','w').write('''<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fragolina su Google Play</title><style>
:root{--f:#fff6e4;--c:#fff;--t:#3b1019;--r:#c21a31;--l:#ecd9b8;--m:#74505a;--s:#fbeed3}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--f:#21130f;--c:#2f1d18;--t:#fbeee0;--r:#ff8593;--l:#553a30;--m:#d3b3a6;--s:#3a251e}}
:root[data-theme=dark]{--f:#21130f;--c:#2f1d18;--t:#fbeee0;--r:#ff8593;--l:#553a30;--m:#d3b3a6;--s:#3a251e}
*{box-sizing:border-box}body{margin:0;background:var(--f);color:var(--t);font:17px/1.55 system-ui,sans-serif}main{max-width:46rem;margin:0 auto;padding:28px 16px 64px}h1{font-size:30px;line-height:1.15;margin:0 0 8px;text-wrap:balance}header p{color:var(--m);margin:0 0 24px}
section{background:var(--c);border:1px solid var(--l);border-radius:14px;padding:18px 16px;margin:0 0 16px}.t{display:flex;align-items:center;gap:12px;cursor:pointer}.t input{width:24px;height:24px;accent-color:var(--r);flex:none}.n{color:var(--r);font-weight:800;font-size:22px}h2{font-size:21px;margin:0;line-height:1.25}h3{font-size:17px;margin:20px 0 6px}section.ok h2{color:var(--m);text-decoration:line-through}
ol{padding-left:22px;margin:12px 0}li{margin:6px 0}dl{margin:12px 0}dl div{padding:9px 0;border-top:1px solid var(--l)}dt{color:var(--m);font-size:15px}dd{margin:0;overflow-wrap:anywhere}
.cp{border:1px solid var(--l);border-radius:10px;margin:14px 0;overflow:hidden}.ch{display:flex;justify-content:space-between;align-items:center;gap:10px;background:var(--s);padding:6px 6px 6px 12px}.ch button{min-height:44px;padding:0 18px;border:0;border-radius:8px;background:var(--r);color:var(--f);font:700 16px system-ui;cursor:pointer}button:focus-visible,input:focus-visible{outline:3px solid var(--t);outline-offset:2px}pre{margin:0;padding:12px;white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.5 system-ui;max-height:260px;overflow:auto;user-select:text}
</style></head><body><main><header><h1>Fragolina su Google Play</h1><p>Cinque passi, in ordine. Tocca «Copia» e incolla in Play Console. I nomi dei menu possono cambiare un po’.</p></header>'''+P+'''</main><script>
document.querySelectorAll('[data-c]').forEach(b=>b.onclick=async()=>{const p=document.getElementById(b.dataset.c);let ok=false;try{await navigator.clipboard.writeText(p.textContent);ok=true}catch(e){const r=document.createRange();r.selectNodeContents(p);const s=getSelection();s.removeAllRanges();s.addRange(r);try{ok=document.execCommand('copy')}catch(e){}}b.textContent=ok?'Copiato':'Selezionato';setTimeout(()=>b.textContent='Copia',2000)});
let f={};try{f=JSON.parse(localStorage.getItem('passi')||'{}')}catch(e){}
document.querySelectorAll('[data-k]').forEach(i=>{const g=()=>i.closest('section').classList.toggle('ok',i.checked);i.checked=!!f[i.dataset.k];g();i.onchange=()=>{f[i.dataset.k]=i.checked;g();try{localStorage.setItem('passi',JSON.stringify(f))}catch(e){}}});
</script></body></html>''')
