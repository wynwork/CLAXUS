from pathlib import Path
import ast, json, sys
base=Path(__file__).resolve().parent
required=["index.html","styles.css","app.js","manifest.webmanifest","sw.js","assets/claxus-logo.png","server/server.py","requirements.txt","browser-extension/manifest.json","browser-extension/background.js","browser-extension/content.js","desktop/main.cjs","desktop/package.json","capacitor.config.json","START-CLAXUS-WINDOWS.bat","START-CLAXUS-MAC-LINUX.sh"]
missing=[x for x in required if not (base/x).is_file()]
if missing: raise SystemExit("Missing: "+", ".join(missing))
ast.parse((base/"server/server.py").read_text())
for x in ["manifest.webmanifest","browser-extension/manifest.json","desktop/package.json","capacitor.config.json"]: json.loads((base/x).read_text())
print("CLAXUS source package checks passed")
print("Required files:",len(required))
print("Note: native installers and hosted social-source API are not part of this source package.")
