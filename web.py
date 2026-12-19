import os, sys
from pathlib import Path
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE / "server"))
import server as claxus_server

if __name__ == "__main__":
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "8080"))
    print(f"CLAXUS Web listening on {host}:{port}")
    claxus_server.ThreadingHTTPServer((host, port), claxus_server.Handler).serve_forever()
