"""Testes dos arquivos da skill. Não medem o comportamento da IA.

Uso: python tests/regressao.py
"""
import pathlib
import re
import sys
import unittest
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import empacotar  # noqa: E402


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def bloco(caminho, limite):
    """Texto para colar: o bloco de código marcado com o limite de caracteres."""
    achado = re.search(rf"```text limite-{limite}\n(.*?)\n```", ler(caminho), re.S)
    assert achado, f"{caminho}: falta o bloco limite-{limite}"
    return achado.group(1)


class Skill(unittest.TestCase):
    def test_cabecalho(self):
        cab = re.match(r"---\n(.*?)\n---\n", ler("SKILL.md"), re.S).group(1)
        campos = dict(linha.split(": ", 1) for linha in cab.splitlines())
        self.assertRegex(campos["name"], r"^[a-z0-9-]{1,64}$")
        self.assertLessEqual(len(campos["description"]), 1024)
        self.assertNotRegex(campos["description"], r"[<>]")

    def test_links_de_referencia(self):
        for alvo in re.findall(r"\]\((references/[^)]+)\)", ler("SKILL.md")):
            self.assertTrue((RAIZ / alvo).is_file(), alvo)

    def test_regras_essenciais(self):
        textos = [ler("SKILL.md"), bloco("adapters/gpt/instrucoes.md", 5000),
                  bloco("adapters/gpt/instrucoes.md", 1500)]
        for texto in textos:
            baixo = texto.lower()
            for trecho in ("como você se descreveria", "serv", "não deduz"):
                self.assertIn(trecho, baixo)

    def test_limites_para_colar(self):
        for caminho in ("adapters/gpt/instrucoes.md", "adapters/copilot/instrucoes.md"):
            self.assertLessEqual(len(bloco(caminho, 5000)), 5000, caminho)
        self.assertLessEqual(len(bloco("adapters/gpt/instrucoes.md", 1500)), 1500)


class Pacotes(unittest.TestCase):
    def test_zips_em_dia(self):
        for nome, prefixo in empacotar.PACOTES.items():
            with zipfile.ZipFile(RAIZ / "dist" / nome) as z:
                esperado = {prefixo + a.relative_to(RAIZ).as_posix(): empacotar.conteudo(a)
                            for a in empacotar.arquivos()}
                self.assertEqual({n: z.read(n) for n in z.namelist()}, esperado, nome)


class Privacidade(unittest.TestCase):
    def test_sem_dados_privados(self):
        proibido = re.compile(r"@hotmail\.|@gmail\.|C:\\Users", re.I)
        for arq in RAIZ.rglob("*.md"):
            self.assertIsNone(proibido.search(arq.read_text(encoding="utf-8")), arq.name)


if __name__ == "__main__":
    unittest.main()
