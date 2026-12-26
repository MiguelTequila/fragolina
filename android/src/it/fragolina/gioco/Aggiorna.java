package it.fragolina.gioco;

import java.io.*;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.*;

/**
 * Aggiornamento del gioco dal suo sito. elenco.txt: prima riga il numero di versione, poi "sha256 nome indirizzo".
 * Si scarica in una cartella a parte, si controlla ogni impronta e solo se tutto torna si usa dal prossimo avvio.
 */
final class Aggiorna {
    private Aggiorna() {}

    static int versione(File dir) {
        try (BufferedReader r = new BufferedReader(new InputStreamReader(new FileInputStream(new File(dir, "elenco.txt")), "UTF-8"))) {
            return Integer.parseInt(r.readLine().trim());
        } catch (Exception e) { return 0; }
    }

    /** Da chiamare all'avvio, prima di mostrare il gioco: mette in uso l'aggiornamento gia scaricato. */
    static void applica(File base) {
        File pronto = new File(base, "pronto"), uso = new File(base, "uso"), vecchio = new File(base, "vecchio");
        if (!pronto.isDirectory()) return;
        cancella(vecchio);
        if (uso.exists() && !uso.renameTo(vecchio)) return;
        if (!pronto.renameTo(uso)) vecchio.renameTo(uso); else cancella(vecchio);
    }

    /** Ritorna true se c'e una versione nuova pronta per il prossimo avvio. attuale = versione in uso. */
    static boolean cerca(File base, String sito, int attuale) throws Exception {
        byte[] e = leggi(new URL(sito + "app/elenco.txt"), 200000);
        String[] righe = new String(e, "UTF-8").split("\n");
        int nuova = Integer.parseInt(righe[0].trim());
        if (nuova <= Math.max(attuale, versione(new File(base, "pronto")))) return false;
        File tmp = new File(base, "scarico"), uso = new File(base, "uso");
        cancella(tmp);
        if (!tmp.mkdirs()) return false;
        for (int i = 1; i < righe.length; i++) {
            if (righe[i].trim().isEmpty()) continue;
            String[] p = righe[i].trim().split(" ");
            if (p.length != 3 || !p[1].matches("[A-Za-z0-9_-]+(\\.[A-Za-z0-9_-]+)+") || p[2].contains(":")) throw new IOException("elenco");
            byte[] b = null;
            File gia = new File(uso, p[1]);
            if (gia.isFile()) { b = tutto(new FileInputStream(gia), 60000000); if (!impronta(b).equals(p[0])) b = null; }
            if (b == null) b = leggi(new URL(sito + p[2]), 60000000);
            if (!impronta(b).equals(p[0])) { cancella(tmp); throw new IOException("impronta " + p[1]); }
            try (FileOutputStream o = new FileOutputStream(new File(tmp, p[1]))) { o.write(b); }
        }
        if (!new File(tmp, "index.html").isFile()) { cancella(tmp); return false; }
        try (FileOutputStream o = new FileOutputStream(new File(tmp, "elenco.txt"))) { o.write(e); }
        File pronto = new File(base, "pronto");
        cancella(pronto);
        return tmp.renameTo(pronto);
    }

    static String impronta(byte[] b) throws Exception {
        StringBuilder s = new StringBuilder();
        for (byte x : MessageDigest.getInstance("SHA-256").digest(b)) s.append(String.format(Locale.ROOT, "%02x", x));
        return s.toString();
    }

    private static byte[] leggi(URL u, int max) throws Exception {
        HttpURLConnection c = (HttpURLConnection) u.openConnection();
        c.setConnectTimeout(10000); c.setReadTimeout(30000); c.setUseCaches(false);
        try {
            if (c.getResponseCode() != 200) throw new IOException("risposta " + c.getResponseCode());
            return tutto(c.getInputStream(), max);
        } finally { c.disconnect(); }
    }

    private static byte[] tutto(InputStream in, int max) throws IOException {
        try (InputStream i = in) {
            ByteArrayOutputStream o = new ByteArrayOutputStream();
            byte[] b = new byte[65536];
            for (int n; (n = i.read(b)) > 0; ) { o.write(b, 0, n); if (o.size() > max) throw new IOException("troppo grande"); }
            return o.toByteArray();
        }
    }

    static void cancella(File f) {
        File[] l = f.listFiles();
        if (l != null) for (File x : l) cancella(x);
        f.delete();
    }
}
