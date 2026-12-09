"""Rendert eine LinkedIn-Grafik aus einer HTML-Datei in diesem Ordner zu PNG (1200 x 627).

Aufruf (aus PowerShell, Edge muss installiert sein):
    python render.py 2026-12-15-entsorgungskosten-am-ende-der-nutzungsdauer

Liest <name>.html aus diesem Ordner und schreibt <name>-banner.png nach ../../Entwürfe/.
Gerendert wird in doppelter Auflösung und danach verkleinert, damit Schrift und Kanten sauber sind.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent.parent / "Entwürfe"


def render(name: str) -> Path:
    html = HERE / f"{name}.html"
    if not html.exists():
        raise SystemExit(f"Nicht gefunden: {html}")
    with tempfile.TemporaryDirectory() as tmp:
        shot = Path(tmp) / "shot.png"
        subprocess.run([
            EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--allow-file-access-from-files", "--force-device-scale-factor=2",
            "--window-size=1200,627", "--virtual-time-budget=3000",
            f"--user-data-dir={Path(tmp) / 'profile'}", f"--screenshot={shot}",
            html.as_uri(),
        ], check=True, capture_output=True)
        out = OUT_DIR / f"{name}-banner.png"
        Image.open(shot).convert("RGB").resize((1200, 627), Image.LANCZOS).save(out, optimize=True)
    return out


if __name__ == "__main__":
    for n in sys.argv[1:]:
        print(render(n))
