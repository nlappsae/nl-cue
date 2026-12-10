"""Build NL Cue for Tablets (docs/, served by GitHub Pages) from NL_Cue.html.

Run after every change to NL_Cue.html:  python3 tools/build_tablet.py
"""
import json, pathlib, re, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
src = (ROOT / "NL_Cue.html").read_text()
version = re.search(r'const APP_VERSION = "([^"]+)"', src).group(1)

head = """<title>NL Cue for Tablets</title>
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#060D1E">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="NL Cue">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">"""
out = src.replace("<title>NL Cue</title>", head, 1)
out = out.replace("<script>\n{", "<script>window.NLCUE_TABLET = true;</script>\n<script>\n{", 1)
assert "NLCUE_TABLET = true" in out and "manifest.webmanifest" in out

DOCS.mkdir(exist_ok=True)
(DOCS / "index.html").write_text(out)
shutil.copy(ROOT / "icon.svg", DOCS / "icon.svg")
(DOCS / ".nojekyll").write_text("")

manifest = {
    "name": "NL Cue for Tablets",
    "short_name": "NL Cue",
    "description": "Audio cue player for live events. GO button, loops, fades, crossfades, waveform and level meter.",
    "id": "./",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "any",
    "background_color": "#060D1E",
    "theme_color": "#060D1E",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(DOCS / "manifest.webmanifest").write_text(json.dumps(manifest, indent=2) + "\n")

sw = """// NL Cue for Tablets: offline cache. Version changes with each release so tablets pick up updates.
const CACHE = "nlcue-v%s";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icon.svg", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "icons/apple-touch-icon.png"];

self.addEventListener("install", (e) => {
  e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", (e) => {
  e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter((k) => k.startsWith("nlcue-") && k !== CACHE).map((k) => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", (e) => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  // The app page: use the network when online so updates arrive, fall back to the cached copy offline.
  if (req.mode === "navigate") {
    e.respondWith(fetch(req).then((res) => { const copy = res.clone(); caches.open(CACHE).then((c) => c.put("index.html", copy)); return res; })
      .catch(() => caches.match("index.html")));
    return;
  }
  // App files and fonts: cached copy first, refreshed in the background.
  if (url.origin === location.origin || url.hostname.endsWith("fonts.googleapis.com") || url.hostname.endsWith("fonts.gstatic.com")) {
    e.respondWith(caches.open(CACHE).then((c) => c.match(req).then((hit) => {
      const net = fetch(req).then((res) => { if (res.ok || res.type === "opaque") c.put(req, res.clone()); return res; }).catch(() => hit);
      return hit || net;
    })));
  }
});
""" % version
(DOCS / "sw.js").write_text(sw)
print("Built NL Cue for Tablets", version, "->", DOCS)
