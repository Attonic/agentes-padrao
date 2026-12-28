#!/usr/bin/env python3
"""Gera codex/<agente>.toml a partir de agents/<agente>.md. Com --instalar, copia para ~/.codex/agents/."""
import json
import pathlib
import shutil
import sys
import tomllib

RAIZ = pathlib.Path(__file__).resolve().parent.parent

NOTA = """Notas para o Codex (o texto abaixo foi escrito para o Claude Code):
- "Agent" e "subagente" são os subagentes do Codex.
- Ignore nomes de modelo (Haiku, Sonnet, Opus) e níveis de esforço do Claude Code. Onde pede Opus, use o modelo mais forte disponível; onde pede Haiku, um modelo rápido/econômico basta.
- "Carregue a skill X" significa usar a skill X.
- Onde se lê `CLAUDE.md`, leia `AGENTS.md` ou `CLAUDE.md`.
- Os limites de cada papel (não editar, não integrar) valem mesmo que a ferramenta permita.
"""


def ler_agente(caminho):
    _, cabecalho, corpo = caminho.read_text(encoding="utf-8").split("---", 2)
    campos = dict(linha.split(": ", 1) for linha in cabecalho.strip().splitlines())
    return campos["name"], campos["description"], corpo.strip()


def main():
    saida = RAIZ / "codex"
    saida.mkdir(exist_ok=True)
    for origem in sorted((RAIZ / "agents").glob("*.md")):
        nome, descricao, corpo = ler_agente(origem)
        instrucoes = f"{NOTA}\n{corpo}\n"
        assert "'''" not in instrucoes, origem
        texto = (
            f"# Gerado de agents/{origem.name} por scripts/gerar_codex.py. Não edite.\n"
            f"name = {json.dumps(nome, ensure_ascii=False)}\n"
            f"description = {json.dumps(descricao, ensure_ascii=False)}\n"
            f"developer_instructions = '''\n{instrucoes}'''\n"
        )
        assert tomllib.loads(texto)["developer_instructions"] == instrucoes, origem
        destino = saida / f"{nome}.toml"
        destino.write_text(texto, encoding="utf-8")
        if "--instalar" in sys.argv:
            pasta = pathlib.Path.home() / ".codex" / "agents"
            pasta.mkdir(parents=True, exist_ok=True)
            shutil.copy(destino, pasta / destino.name)
        print(destino.relative_to(RAIZ))


if __name__ == "__main__":
    main()
