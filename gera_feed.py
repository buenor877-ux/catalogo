"""Gera feed.csv (padrão Meta Commerce Manager / Google Merchant Center) a partir de produtos.js."""
import csv, json, sys
from pathlib import Path

repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent
BASE = "https://buenor877-ux.github.io/catalogo/"

src = (repo / "produtos.js").read_text(encoding="utf8")
produtos = json.loads(src[src.index("["): src.rindex("]") + 1])

linhas = []
for p in produtos:
    specs = dict(p["specs"])
    partes = [p["desc"].strip() or p["nome"] + "."]
    partes += [f"{k}: {v}." for k, v in p["specs"] if k != "Homologação Anatel"]
    partes.append("Frete grátis. Pix ou cartão em até 12x. Peça pelo WhatsApp.")
    linhas.append({
        "id": p["cod"],
        "title": p["nome"][:150],
        "description": " ".join(partes)[:5000],
        "availability": "in stock",
        "condition": "new",
        "price": f"{p['preco']:.2f} BRL",
        "link": f"{BASE}#{p['cod']}",
        "image_link": BASE + p["img"],
        "brand": specs.get("Marca", "Genérico"),
        "identifier_exists": "no",
        "product_type": p["cat"],
    })

saida = repo / "feed.csv"
with saida.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(linhas[0]))
    w.writeheader()
    w.writerows(linhas)
print(f"{len(linhas)} produtos -> {saida}")
