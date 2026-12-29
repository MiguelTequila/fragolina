package it.fragolina.gioco;

import java.io.*;
import java.net.*;
import java.util.*;

/**
 * Gara tra due tablet sulla stessa rete di casa, senza server. Chi ha digitato gli stessi quattro numeri si trova
 * con un piccolo annuncio sulla rete locale (UDP); poi i due si parlano direttamente (TCP). Fuori dalla rete non esce nulla.
 */
final class Gara {
    interface Ascolta { void evento(String tipo, String dati); }
    static final int PORTA = 47474, RIGA = 4096;
    private static final String FIRMA = "FRAGOLINA1";
    private final Ascolta a;
    private final String pin, id = Long.toHexString(new java.security.SecureRandom().nextLong());
    private volatile boolean vivo = true, unito;
    private DatagramSocket udp;
    private ServerSocket server;
    private Socket filo;
    private final java.util.concurrent.LinkedBlockingQueue<String> coda = new java.util.concurrent.LinkedBlockingQueue<String>(400);

    Gara(String pin, Ascolta a) { this.pin = pin; this.a = a; }

    private void via(String nome, final Runnable r) { Thread t = new Thread(r, "gara-" + nome); t.setDaemon(true); t.start(); }

    void parti() {
        via("cerca", new Runnable() { @Override public void run() {
            try {
                if (reti().isEmpty()) { fine("rete", ""); return; }
                server = new ServerSocket(0, 4);
                udp = new DatagramSocket(null);
                udp.setReuseAddress(true); udp.setBroadcast(true); udp.setSoTimeout(400);
                udp.bind(new InetSocketAddress(PORTA));
                via("porta", new Runnable() { @Override public void run() { accogli(); } });
                cerca();
            } catch (Exception e) { if (vivo && !unito) fine("rete", ""); }
        } });
    }

    /** Indirizzi di annuncio delle reti locali: la rete del telefono non ne ha, quindi resta fuori. */
    static List<InetAddress> reti() {
        List<InetAddress> l = new ArrayList<InetAddress>();
        try {
            for (NetworkInterface n : Collections.list(NetworkInterface.getNetworkInterfaces())) {
                if (!n.isUp() || n.isLoopback() || n.isPointToPoint()) continue;
                for (InterfaceAddress i : n.getInterfaceAddresses()) if (i.getAddress() instanceof Inet4Address && i.getBroadcast() != null) l.add(i.getBroadcast());
            }
        } catch (Exception ignored) {}
        return l;
    }

    private void cerca() throws Exception {
        byte[] io = (FIRMA + " " + pin + " " + id + " " + server.getLocalPort()).getBytes("US-ASCII"), b = new byte[200];
        long prossimo = 0;
        while (vivo && !unito) {
            long ora = System.currentTimeMillis();
            if (ora >= prossimo) {
                prossimo = ora + 500;
                for (InetAddress r : reti()) try { udp.send(new DatagramPacket(io, io.length, r, PORTA)); } catch (IOException ignored) {}
            }
            DatagramPacket p = new DatagramPacket(b, b.length);
            try { udp.receive(p); } catch (SocketTimeoutException e) { continue; }
            String[] s = new String(b, 0, p.getLength(), "US-ASCII").split(" ");
            if (s.length != 4 || !s[0].equals(FIRMA) || !s[1].equals(pin) || s[2].equals(id) || !s[3].matches("\\d{1,5}")) continue;
            // si collega uno solo dei due: quello con il codice piu piccolo
            if (id.compareTo(s[2]) < 0 && !unito) try {
                Socket c = new Socket();
                c.connect(new InetSocketAddress(p.getAddress(), Integer.parseInt(s[3])), 2500);
                c.setSoTimeout(4000);
                manda(c.getOutputStream(), FIRMA + " " + pin + " " + id);
                if ((FIRMA + " ok").equals(riga(new BufferedInputStream(c.getInputStream(), 1)))) unisci(c, false); else c.close();
            } catch (IOException ignored) {}
        }
    }

    private void accogli() {
        while (vivo && !unito) try {
            Socket c = server.accept();
            c.setSoTimeout(4000);
            String r = riga(new BufferedInputStream(c.getInputStream(), 1));
            if (r == null || !r.startsWith(FIRMA + " " + pin + " ") || unito) { c.close(); continue; }
            manda(c.getOutputStream(), FIRMA + " ok");
            unisci(c, true);
        } catch (IOException e) { if (server == null || server.isClosed()) return; }
    }

    private synchronized void unisci(final Socket c, boolean capo) throws IOException {
        if (unito || !vivo) { c.close(); return; }
        unito = true; filo = c;
        c.setTcpNoDelay(true); c.setSoTimeout(12000);
        try { udp.close(); } catch (Exception ignored) {}
        try { server.close(); } catch (Exception ignored) {}
        a.evento("unito", capo ? "1" : "0");
        via("legge", new Runnable() { @Override public void run() {
            try {
                InputStream i = new BufferedInputStream(c.getInputStream(), 8192);
                for (String r; vivo && (r = riga(i)) != null; ) if (!r.isEmpty()) a.evento("dati", r);
            } catch (IOException ignored) {}
            if (vivo) fine("perso", "");
        } });
        via("scrive", new Runnable() { @Override public void run() {
            try {
                OutputStream o = c.getOutputStream();
                // una riga vuota ogni tanto dice "ci sono ancora"
                while (vivo) { String r = coda.poll(3, java.util.concurrent.TimeUnit.SECONDS); manda(o, r == null ? "" : r); }
            } catch (Exception e) { if (vivo) fine("perso", ""); }
        } });
    }

    void invia(String r) { if (vivo && unito && r != null && r.length() < RIGA && r.indexOf('\n') < 0) coda.offer(r); }

    private synchronized void fine(String tipo, String d) { if (!vivo) return; chiudi(); a.evento(tipo, d); }

    synchronized void chiudi() {
        vivo = false;
        try { if (udp != null) udp.close(); } catch (Exception ignored) {}
        try { if (server != null) server.close(); } catch (Exception ignored) {}
        try { if (filo != null) filo.close(); } catch (Exception ignored) {}
    }

    private static void manda(OutputStream o, String r) throws IOException { o.write((r + "\n").getBytes("UTF-8")); o.flush(); }

    private static String riga(InputStream i) throws IOException {
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        for (int c; (c = i.read()) >= 0; ) { if (c == '\n') return o.toString("UTF-8"); o.write(c); if (o.size() > RIGA) throw new IOException("riga lunga"); }
        return null;
    }
}
