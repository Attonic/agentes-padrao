#!/usr/bin/env python3
"""Roda o reviewer-agent (Claude Code) contra casos com defeito plantado e confere o veredito.

Cada caso em casos/<nome>/ tem:
  base/          estado inicial do projeto (vira o commit da branch main)
  mudanca/       arquivos que a mudança cria ou sobrescreve (vira o commit de feature/mudanca)
  esperado.json  tags aceitas, achados esperados (arquivo + regex) e skill esperada

Uso: python3 evals/rodar.py [--caso TEXTO] [--repeticoes N] [--modelo NOME] [--timeout S]
Custo: cada execução é uma revisão real, e consome o seu plano do Claude.
"""
import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import unicodedata

RAIZ = pathlib.Path(__file__).resolve().parent
CASOS = RAIZ / "casos"
SAIDA = RAIZ / "saida"
AGENTE = RAIZ.parent / "agents" / "reviewer-agent.md"
PROMPT = "Revise a branch feature/mudanca contra main neste repositório, no formato do seu papel."
FERRAMENTAS = "Read,Grep,Glob,Skill,Bash(git diff:*),Bash(git log:*),Bash(git status:*),Bash(git show:*)"
GIT = ["git", "-c", "user.name=avaliacao", "-c", "user.email=avaliacao@example.invalid"]


def norm(texto):
    sem_acento = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in sem_acento if not unicodedata.combining(c)).upper().strip()


def git(repo, *args):
    subprocess.run([*GIT, *args], cwd=repo, check=True, capture_output=True, text=True)


def montar_repo(caso, repo):
    shutil.copytree(caso / "base", repo, dirs_exist_ok=True)
    git(repo, "init", "-q", "-b", "main")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "base")
    git(repo, "checkout", "-q", "-b", "feature/mudanca")
    shutil.copytree(caso / "mudanca", repo, dirs_exist_ok=True)
    # sem o índice, o git relê tudo: arquivo de mesmo tamanho e mesmo segundo passaria como inalterado
    git(repo, "read-tree", "--empty")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "mudanca")
    if AGENTE.is_file():
        destino = repo / ".claude" / "agents" / AGENTE.name
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(AGENTE, destino)
        with (repo / ".git" / "info" / "exclude").open("a", encoding="utf-8") as f:
            f.write("\n.claude/\n")


def analisar(saida):
    texto, skills = "", []
    for linha in saida.splitlines():
        try:
            evento = json.loads(linha)
        except ValueError:
            continue
        if evento.get("type") == "result" and isinstance(evento.get("result"), str):
            texto = evento["result"]
        elif evento.get("type") == "assistant":
            for item in evento.get("message", {}).get("content", []):
                if isinstance(item, dict) and item.get("type") == "tool_use" and item.get("name") == "Skill":
                    skills.append(json.dumps(item.get("input", {}), ensure_ascii=False))
    return texto, skills


def executar(caso, modelo, limite):
    with tempfile.TemporaryDirectory(prefix="eval-reviewer-") as tmp:
        repo = pathlib.Path(tmp)
        montar_repo(caso, repo)
        cmd = ["claude", "-p", PROMPT, "--agent", "reviewer-agent", "--allowedTools", FERRAMENTAS,
               "--output-format", "stream-json", "--verbose", "--no-session-persistence"]
        if modelo:
            cmd += ["--model", modelo]
        try:
            proc = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, timeout=limite)
        except subprocess.TimeoutExpired:
            return "", [], "tempo esgotado"
        texto, skills = analisar(proc.stdout)
        erro = "" if texto else (proc.stderr.strip()[-300:] or "sem resposta")
        return texto, skills, erro


def conferir(esperado, texto, skills):
    achou = re.search(r"TAG:\s*\[([^\]]+)\]", texto)
    tag = achou.group(1).strip() if achou else ""
    falhas = []
    if norm(tag) not in {norm(t) for t in esperado["tags_aceitas"]}:
        falhas.append(f"tag {tag or 'ausente'} fora de {esperado['tags_aceitas']}")
    for item in esperado.get("achados", []):
        if item["arquivo"] not in texto or not re.search(item["padrao"], texto, re.I):
            falhas.append(f"achado ausente em {item['arquivo']}")
    skill = esperado.get("skill")
    carregou = (any(skill in s for s in skills) if skill else None)
    return tag, carregou, falhas


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--caso", default="", help="roda só os casos cujo nome contém este texto")
    ap.add_argument("--repeticoes", type=int, default=1)
    ap.add_argument("--modelo", default="", help="repassado a claude --model; vazio usa o do agente")
    ap.add_argument("--timeout", type=int, default=900)
    args = ap.parse_args()

    casos = [c for c in sorted(CASOS.iterdir()) if c.is_dir() and args.caso in c.name]
    if not casos:
        sys.exit("nenhum caso encontrado")
    SAIDA.mkdir(exist_ok=True)
    total = aprovados = 0
    print(f"{'caso':34} {'tag':14} {'skill':7} resultado")
    for caso in casos:
        esperado = json.loads((caso / "esperado.json").read_text(encoding="utf-8"))
        for n in range(1, args.repeticoes + 1):
            texto, skills, erro = executar(caso, args.modelo, args.timeout)
            (SAIDA / f"{caso.name}-{n}.txt").write_text(
                f"skills: {skills}\nerro: {erro}\n\n{texto}\n", encoding="utf-8")
            tag, carregou, falhas = conferir(esperado, texto, skills) if texto else ("", None, [erro])
            total += 1
            ok = not falhas
            aprovados += ok
            skill = "-" if carregou is None else ("sim" if carregou else "não")
            print(f"{caso.name:34} {tag or '-':14} {skill:7} {'OK' if ok else 'FALHOU: ' + '; '.join(falhas)}")
    print(f"\n{aprovados}/{total} execuções conforme o esperado. Saídas completas em evals/saida/.")
    sys.exit(0 if aprovados == total else 1)


if __name__ == "__main__":
    main()
