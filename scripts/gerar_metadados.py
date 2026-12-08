"""Gera metadados/metadados.csv a partir do planejamento da base e dos arquivos em dados/.

Cada linha do CSV é uma imagem planejada:
    5 classes x 3 objetos x 3 fundos x 4 iluminações x 3 repetições = 540 imagens.

O nome do arquivo também carrega os metadados (padrão):
    {classe}_{objeto}_{fundo}_{local}_{periodo}_{repeticao}.jpg
    ex.: caneca_o01_f1_dentro_noite_r2.jpg

Para incluir novas fotos, basta salvá-las em dados/{classe}/ com esse nome e rodar:
    python scripts/gerar_metadados.py
As linhas correspondentes passam de "pendente" para "coletada", com resolução e tamanho.
"""

import csv
import re
import sys
from itertools import product
from pathlib import Path

from PIL import Image, ImageOps

RAIZ = Path(__file__).resolve().parent.parent
DADOS = RAIZ / "dados"
META = RAIZ / "metadados"

EXTENSOES = {".jpg", ".jpeg", ".png"}
PADRAO = re.compile(
    r"^(?P<classe>[a-z]+)_(?P<objeto>o\d{2})_(?P<fundo>f\d)_"
    r"(?P<local>dentro|fora)_(?P<periodo>dia|noite)_(?P<rep>r\d)$"
)
REPETICOES = ["r1", "r2", "r3"]


def ler_csv(nome):
    with open(META / nome, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def arquivos_presentes():
    """Mapeia o nome-base de cada imagem em dados/ para o seu caminho."""
    achados, invalidos = {}, []
    for p in sorted(DADOS.rglob("*")):
        if p.suffix.lower() not in EXTENSOES:
            continue
        m = PADRAO.match(p.stem)
        if not m or m["classe"] != p.parent.name:
            invalidos.append(p.relative_to(RAIZ).as_posix())
            continue
        achados[p.stem] = p
    return achados, invalidos


def main():
    classes = [c["classe"] for c in ler_csv("classes.csv")]
    objetos = {}
    for o in ler_csv("objetos.csv"):
        objetos.setdefault(o["classe"], []).append(o["objeto_id"])
    fundos = [f["fundo_id"] for f in ler_csv("fundos.csv")]
    iluminacoes = ler_csv("iluminacoes.csv")

    presentes, invalidos = arquivos_presentes()
    linhas = []
    for classe in classes:
        for obj, fundo, ilum, rep in product(objetos[classe], fundos, iluminacoes, REPETICOES):
            base = f"{classe}_{obj}_{fundo}_{ilum['local']}_{ilum['periodo']}_{rep}"
            caminho = presentes.pop(base, None)
            linha = {
                "arquivo": caminho.name if caminho else f"{base}.jpg",
                "caminho": (caminho or DADOS / classe / f"{base}.jpg").relative_to(RAIZ).as_posix(),
                "classe": classe,
                "objeto_id": obj,
                "fundo_id": fundo,
                "iluminacao_id": ilum["iluminacao_id"],
                "local": ilum["local"],
                "periodo": ilum["periodo"],
                "repeticao": rep,
                "status": "coletada" if caminho else "pendente",
                "linhas": "",
                "colunas": "",
                "bytes": "",
            }
            if caminho:
                with Image.open(caminho) as im:
                    largura, altura = ImageOps.exif_transpose(im).size
                linha.update(linhas=altura, colunas=largura, bytes=caminho.stat().st_size)
            linhas.append(linha)

    with open(META / "metadados.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)

    coletadas = sum(l["status"] == "coletada" for l in linhas)
    print(f"metadados.csv: {len(linhas)} imagens planejadas, {coletadas} coletadas.")
    fora_do_plano = invalidos + [p.relative_to(RAIZ).as_posix() for p in presentes.values()]
    if fora_do_plano:
        print("Atenção: arquivos fora do padrão de nome ou do planejamento:", file=sys.stderr)
        for p in fora_do_plano:
            print("  ", p, file=sys.stderr)


if __name__ == "__main__":
    main()
