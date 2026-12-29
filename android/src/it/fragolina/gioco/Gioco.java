package it.fragolina.gioco;

import android.app.Activity;
import android.graphics.Color;
import android.os.Build;
import android.os.Bundle;
import android.print.PrintAttributes;
import android.print.PrintManager;
import android.speech.tts.TextToSpeech;
import android.view.View;
import android.view.WindowManager;
import android.webkit.*;
import java.io.*;
import java.util.*;

/** Il gioco sta dentro l'app (cartella assets) e gira in una pagina senza accesso ad altri siti. */
public class Gioco extends Activity {
    private static final String CASA = "https://gioco.fragolina.invalid/", SITO = "https://migueltequila.github.io/fragolina/";
    private WebView web;
    private TextToSpeech voce;
    private volatile boolean italiano;
    private File base, uso;

    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        base = new File(getFilesDir(), "gioco");
        base.mkdirs();
        // dopo aver installato un'app piu nuova, i file scaricati prima non servono piu
        int dentro = versioneInterna();
        Aggiorna.applica(base);
        uso = new File(base, "uso");
        if (Aggiorna.versione(uso) <= dentro) { Aggiorna.cancella(uso); }

        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if (Build.VERSION.SDK_INT >= 28) try {
            WindowManager.LayoutParams p = getWindow().getAttributes();
            p.getClass().getField("layoutInDisplayCutoutMode").setInt(p, 1);
            getWindow().setAttributes(p);
        } catch (Exception ignored) {}

        web = new WebView(this);
        web.setBackgroundColor(Color.rgb(127, 211, 234));
        web.setOverScrollMode(View.OVER_SCROLL_NEVER);
        web.setLongClickable(false);
        web.setOnLongClickListener(new View.OnLongClickListener() { @Override public boolean onLongClick(View v) { return true; } });
        web.setHapticFeedbackEnabled(false);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setTextZoom(100);
        web.setWebChromeClient(new WebChromeClient());
        web.setWebViewClient(new WebViewClient() {
            @Override public WebResourceResponse shouldInterceptRequest(WebView v, WebResourceRequest r) { return file(r.getUrl().toString()); }
            public boolean shouldOverrideUrlLoading(WebView v, WebResourceRequest r) { return !r.getUrl().toString().startsWith(CASA); }
            @SuppressWarnings("deprecation") @Override public boolean shouldOverrideUrlLoading(WebView v, String u) { return !u.startsWith(CASA); }
        });
        web.addJavascriptInterface(new Ponte(), "FragolinaVoce");
        web.addJavascriptInterface(new PonteGara(), "FragolinaGara");
        setContentView(web);
        schermoIntero();

        try {
            voce = new TextToSpeech(getApplicationContext(), new TextToSpeech.OnInitListener() {
                @Override public void onInit(int stato) {
                    try {
                        if (stato != TextToSpeech.SUCCESS || voce == null) return;
                        int r = voce.setLanguage(Locale.ITALY);
                        italiano = r != TextToSpeech.LANG_MISSING_DATA && r != TextToSpeech.LANG_NOT_SUPPORTED;
                        voce.setSpeechRate(.92f);
                    } catch (Exception ignored) {}
                }
            });
        } catch (Exception ignored) {}

