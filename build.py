"""Monta aula-tecnologia.html (arquivo único) a partir de src.html e assets/."""
import base64
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ASSETS = AQUI / "assets"


def imagem(nome):
    return "data:image/webp;base64," + base64.b64encode((ASSETS / nome).read_bytes()).decode()


html = (AQUI / "src.html").read_text(encoding="utf-8")
for chave, valor in {
    "LOGO": imagem("logo.webp"),
    "AV": imagem("avatar.webp"),
    "BU": imagem("avatar-busto.webp"),
    "LAND": (ASSETS / "land.json").read_text(),
}.items():
    html = html.replace(f"@@{chave}@@", valor)
(AQUI / "aula-tecnologia.html").write_text(html, encoding="utf-8")
