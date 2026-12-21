# Meus agentes padrão

| Agente | Papel | Modelo |
| --- | --- | --- |
| `tl-agent` | escolhe a rota, delega e para para a sua avaliação | Sonnet |
| `plan-agent` | plano curto, sem implementar | Sonnet; Opus em módulo novo ou tarefa crítica |
| `dev-back-agent` | back-end e banco | Sonnet |
| `dev-front-agent` | web e mobile | Sonnet |
| `reviewer-agent` | revisão independente | Sonnet; Opus em área crítica |

## Como usar
- Tarefa normal: `claude --agent tl-agent`
- Bug simples, sem coordenação (mais barato): `claude --agent dev-back-agent` ou `claude --agent dev-front-agent`
- Só revisar uma branch: `claude --agent reviewer-agent`

## Skills
| Skill | Quando |
| --- | --- |
| `mapear-projeto` | projeto sem `AGENTS.md` nem `CLAUDE.md` |
| `revisao-spring-angular` | revisão de código Java/Spring, Angular ou React (inclui acessibilidade) |
| `jira-tarefa` | tarefa com chave do Jira |
| `entrega-tarefa` | código pronto para commit |

## Testes dos agentes
`evals/` tem 5 casos (4 com defeito plantado e 1 sem defeito) que rodam o `reviewer-agent` e conferem o veredito: `python3 evals/rodar.py`. Detalhes e limites em `evals/README.md`. Cada rodada consome o seu plano do Claude.

## Como cada agente funciona
Fluxo: `tl-agent` escolhe a rota → `plan-agent` (quando precisa) → dev → `reviewer-agent` → você avalia e testa → só então integra.

- `tl-agent`: coordena, não edita. Rota por tipo de tarefa (trivial: só o dev; área crítica: dev + revisor em Opus; módulo novo: plano + dev + revisor). Para e entrega um roteiro de teste antes de qualquer merge.
- `plan-agent`: grava só `docs/progresso/<ID>-plano.md` (objetivo, arquivos, contrato, segurança, testes). Falta regra de negócio: `PLANO BLOQUEADO`.
- `dev-back-agent` e `dev-front-agent`: branch da tarefa, teste que reproduz o bug antes da correção, segurança no servidor. Terminam com `STATUS: PRONTO PARA REVISÃO` ou `BLOQUEADO`. Nunca merge sem aprovação nem `push --force`.
- `reviewer-agent`: não edita. Lê o diff real, roda a suíte e dá `TAG: [CRÍTICO]`, `[DEVE AJUSTAR]`, `[SUGESTÃO]` ou `[APROVADO]` na primeira linha.

Limites como "não edita" valem pelo texto dos agentes, não por bloqueio técnico.

## Usar no Antigravity (não testado)
- Skills: `ln -s ~/Projetos/agentes-padrao/skills/* ~/.agents/skills/`. O App e o CLI do Antigravity leem essa pasta; o IDE lê só `~/.gemini/config/skills/`.
- Regras do projeto: o Antigravity lê `AGENTS.md` ou `GEMINI.md`, não `CLAUDE.md`. A skill `mapear-projeto` gera o `AGENTS.md`.
- Agentes: não há geração para o Antigravity. Os nomes de ferramentas e o campo `model` são outros, e a documentação não descreve iniciar a sessão como um agente, então o `tl-agent` não vira subagente direto; o papel dele iria para o `AGENTS.md`.
- Padrão sugerido: o Antigravity faz tarefas simples (commit local, sem push) e o `reviewer-agent` do Claude revisa antes de qualquer push.

## Usar no Codex
As skills são as mesmas. O script gera `codex/` (pasta ignorada pelo git) a partir de `agents/`: não edite à mão.

```bash
mkdir -p ~/.agents/skills
ln -s ~/Projetos/agentes-padrao/skills/* ~/.agents/skills/
python3 scripts/gerar_codex.py --instalar   # rode de novo sempre que mudar agents/
codex login
codex mcp login atlassian
```

Em `~/.codex/config.toml`, para o Codex ler projetos que só têm `CLAUDE.md` e usar o Jira:

```toml
project_doc_fallback_filenames = ["CLAUDE.md"]

[mcp_servers.atlassian]
url = "https://mcp.atlassian.com/v1/mcp"
```

No Codex não há lista de ferramentas por agente: limites como "o revisor não edita" valem só pelo texto.

## Regra de toda tarefa
Nada é integrado antes de você avaliar o código e testar com a aplicação rodando.

## Instalar para todos os seus projetos
```bash
mkdir -p ~/.claude/agents
ln -s ~/Projetos/agentes-padrao/agents/*.md ~/.claude/agents/
mkdir -p ~/.claude/skills
ln -s ~/Projetos/agentes-padrao/skills/* ~/.claude/skills/
```
Um projeto com `.claude/agents/` próprio usa os dele quando o nome é igual.

## Em cada projeto
Os agentes são genéricos. O que é do projeto vai no `CLAUDE.md` dele:
- stack e comandos (rodar, testar, lint, build);
- branch base e como integrar (PR ou merge);
- onde estão a constituição, as convenções e as tarefas;
- quanto teste é esperado;
- onde fica o outro repositório, se back e front forem separados.

Outros devs só recebem os agentes se eles estiverem no repositório do projeto (`.claude/agents/`).
