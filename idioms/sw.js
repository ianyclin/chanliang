// 成語頁離線用：沒網路時也能打開。
// 網頁和資料：先上網拿新的（拿到就順便存一份），拿不到才用存起來的。
// 漫畫：存過就直接用存的（圖不會改），沒存過才上網拿。
const SHELL = 'idioms-shell-v10', PICS = 'idioms-comics-v1';
const FILES = ['./', 'index.html', 'data.json', 'kids.json', 'textbook.json', 'quiz.json', 'say.json', 'banner.jpg', 'icon.png', 'favicon.png',
  '../data/成語週.csv', '../data/成語課本.csv', '../data/成語路線.csv', '../data/成語錯字.csv', '../data/成語起點.csv'];

self.addEventListener('install', (ev) => {
  ev.waitUntil(caches.open(SHELL).then((c) => Promise.all(FILES.map((f) => c.add(f).catch(() => {})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (ev) => {
  ev.waitUntil(caches.keys().then((ks) => Promise.all(ks.filter((k) => k.startsWith('idioms-') && k !== SHELL && k !== PICS).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});

function withTimeout(p, ms) { return Promise.race([p, new Promise((_, no) => setTimeout(() => no(new Error('timeout')), ms))]); }

self.addEventListener('fetch', (ev) => {
  const req = ev.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/idioms/comics/')) {
    ev.respondWith(caches.open(PICS).then(async (c) => {
      const hit = await c.match(req, { ignoreSearch: true });
      if (hit) return hit;
      const res = await fetch(req);
      if (res.ok) c.put(req, res.clone());
      return res;
    }));
    return;
  }
  ev.respondWith((async () => {
    const c = await caches.open(SHELL);
    const key = req.mode === 'navigate' ? new URL('index.html', self.registration.scope).href : url.origin + url.pathname; // 網址後面的 ?date= #成語 都當同一頁
    const net = fetch(req).then((res) => { if (res.ok) c.put(key, res.clone()); return res; });
    try {
      return await withTimeout(net, 6000);
    } catch (e) {
      const hit = await c.match(key) || await c.match(req, { ignoreSearch: true });
      return hit || net; // 網路很慢又沒存過：繼續等網路
    }
  })());
});
