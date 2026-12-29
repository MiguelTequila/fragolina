// prima la rete, poi la copia salvata: si aggiorna da solo e funziona anche senza internet
const C='fragolina-18',F=['./','index.html','gioca.html','voce.js','gioco.js','copertina.webp','models.js','models2.js','models3.js','parole.webp','adesivi.webp','nanna.webp','riposo.webp','facce.webp','valori.webp','animali.webp','icone.webp','quadri.webp','valori_c.webp','vacanza.webp','icona-192.png',...Array.from({length:30},(_,i)=>'d'+String(i).padStart(2,'0')+'.webp')];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{if(e.request.method!=='GET'||/\.apk$|\/app\//.test(e.request.url))return;e.respondWith(fetch(e.request).then(r=>{const k=r.clone();if(r.status===200&&!/mp4$/.test(e.request.url)||r.type==='opaque')caches.open(C).then(c=>c.put(e.request,k));return r}).catch(()=>caches.match(e.request,{ignoreSearch:true})))});
