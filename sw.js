/* Saydalani offline copy. Pages: network first (saved copy when offline). data.json?v=…: saved once per version. Photos: saved as they are viewed. */
const APP = 'sd-app-1', DATA = 'sd-data-1', IMG = 'sd-img-1', EXT = 'sd-ext-1', KEEP = [APP, DATA, IMG, EXT], IMG_MAX = 500;
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(APP).then(c => c.addAll(['./', 'manifest.webmanifest', 'icon-192.png']).catch(() => {}))); });
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('sd-') && !KEEP.includes(k)).map(k => caches.delete(k)))).then(() => self.clients.claim())));
const put = (name, req, res) => { if (res && (res.ok || res.type === 'opaque')) { const c2 = res.clone(); return caches.open(name).then(c => c.put(req, c2)).catch(() => {}); } };
async function netFirst(e, req, name, ms) {
  const c = await caches.open(name), old = await c.match(req);
  const net = fetch(req).then(r => { e.waitUntil(Promise.resolve(put(name, req, r))); return r; });
  if (!old) return net;
  return Promise.race([net, new Promise(ok => setTimeout(() => ok(old), ms))]).catch(() => old);
}
async function dataOnce(req) {
  const c = await caches.open(DATA), hit = await c.match(req); if (hit) return hit;
  try {
    const r = await fetch(req);
    if (r.ok) { const copy = r.clone(); c.put(req, copy).then(async () => { for (const k of await c.keys()) if (k.url !== req.url) c.delete(k); }).catch(() => {}); }
    return r;
  } catch (err) { const any = (await c.keys())[0]; if (any) return c.match(any); throw err; }
}
async function img(req) {
  const c = await caches.open(IMG), hit = await c.match(req); if (hit) return hit;
  const r = await fetch(req);
  if (r.ok) { const copy = r.clone(); c.put(req, copy).then(async () => { const ks = await c.keys(); if (ks.length > IMG_MAX) for (const k of ks.slice(0, 50)) c.delete(k); }).catch(() => {}); }
  return r;
}
async function swr(e, req) {
  const c = await caches.open(EXT), hit = await c.match(req);
  const net = fetch(req).then(r => { e.waitUntil(Promise.resolve(put(EXT, req, r))); return r; });
  if (hit) { net.catch(() => {}); return hit; } return net;
}
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url); if (r.method !== 'GET') return;
  if (u.origin === location.origin) {
    if (r.mode === 'navigate') { const page = new Request(new URL('./', location.href).href); if (u.pathname === '/' || u.pathname.endsWith('/index.html')) e.respondWith(netFirst(e, page, APP, 4000)); return; }
    if (u.pathname.endsWith('/data.json')) return e.respondWith(dataOnce(r));
    if (/\/(prices|manifest)\.json$|\.webmanifest$/.test(u.pathname)) return e.respondWith(netFirst(e, new Request(u.origin + u.pathname), APP, 3000));
    if (/\.(webp|jpe?g|png|avif)$/i.test(u.pathname)) return e.respondWith(img(r));
    return;
  }
  if (u.hostname === 'fonts.googleapis.com' || u.hostname === 'fonts.gstatic.com') e.respondWith(swr(e, r));
});
