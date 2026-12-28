---
name: padrao-consumo
description: Pergunta quais modelos serão usados e aplica o padrão de consumo de tokens para Claude Sonnet e GPT Sol (Codex). Use ao começar a usar os agentes numa máquina ou projeto, ou quando pedirem para reduzir o consumo de tokens.
---

## 1. Pergunte antes de aplicar
Pergunte ao usuário: **quais modelos serão usados?** (ex.: Claude Sonnet, Claude Opus, GPT Sol no Codex, outros). Espere a resposta; não presuma pelo modelo desta sessão.

- **Claude Sonnet e/ou GPT Sol:** aplique o padrão abaixo, só a parte dos modelos informados (itens 3 a 7 valem para os dois) e diga o que foi aplicado, arquivo por arquivo, e o que ficou de fora.
- **Outros modelos:** não aplique nada. Informe que existe um padrão de consumo para Sonnet e Sol.

## 2. Padrão
1. **Codex (Sol)**, em `~/.codex/config.toml`:
   - `model_auto_compact_token_limit = 365000` e `model_reasoning_effort = "medium"`, ambos no topo, fora de qualquer `[seção]`;
   - antes de editar, copie o arquivo para `config.toml.bak-AAAAMMDD-HHMM`;
   - chave que já existe com outro valor: mostre o atual e o proposto e só troque com ok;
   - esforço `high` só em segurança, migração ou bug difícil.
2. **Claude Sonnet:** deixe a compactação automática em `auto` (compacta em torno de 365 mil). Não há valor oficial do limite documentado localmente: não afirme um.
3. **Uma sessão por tarefa.** Ao terminar, anote o checkpoint (em `docs/progresso/<ID>.md` ou na memória que você já usa) e abra uma sessão nova. Não retome sessão grande depois de pausa: o cache se perde e o contexto inteiro é cobrado de novo.
4. **Saídas curtas:** `git diff --stat` primeiro, depois o diff por arquivo; build e teste em modo silencioso, mostrando só o fim e os erros.
5. **Esperar** com uma chamada longa, não várias curtas.
6. **Docs com mais de ~20 KB:** não leia por inteiro, só a seção necessária. Histórico fica em arquivo separado do documento vivo.
7. **Imagens:** só as necessárias, reduzidas, uma vez.

## 3. Onde gravar as regras 3 a 7
Proponha o texto curto em `~/.codex/AGENTS.md` (Codex) e `~/.claude/CLAUDE.md` (Claude). Se o arquivo já existe, mostre o diff e não duplique o que já está lá. Só grave depois do ok.

## Workers do Orca
No texto (spec) de cada worker, inclua: "Uma sessão por tarefa: termine, anote o checkpoint e encerre; tarefa nova vai para worker novo."
