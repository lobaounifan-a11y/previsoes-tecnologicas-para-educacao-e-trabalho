"""Monta aula-tecnologia.html (arquivo único) a partir de src.html e assets/."""
import base64
import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ASSETS = AQUI / "assets"


def imagem(nome):
    return "data:image/webp;base64," + base64.b64encode((ASSETS / nome).read_bytes()).decode()


def embutir(arquivo, tipo):
    return f"data:image/{tipo};base64," + base64.b64encode(arquivo.read_bytes()).decode()


ilustracoes = {f.stem: embutir(f, "svg+xml") for f in sorted((ASSETS / "ilustracoes").glob("*.svg"))}
# fotos.json: nome -> [legenda, crédito, página de origem]
legendas = ASSETS / "fotos" / "fotos.json"
fotos = {
    nome: [embutir(ASSETS / "fotos" / f"{nome}.webp", "webp"), *dados]
    for nome, dados in (json.loads(legendas.read_text(encoding="utf-8")) if legendas.exists() else {}).items()
}

html = (AQUI / "src.html").read_text(encoding="utf-8")
for chave, valor in {
    "LOGO": imagem("logo.webp"),
    "AV": imagem("avatar.webp"),
    "BU": imagem("avatar-busto.webp"),
    "IMG": json.dumps(ilustracoes),
    "FOTO": json.dumps(fotos, ensure_ascii=False).replace("</", "<\\/"),
    "LAND": (ASSETS / "land.json").read_text(),
}.items():
    html = html.replace(f"@@{chave}@@", valor)
(AQUI / "aula-tecnologia.html").write_text(html, encoding="utf-8")
