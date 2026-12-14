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
| `revisao-spring-angular` | revisão de código Java/Spring ou Angular |
| `jira-tarefa` | tarefa com chave do Jira |
| `entrega-tarefa` | código pronto para commit |

## Usar no Codex
As skills são as mesmas. Os agentes em `codex/` são gerados a partir de `agents/`: não edite à mão.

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
