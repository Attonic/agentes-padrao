# Decisões — Otimização dos agentes padrão

Registro factual das decisões tomadas na branch `Attonic/otimizar-agentes` (a partir da `main` em `86e4c2b`).

## O que mudou e por quê

1. **Enxugamento dos prompts (`agents/*.md`):** redução de redundâncias e descrições mais curtas no frontmatter, movendo o template duplicado de entrega (`STATUS: PRONTO PARA REVISÃO` / `STATUS: BLOQUEADO`) dos devs para `skills/entrega-tarefa/SKILL.md` (carregada sob demanda). Nenhuma regra de segurança, fluxo ou anti-adulteração de testes foi removida.
   - Total nos 6 agentes: **18.955 B → 14.678 B (-22,6% no arquivo; -24,5% no corpo)**, ou de ~4.615 para ~3.581 tokens estimados (`chars / 4`).
2. **Princípio Ponytail nos devs e no revisor (`dev-back-agent`, `dev-front-agent`, `reviewer-agent`):** escada de mudança mínima completa (reutilizar antes de criar), ao menos um teste objetivo para lógica de risco nova, convenção `shortcut: <limite>, <quando revisar>`, revisão considerando chamadores conectados e proposta da menor correção eficaz. Atribuição MIT em `THIRD_PARTY_NOTICES.md`.
3. **Segurança em duas camadas (`security-agent`, `auditoria-appsec`, `revisao-spring-angular`):**
   - **Camada 1 (toda tarefa, leve):** `reviewer-agent` + `revisao-spring-angular` no diff da branch.
   - **Camada 2 (pré-release, profunda em 6 fases):** `security-agent` + `auditoria-appsec` (`--model opus`), acionada só antes de release, após mudança grande em autenticação/permissão/dinheiro/dados ou pedido explícito — com validação adversarial e separação entre `confirmado` (com severidade) e `precisa validação` (sem severidade).
4. **Esforço por papel (`effort: medium`):** confirmado na documentação oficial do Claude Code e na versão instalada (`2.1.358`) que o frontmatter YAML de subagentes aceita `effort` nativamente. Aplicado `effort: medium` em `plan-agent` e `reviewer-agent`.
5. **Runner de evals (`evals/rodar.py`):** passa a usar o `agents/reviewer-agent.md` da branch atual (em vez do symlink de `~/.claude/agents/`), aceita `--esforco` (repassado a `--effort`) e registra tokens, `total_cost_usd` e tempo em `evals/saida/resumo.json`.

## Resultado do teste A/B (`reviewer-agent`, 3 repetições × 7 casos = 21 execuções por variante)

| Métrica | A: `sonnet` + `effort: medium` | B: `haiku` (sem `--effort`) |
| --- | --- | --- |
| Acertos | **21/21 (100%)** | 19/21 (90,5%) |
| Falsos positivos (`05-controle-limpo`) | **0/3** | 2/3 (`DEVE AJUSTAR` exigindo testes além do escopo) |
| `TAG:` na 1ª linha | **21/21 (100%)** | 20/21 (95,2%) |
| Skill `revisao-spring-angular` carregada | 18/18 (100%) | 18/18 (100%) |
| Tokens totais | **1,84M** (1.795.239 entrada + 46.560 saída) | 3,05M (2.943.876 entrada + 101.412 saída) |
| Tempo total | **365 s** (~17,4 s/run) | 577 s (~27,5 s/run) |
| Custo (preço de tabela) | US$ 2,21 (~US$ 0,11/run) | **US$ 0,17** (~US$ 0,008/run) |

## Decisão do dono sobre modelos

- **Manter `sonnet` em todos os 6 agentes** (nenhum agente padrão usa `haiku`).
- **`plan-agent` e `reviewer-agent`:** `model: sonnet` com `effort: medium`.
- **Escalonamento para `opus`:** mantido pelo `tl-agent` para módulo novo, mudança de arquitetura, área crítica ou após 2 falhas de um dev em `sonnet`; e via `--model opus` no `security-agent` para auditoria completa pré-release.
- **Motivo:** apesar do preço unitário menor do `haiku`, os 2/3 de falsos positivos no controle limpo geram retrabalho caro no dev em `sonnet` e mais lentidão (+58% de tempo) e tokens (+65%).
- **Confirmação final:** rodada única de `python3 evals/rodar.py` com o frontmatter final (`sonnet` + `effort: medium`) passou **7/7** em 115,2 s (596.336 tokens, US$ 0,72 preço de tabela, `05-controle-limpo` = `APROVADO`).

## Limites da medição

- Apenas o `reviewer-agent` tem eval automatizada; os demais agentes e as skills não têm suíte automatizada.
- A suíte tem 7 casos pequenos sem build nem testes executáveis (e apenas 1 caso de controle limpo).
- No A/B, `haiku` foi testado sem `--effort` (padrão); o comportamento de `haiku` com `effort: medium` não foi medido.
- `total_cost_usd` reflete preço de tabela (`list`) reportado pelo Claude Code, não o consumo exato das janelas do plano de assinatura.

## Ideias do `solanabr/ai-kit` deixadas de fora

- **MCP `context-mode`:** ajuda a comprimir saídas grandes fora da janela de contexto, mas suas ferramentas `ctx_execute` executam código em subprocesso fora do sandbox do sistema operacional; não foi adotado para evitar ampliar superfície de execução sem política de bloqueio dedicada.
- **Relatórios em páginas HTML locais vinculadas:** deixado de fora por ser opcional; os relatórios longos já são gravados em Markdown (`docs/progresso/`, `docs/seguranca/`) e atendem sem adicionar scripts extras ao repositório.

## Pendências

- **`scripts/gerar_antigravity.py` (na `main`, não commitado):** quando for integrado, precisa aceitar ou ignorar o campo `effort` presente no frontmatter YAML de `agents/plan-agent.md` e `agents/reviewer-agent.md` (o `scripts/gerar_codex.py` já foi ajustado e validado localmente).
