"""Make the published site: app/dist/index.html plus the installable-app files (manifest, offline worker, icons).
Usage: python3 tools/build_app.py && python3 tools/site.py _site"""
import os, shutil, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
out = sys.argv[1] if len(sys.argv) > 1 else "_site"
os.makedirs(out, exist_ok=True)
shutil.copy(os.path.join(ROOT, "app", "dist", "index.html"), out)
for f in os.listdir(os.path.join(ROOT, "app", "pwa")):
    shutil.copy(os.path.join(ROOT, "app", "pwa", f), out)
open(os.path.join(out, ".nojekyll"), "w").close()
print(out, sorted(os.listdir(out)))
