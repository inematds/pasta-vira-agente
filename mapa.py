#!/usr/bin/env python3
"""mapa.py — mantém e confere o mapa (AGENTS.md) de uma pasta-agente.

Uso:
  python3 mapa.py conferir <pasta>     # aponta problemas; sai com 1 se houver
  python3 mapa.py atualizar <pasta>    # reescreve a árvore no AGENTS.md e confere

Confere:
  - AGENTS.md existe e não passa do teto de linhas (padrão 60, --teto N);
  - toda subpasta tem contexto.md;
  - todo link [x](arquivo) do AGENTS.md e dos contexto.md aponta para algo que existe;
  - CLAUDE.md e GEMINI.md (se existirem) apontam para o AGENTS.md.
Só biblioteca padrão.
"""
import argparse
import re
import sys
from pathlib import Path

TETO_PADRAO = 60
INICIO = "<!-- arvore:inicio -->"
FIM = "<!-- arvore:fim -->"
IGNORAR = {".git", "__pycache__", ".DS_Store", "node_modules", ".venv"}
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def subpastas(raiz: Path):
    for p in sorted(raiz.rglob("*")):
        if p.is_dir() and not any(parte in IGNORAR or parte.startswith(".")
                                  for parte in p.relative_to(raiz).parts):
            yield p


def arvore(raiz: Path, nivel_max: int = 2) -> list:
    linhas = []

    def anda(pasta: Path, prefixo: str, nivel: int):
        itens = [p for p in sorted(pasta.iterdir(), key=lambda x: (x.is_file(), x.name))
                 if p.name not in IGNORAR and not p.name.startswith(".")]
        for p in itens:
            if p.is_dir():
                n = sum(1 for _ in p.rglob("*") if _.is_file())
                linhas.append(f"{prefixo}{p.name}/  ({n} arquivos)")
                if nivel < nivel_max:
                    anda(p, prefixo + "  ", nivel + 1)
            elif nivel > 1 or p.name in {"regras.md"}:
                linhas.append(f"{prefixo}{p.name}")

    anda(raiz, "", 1)
    return linhas


def atualizar(raiz: Path) -> bool:
    mapa = raiz / "AGENTS.md"
    if not mapa.exists():
        return False
    texto = mapa.read_text(encoding="utf-8")
    if INICIO not in texto or FIM not in texto:
        return False
    bloco = "\n".join([INICIO, "```text"] + arvore(raiz) + ["```", FIM])
    novo = re.sub(re.escape(INICIO) + r".*?" + re.escape(FIM), lambda _: bloco, texto, flags=re.S)
    mapa.write_text(novo, encoding="utf-8")
    return True


def conferir(raiz: Path, teto: int = TETO_PADRAO) -> list:
    problemas = []
    mapa = raiz / "AGENTS.md"
    if not mapa.exists():
        return ["falta o AGENTS.md (o mapa da pasta)"]
    linhas = mapa.read_text(encoding="utf-8").splitlines()
    if len(linhas) > teto:
        problemas.append(f"AGENTS.md tem {len(linhas)} linhas; o teto é {teto}. "
                         "Mova o detalhe para o contexto.md da subpasta.")
    for pasta in subpastas(raiz):
        if not (pasta / "contexto.md").exists():
            problemas.append(f"subpasta sem contexto.md: {pasta.relative_to(raiz)}/")
    for doc in [mapa] + sorted(raiz.rglob("contexto.md")):
        for alvo in LINK.findall(doc.read_text(encoding="utf-8")):
            if re.match(r"^[a-z]+:", alvo) or alvo.startswith("#"):
                continue
            if not (doc.parent / alvo.split("#")[0]).exists():
                problemas.append(f"link quebrado em {doc.relative_to(raiz)}: {alvo}")
    for nome in ("CLAUDE.md", "GEMINI.md"):
        f = raiz / nome
        if f.exists() and "AGENTS.md" not in f.read_text(encoding="utf-8"):
            problemas.append(f"{nome} não aponta para o AGENTS.md")
    return problemas


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("acao", choices=["conferir", "atualizar"])
    ap.add_argument("pasta", nargs="?", default=".")
    ap.add_argument("--teto", type=int, default=TETO_PADRAO)
    a = ap.parse_args(argv)
    raiz = Path(a.pasta).resolve()
    if a.acao == "atualizar":
        print("árvore atualizada no AGENTS.md" if atualizar(raiz)
              else "AGENTS.md sem os marcadores de árvore; nada reescrito")
    problemas = conferir(raiz, a.teto)
    if problemas:
        print(f"REPROVADO: {len(problemas)} problema(s) em {raiz.name}/")
        for p in problemas:
            print(f"  - {p}")
        return 1
    n = len((raiz / "AGENTS.md").read_text(encoding="utf-8").splitlines())
    print(f"APROVADO: {raiz.name}/ — mapa com {n} linhas (teto {a.teto}), "
          "toda subpasta tem contexto.md, nenhum link quebrado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
