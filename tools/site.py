"""Make the published site: app/dist/index.html plus the installable-app files (manifest, offline worker, icons).
The page gets a Content Security Policy: the browser runs only the page's own inline script (allowed by its hash,
computed here at each build) and the private module (a blob: script the page makes itself), and talks only to
GitHub's API. Anything injected into the page, or loaded from elsewhere, is refused, so it cannot read the token.
Usage: python3 tools/build_app.py && python3 tools/site.py _site"""
import base64, hashlib, os, re, shutil, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = sys.argv[1] if len(sys.argv) > 1 else "_site"
page = open(os.path.join(ROOT, "app", "dist", "index.html"), encoding="utf-8").read()
hashes = ["'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode() + "'"
          for m in re.finditer(r"<script>(.*?)</script>", page, re.S)]
if not hashes:
    sys.exit("site.py: no inline script found, the CSP would block the app")
if re.search(r"\son[a-z]+=\"", page):
    sys.exit("site.py: an inline on…= handler is in the page; the CSP would block it")
rules = {
    "default-src": "'self'",
    "script-src": " ".join(hashes) + " blob:",
    "style-src": "'self' 'unsafe-inline'",
    "font-src": "'self' data:",
    "img-src": "'self' data: blob: https://cdn.shopify.com https://lingualism.com",
    "media-src": "'self' blob:",
    "connect-src": "'self' https://api.github.com https://gist.githubusercontent.com",
    "worker-src": "'self'",
    "manifest-src": "'self'",
    "object-src": "'none'",
    "base-uri": "'none'",
}
meta = '<meta http-equiv="Content-Security-Policy" content="' + "; ".join(f"{k} {v}" for k, v in rules.items()) + '">'
page = page.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n' + meta, 1)
build = hashlib.sha1(page.encode()).hexdigest()[:10]
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)
for f in os.listdir(os.path.join(ROOT, "app", "pwa")):
    src = os.path.join(ROOT, "app", "pwa", f)
    if f == "sw.js":
        open(os.path.join(out, f), "w").write(open(src).read().replace("__BUILD__", build))
    else:
        shutil.copy(src, out)
# the recordings the page uses (audio/<key>.mp3), fetched when played
used = sorted(set(re.findall(r'"au":"([0-9a-f]{12})"', page)))
if used:
    os.makedirs(os.path.join(out, "audio"), exist_ok=True)
    for k in used + ["LICENSE"]:
        f = k + (".md" if k == "LICENSE" else ".mp3")
        shutil.copy(os.path.join(ROOT, "audio", f), os.path.join(out, "audio", f))
open(os.path.join(out, ".nojekyll"), "w").close()
print(f"{out}: installable site, build {build}, {len(used)} recordings")
