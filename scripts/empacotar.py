"""Gera os pacotes .zip (dist/) a partir de SKILL.md e references/.

Uso: python scripts/empacotar.py
Claude pede a pasta da skill na raiz do zip; Gemini pede o SKILL.md na raiz.
"""
import pathlib
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
NOME = "racial-literacy-ai"
PACOTES = {f"{NOME}-claude.zip": f"{NOME}/", f"{NOME}-gemini.zip": ""}


def arquivos():
    return [RAIZ / "SKILL.md", *sorted((RAIZ / "references").glob("*.md"))]


def conteudo(caminho):
    return caminho.read_bytes().replace(b"\r\n", b"\n")


def main():
    destino = RAIZ / "dist"
    destino.mkdir(exist_ok=True)
    for nome, prefixo in PACOTES.items():
        with zipfile.ZipFile(destino / nome, "w", zipfile.ZIP_DEFLATED) as z:
            for arq in arquivos():
                z.writestr(prefixo + arq.relative_to(RAIZ).as_posix(), conteudo(arq))
        print("gerado", nome)


if __name__ == "__main__":
    main()
