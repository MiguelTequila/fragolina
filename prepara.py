"""python3 prepara.py  -> crea in progetto/ la versione per il Play Store, a partire dall'app del sito.
Niente donazioni, niente link, niente aggiornamento da solo, niente gara in rete: l'app non ha il permesso di usare internet."""
import re,os,shutil,glob
A='/home/claude/app/';D='/home/claude/play/progetto/';V=(1,'1.0')
shutil.rmtree(D,ignore_errors=True);shutil.copytree(A+'assets',D+'assets');shutil.copytree(A+'res',D+'res');os.remove(D+'assets/elenco.txt')
def leggi(p):return open(p,encoding='utf-8').read()
def scrivi(p,t):os.makedirs(os.path.dirname(p),exist_ok=True);open(p,'w',encoding='utf-8').write(t)
def uno(t,a,b,n=1):assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
# pagina
h=leggi(D+'assets/index.html');h,n=re.subn(r'<section id="gdn">.*?</section>','',h,flags=re.S);assert n==1
h,n=re.subn(r'id="gr"','id="gr" hidden style="display:none"',h);assert n==1
scrivi(D+'assets/index.html',h)
j=leggi(D+'assets/gioco.js');i=j.index("const DONO=");k=j.index('\n',i);assert 'DONO.slice(8)' in j[i:k];j=j[:i]+j[k+1:]
j=j.replace('riscaricala dal sito','aggiornala dal Play Store')
scrivi(D+'assets/gioco.js',j)
for f in('index.html','gioco.js'):
    t=leggi(D+'assets/'+f);assert not re.search(r'ko-fi|amazon|donazion|dal sito|\bDONO\b',t,re.I),f
# codice Android
g=leggi(A+'src/it/fragolina/gioco/Gioco.java');g=uno(g,'package it.fragolina.gioco;','package it.saralafragolina.gioco;')
g=uno(g,', SITO = "https://migueltequila.github.io/fragolina/"','');g=uno(g,'    private File base, uso;\n','')
i=g.index('        base = new File(getFilesDir()');k=g.index('        getWindow().addFlags');g=g[:i]+g[k:]
i=g.index('        final int attuale');k=g.index('        t.start();\n',i)+len('        t.start();\n');g=g[:i]+g[k:]
i=g.index('    private int versioneInterna()');k=g.index('    /** Serve i file');g=g[:i]+g[k:]
g=uno(g,'            File f = new File(uso, n);\n','');g=uno(g,'f.isFile() ? new FileInputStream(f) : getAssets()','getAssets()')
i=g.index('        /** Apre nel browser');k=g.index('        /** Voce piu acuta');g=g[:i]+g[k:]
g=uno(g,'        web.addJavascriptInterface(new PonteGara(), "FragolinaGara");\n','')
i=g.index('    private volatile Gara gara;');k=g.index('    private void schermoIntero()');g=g[:i]+g[k:];g=uno(g,'fermaGara(); ','')
# da Android 13 il tasto indietro passa da qui; con Android 16 onBackPressed non viene piu chiamato
g=uno(g,'        web.loadUrl(CASA','''        if (Build.VERSION.SDK_INT >= 33) getOnBackInvokedDispatcher().registerOnBackInvokedCallback(android.window.OnBackInvokedDispatcher.PRIORITY_DEFAULT,
            new android.window.OnBackInvokedCallback() { @Override public void onBackInvoked() { indietro(); } });
        web.loadUrl(CASA''')
g=uno(g,'@Override public void onBackPressed() {','@SuppressWarnings("deprecation") @Override public void onBackPressed() { indietro(); }\n    private void indietro() {\n        if (web == null) return;')
for x in('Aggiorna','gara','http://','ko-fi','github'):assert x not in g,x
scrivi(D+'src/it/saralafragolina/gioco/Gioco.java',g)
scrivi(D+'AndroidManifest.xml',f'''<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android" package="it.saralafragolina.gioco" android:versionCode="{V[0]}" android:versionName="{V[1]}">
  <uses-sdk android:minSdkVersion="24" android:targetSdkVersion="36"/>
  <!-- nessun permesso: l'app non usa internet -->
  <uses-feature android:glEsVersion="0x00020000" android:required="true"/>
  <queries><intent><action android:name="android.intent.action.TTS_SERVICE"/></intent></queries>
  <application android:label="@string/nome" android:icon="@mipmap/icona" android:theme="@style/Tema" android:allowBackup="false" android:hardwareAccelerated="true" android:usesCleartextTraffic="false" android:appCategory="game" android:enableOnBackInvokedCallback="true">
    <meta-data android:name="android.webkit.WebView.MetricsOptOut" android:value="true"/>
    <activity android:name=".Gioco" android:exported="true" android:launchMode="singleTask" android:screenOrientation="fullUser" android:configChanges="orientation|screenSize|smallestScreenSize|screenLayout|keyboard|keyboardHidden|navigation|uiMode">
      <intent-filter><action android:name="android.intent.action.MAIN"/><category android:name="android.intent.category.LAUNCHER"/></intent-filter>
    </activity>
  </application>
</manifest>
''')
v=leggi(D+'res/values/valori.xml');scrivi(D+'res/values/valori.xml',uno(v,'>Fragolina<','>Sara la Fragolina<'))
print('pronto',V,sum(os.path.getsize(f) for f in glob.glob(D+'**/*',recursive=True) if os.path.isfile(f))//1024,'KB')
