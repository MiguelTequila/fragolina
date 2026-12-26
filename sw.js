// prima la rete, poi la copia salvata: si aggiorna da solo e funziona anche senza internet
const C='fragolina-1',F=['./','index.html','gioco.js','models.js','facce.webp','valori.webp','animali.webp','icona-192.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;e.respondWith(fetch(e.request).then(r=>{const k=r.clone();if(r.ok||r.type==='opaque')caches.open(C).then(c=>c.put(e.request,k));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