        web.loadUrl(CASA + "index.html");
        final int attuale = Math.max(dentro, Aggiorna.versione(uso));
        Thread t = new Thread(new Runnable() { @Override public void run() {
            try { Thread.sleep(8000); Aggiorna.cerca(base, SITO, attuale); } catch (Exception ignored) { /* senza internet si gioca lo stesso */ }
        } });
        t.setPriority(Thread.MIN_PRIORITY);
        t.start();
    }

    private int versioneInterna() {
        try (BufferedReader r = new BufferedReader(new InputStreamReader(getAssets().open("elenco.txt"), "UTF-8"))) {
            return Integer.parseInt(r.readLine().trim());
        } catch (Exception e) { return 0; }
    }

    /** Serve i file del gioco; tutto il resto riceve "non trovato", quindi la pagina non contatta nessuno. */
    private WebResourceResponse file(String url) {
        if (url.startsWith("blob:") || url.startsWith("data:")) return null;
        String n = url.startsWith(CASA) ? url.substring(CASA.length()) : "";
        int q = n.indexOf('?'); if (q >= 0) n = n.substring(0, q);
        q = n.indexOf('#'); if (q >= 0) n = n.substring(0, q);
        if (n.isEmpty() && url.startsWith(CASA)) n = "index.html";
        try {
            if (!n.matches("[A-Za-z0-9_-]+(\\.[A-Za-z0-9_-]+)+")) throw new FileNotFoundException();
            File f = new File(uso, n);
            InputStream i = f.isFile() ? new FileInputStream(f) : getAssets().open(n);
            return new WebResourceResponse(tipo(n), n.matches(".*\\.(html|js|css)") ? "utf-8" : null, new BufferedInputStream(i, 65536));
        } catch (IOException e) {
            return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", new HashMap<String, String>(), new ByteArrayInputStream(new byte[0]));
        }
    }

    private static String tipo(String n) {
        if (n.endsWith(".html")) return "text/html";
        if (n.endsWith(".js")) return "text/javascript";
        if (n.endsWith(".css")) return "text/css";
        if (n.endsWith(".webp")) return "image/webp";
        if (n.endsWith(".woff2")) return "font/woff2";
        return "application/octet-stream";
    }

    /** La voce italiana del telefono: nelle app la pagina non puo usarla da sola. */
    private final class Ponte {
        @JavascriptInterface public boolean pronta() { return italiano; }
        @JavascriptInterface public void di(final String t) { runOnUiThread(new Runnable() { @Override public void run() {
            try { if (voce != null && italiano && t != null) voce.speak(t, TextToSpeech.QUEUE_FLUSH, null, "f"); } catch (Exception ignored) {} } }); }
        /** Apre nel browser la pagina delle donazioni, e solo quella. La pagina la chiama soltanto dalla parte per i grandi. */
        @JavascriptInterface public void dona() { runOnUiThread(new Runnable() { @Override public void run() {
            try { startActivity(new android.content.Intent(android.content.Intent.ACTION_VIEW, android.net.Uri.parse("https://ko-fi.com/saralafragolinagioco"))); } catch (Exception ignored) {} } }); }
        /** Voce piu acuta per bambina e bambino. */
        @JavascriptInterface public void tono(final float t, final float v) { runOnUiThread(new Runnable() { @Override public void run() {
            try { if (voce != null) { voce.setPitch(Math.max(.5f, Math.min(2f, t))); voce.setSpeechRate(Math.max(.5f, Math.min(1.5f, v))); } } catch (Exception ignored) {} } }); }
        /** Stampa la pagina com'e adesso: lo stile per la stampa lascia solo il disegno. */
        @JavascriptInterface public void stampa(final String titolo) { runOnUiThread(new Runnable() { @Override public void run() {
            try {
                String n = titolo == null || titolo.isEmpty() ? "Sara la Fragolina" : titolo.substring(0, Math.min(60, titolo.length()));
                PrintManager p = (PrintManager) getSystemService(PRINT_SERVICE);
                if (p != null && web != null) p.print(n, web.createPrintDocumentAdapter(n), new PrintAttributes.Builder().setMediaSize(PrintAttributes.MediaSize.ISO_A4).build());
            } catch (Exception ignored) {} } }); }
        @JavascriptInterface public void zitta() { runOnUiThread(new Runnable() { @Override public void run() {
            try { if (voce != null) voce.stop(); } catch (Exception ignored) {} } }); }
    }

    private volatile Gara gara;
    private android.net.wifi.WifiManager.MulticastLock blocco;

    /** Gara in due: la pagina chiede di cercare, mandare e chiudere; le risposte arrivano a window.GaraRete(tipo, dati). */
    private final class PonteGara {
        @JavascriptInterface public void cerca(final String pin) { runOnUiThread(new Runnable() { @Override public void run() {
            fermaGara();
            if (pin == null || !pin.matches("\\d{4}")) return;
            try {
                android.net.wifi.WifiManager w = (android.net.wifi.WifiManager) getApplicationContext().getSystemService(WIFI_SERVICE);
                blocco = w.createMulticastLock("fragolina"); blocco.setReferenceCounted(false); blocco.acquire();
            } catch (Exception ignored) { blocco = null; }
            final Gara[] g = new Gara[1];
            g[0] = new Gara(pin, new Gara.Ascolta() { @Override public void evento(final String t, final String d) {
                runOnUiThread(new Runnable() { @Override public void run() {
                    if (web == null || gara != g[0]) return;
                    web.evaluateJavascript("window.GaraRete&&GaraRete(" + org.json.JSONObject.quote(t) + "," + org.json.JSONObject.quote(d) + ")", null);
                } });
            } });
            gara = g[0]; gara.parti();
        } }); }
        @JavascriptInterface public void invia(String r) { Gara g = gara; if (g != null) g.invia(r); }
        @JavascriptInterface public void chiudi() { runOnUiThread(new Runnable() { @Override public void run() { fermaGara(); } }); }
    }
    private void fermaGara() {
        if (gara != null) { gara.chiudi(); gara = null; }
        try { if (blocco != null && blocco.isHeld()) blocco.release(); } catch (Exception ignored) {}
        blocco = null;
    }

    private void schermoIntero() {
        getWindow().getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY | View.SYSTEM_UI_FLAG_FULLSCREEN | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
    }
    @Override public void onWindowFocusChanged(boolean f) { super.onWindowFocusChanged(f); if (f) schermoIntero(); }

    /** Tasto indietro: durante il gioco mette in pausa, nei menu torna alla schermata iniziale, da li si esce. */
    @Override public void onBackPressed() {
        web.evaluateJavascript("window.FragolinaIndietro?String(FragolinaIndietro()):'esci'", new ValueCallback<String>() {
            @Override public void onReceiveValue(String r) { if (r == null || r.contains("esci") || r.equals("null")) finish(); }
        });
    }
    @Override protected void onPause() { super.onPause(); web.onPause(); try { if (voce != null) voce.stop(); } catch (Exception ignored) {} }
    @Override protected void onResume() { super.onResume(); web.onResume(); schermoIntero(); }
    @Override protected void onDestroy() { fermaGara(); if (voce != null) { voce.shutdown(); voce = null; } web.destroy(); web = null; super.onDestroy(); }
}
