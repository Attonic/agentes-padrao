#!/usr/bin/env python3
"""Consumo de tokens do Codex e do Claude Code por projeto e dia. Somente leitura, sem rede.

Uso: python3 scripts/consumo.py [--dias N]   (padrão: 7; datas em horário local)
Lê ~/.codex/sessions e ~/.claude/projects (respeita CODEX_HOME e CLAUDE_CONFIG_DIR).
"""
import argparse
import collections
import datetime as dt
import json
import os
import pathlib

CASA = pathlib.Path.home()
CONTEXTO_ALTO = 200_000
ENTRADA_ALTA = 20_000_000


def projeto(cwd):
    if not cwd:
        return "?"
    partes = pathlib.Path(cwd).parts
    # worktrees do Orca: .../workspaces/<projeto>/<worktree>
    if "workspaces" in partes[:-1]:
        return partes[partes.index("workspaces") + 1]
    return partes[-1]


def arquivos(desde):
    codex = pathlib.Path(os.environ.get("CODEX_HOME") or CASA / ".codex") / "sessions"
    claude = [CASA / ".claude" / "projects", *CASA.glob(".config/orca/claude-profiles/*/home/projects")]
    if os.environ.get("CLAUDE_CONFIG_DIR"):
        claude.append(pathlib.Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects")
    vistos = set()
    for ferramenta, raiz in [("codex", codex), *(("claude", r) for r in claude)]:
        for f in raiz.rglob("*.jsonl"):
            real = f.resolve()
            if real not in vistos and real.stat().st_mtime >= desde.timestamp():
                vistos.add(real)
                yield ferramenta, real


def linhas(f):
    with f.open(errors="replace") as arq:
        for linha in arq:
            if '"token_count"' in linha or '"usage"' in linha or '"session_meta"' in linha:
                try:
                    yield json.loads(linha)
                except ValueError:
                    pass


def chamadas(ferramenta, f):
    """Gera (id, quando, cwd, entrada_total, cache, saida, contexto)."""
    cwd, anterior = None, {}
    for o in linhas(f):
        p = o.get("payload") or {}
        if ferramenta == "codex":
            if o.get("type") == "session_meta":
                cwd = cwd or p.get("cwd")
            elif p.get("type") == "token_count" and p.get("info"):
                total = p["info"].get("total_token_usage") or {}
                if total == anterior:
                    continue
                ultimo = p["info"].get("last_token_usage") or {}

                def delta(chave):
                    d = total.get(chave, 0) - anterior.get(chave, 0)
                    return d if d >= 0 else ultimo.get(chave, 0)

                yield (None, o.get("timestamp"), cwd, delta("input_tokens"), delta("cached_input_tokens"),
                       delta("output_tokens"), ultimo.get("input_tokens", 0))
                anterior = total
        else:
            m = o.get("message")
            u = m.get("usage") if isinstance(m, dict) else None
            if o.get("type") != "assistant" or not u:
                continue
            cache = u.get("cache_read_input_tokens") or 0
            entrada = cache + (u.get("input_tokens") or 0) + (u.get("cache_creation_input_tokens") or 0)
            cwd = cwd or o.get("cwd")
            yield m.get("id"), o.get("timestamp"), cwd, entrada, cache, u.get("output_tokens") or 0, entrada


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dias", type=int, default=7)
    dias = max(ap.parse_args().dias, 1)
    agora = dt.datetime.now().astimezone()
    desde = (agora - dt.timedelta(days=dias - 1)).replace(hour=0, minute=0, second=0, microsecond=0)

    # o Claude repete a mesma resposta em várias linhas (e em sessões retomadas): vale a última por id
    unicas = {}
    for ferramenta, f in arquivos(desde):
        sessao = f.stem[-36:][:8] if ferramenta == "codex" else f.stem[:14]
        for n, (ident, quando, cwd, *valores) in enumerate(chamadas(ferramenta, f)):
            if not quando:
                continue
            momento = dt.datetime.fromisoformat(quando.replace("Z", "+00:00")).astimezone()
            if momento >= desde:
                unicas[ident or (str(f), n)] = (ferramenta, momento.date(), projeto(cwd), sessao, valores)

    por_dia = collections.defaultdict(lambda: [0, 0, 0])
    sessoes = collections.defaultdict(lambda: [0, 0])
    for ferramenta, data, proj, sessao, (entrada, cache, saida, contexto) in unicas.values():
        soma = por_dia[data, ferramenta, proj]
        soma[0] += entrada
        soma[1] += entrada - cache
        soma[2] += saida
        s = sessoes[ferramenta, proj, sessao]
        s[0] += entrada
        s[1] = max(s[1], contexto)

    def m(n):
        return f"{n / 1e6:.1f}"

    print(f"Consumo desde {desde:%d/%m} (milhões de tokens; nova = entrada fora do cache)")
    print(f"{'dia':6}{'agente':8}{'projeto':22}{'entrada':>9}{'nova':>7}{'saída':>7}")
    ordem = sorted(por_dia.items(), key=lambda kv: (-kv[0][0].toordinal(), -kv[1][0]))
    for (data, ferramenta, proj), (entrada, nova, saida) in ordem:
        if entrada >= 500_000:
            print(f"{data:%d/%m} {ferramenta:8}{proj[:21]:22}{m(entrada):>9}{m(nova):>7}{m(saida):>7}")
    print("(linhas abaixo de 0,5 M omitidas)")

    alertas = sorted(((v, k) for k, v in sessoes.items() if v[1] > CONTEXTO_ALTO or v[0] > ENTRADA_ALTA), reverse=True)
    print(f"\nAlertas: {len(alertas)} sessões com contexto > 200 mil ou > 20 M de entrada (10 maiores)")
    for (entrada, pico), (ferramenta, proj, sessao) in alertas[:10]:
        print(f"  {ferramenta:7}{proj[:21]:22}{sessao:15}entrada {m(entrada):>6} M  pico {pico // 1000} mil")


if __name__ == "__main__":
    main()
