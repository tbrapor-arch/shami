// Offline: the page and its icons are cached; a new version is fetched when online and used on the next visit.
// GitHub's API (sync, private library) is left alone: the page caches the library files itself.
const C = "shami-__BUILD__";
const FILES = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png", "apple-touch-icon.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(C).then(c => c.addAll(FILES))); self.skipWaiting(); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("shami-") && k !== C && k !== "shami-private" && k !== "shami-audio").map(k => caches.delete(k))))); self.clients.claim(); });
// Recordings (audio/<hash>.mp3 never changes): fetched whole once, kept, and cut to the piece asked for, since Safari
// only plays a sound that answers its Range requests.
async function sound(req) {
  const c = await caches.open("shami-audio");
  let r = await c.match(req.url);
  if (!r) { r = await fetch(req.url); if (r.status !== 200) return r; await c.put(req.url, r.clone()); }
  const m = /^bytes=(\d+)-(\d*)$/.exec(req.headers.get("range") || "");
  if (!m) return r;
  const b = await r.arrayBuffer(), from = +m[1], to = Math.min(m[2] ? +m[2] : b.byteLength - 1, b.byteLength - 1);
  if (from > to) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${b.byteLength}` } });
  return new Response(b.slice(from, to + 1), { status: 206, headers: { "Content-Type": "audio/mpeg", "Accept-Ranges": "bytes",
    "Content-Range": `bytes ${from}-${to}/${b.byteLength}`, "Content-Length": String(to - from + 1) } });
}
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  if (/\/audio\/[0-9a-f]+\.mp3$/.test(url.pathname)) { e.respondWith(sound(e.request)); return; }
  e.respondWith(caches.open(C).then(c => c.match(e.request, { ignoreSearch: true }).then(hit => {
    const net = fetch(e.request).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    return hit || net;
  })));
});
