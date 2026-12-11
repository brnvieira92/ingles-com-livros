/* Service worker da versão web: guarda o app no aparelho para abrir sem internet.
   O nome do cache muda a cada publicação (o deploy troca __VERSAO__ pelo commit). */
const CACHE='ingles-livros-__VERSAO__';
const CORE=['./','index.html','manifest.webmanifest','dict-en-pt.txt',
  'icons/apple-touch-icon.png','icons/icon-192.png','icons/icon-512.png','icons/favicon-32.png',
  'fonts/crimson-pro-latin-400-normal.woff2','fonts/crimson-pro-latin-700-normal.woff2','fonts/crimson-pro-latin-400-italic.woff2',
  'fonts/im-fell-english-latin-400-normal.woff2','fonts/inter-latin-400-normal.woff2','fonts/inter-latin-600-normal.woff2','fonts/inter-latin-700-normal.woff2'];

self.addEventListener('install',e=>{
  e.waitUntil(caches.open(CACHE).then(c=>Promise.all(CORE.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))).then(()=>self.skipWaiting()));
});
self.addEventListener('activate',e=>{
  e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('ingles-livros-')&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));
});
self.addEventListener('fetch',e=>{
  const req=e.request,url=new URL(req.url);
  if(req.method!=='GET'||url.origin!==location.origin)return; /* tradução online e afins vão direto para a rede */
  /* a página: rede primeiro (pega a versão nova), cache se estiver sem internet */
  if(req.mode==='navigate'){
    e.respondWith(fetch(req).then(r=>{const cp=r.clone();caches.open(CACHE).then(c=>c.put('index.html',cp));return r})
      .catch(()=>caches.match('index.html').then(r=>r||caches.match('./'))));
    return;
  }
  /* o resto (dicionário, fontes, ícones, leitor de PDF): cache primeiro, guarda o que baixar */
  e.respondWith(caches.match(req,{ignoreSearch:true}).then(hit=>hit||fetch(req).then(r=>{
    if(r.ok){const cp=r.clone();caches.open(CACHE).then(c=>c.put(req,cp))}return r})));
});
