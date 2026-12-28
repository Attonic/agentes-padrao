# Padrão de consumo de tokens

Como gastar menos com agentes de código, o que a skill [`padrao-consumo`](../skills/padrao-consumo/SKILL.md) aplica, como medir e como desligar.

## Por que existe

Cada chamada ao modelo reenvia o histórico da sessão. Numa sessão longa, o mesmo conteúdo é cobrado centenas de vezes.

Os números abaixo vêm de **uma** medição nos logs do Codex: um projeto, cinco dias, GPT Sol. Servem como ordem de grandeza, não como promessa. Os percentuais de custo usam uma estimativa de créditos pela tabela de preços da época.

| Observação | Peso |
| --- | --- |
| Entrada vinda do cache | ~97% dos tokens de entrada (~300 M de 310 M) |
| Entrada em chamadas com contexto acima de 200 mil tokens | ~62% |
| Retomar sessão grande depois de mais de 5 minutos parada (cache perdido) | ~21% do custo |
| Um único documento de ~170 KB, quase todo histórico, lido e reenviado | ~8% do custo |
| Chamadas feitas só para esperar | ~5% |
| Raciocínio do modelo | ~5% |

A causa principal é o tamanho da sessão. Baixar o esforço do modelo ajuda pouco.

## O que o padrão faz

A skill **pergunta antes** quais modelos você vai usar. Só aplica para **Claude Sonnet** e **GPT Sol (Codex)**; para outros, avisa que o padrão existe e não muda nada.

| Regra | Onde fica | Para quê |
| --- | --- | --- |
| `model_auto_compact_token_limit = 365000` | `~/.codex/config.toml` (Sol) | o Codex resume o histórico em vez de deixar o contexto crescer sem limite |
| `model_reasoning_effort = "medium"`; `high` só em segurança, migração ou bug difícil | `~/.codex/config.toml` (Sol) | gastar raciocínio onde ele faz diferença |
| Compactação automática ligada (auto) | Claude Code (Sonnet) | o mesmo efeito no Claude |
| Uma sessão por tarefa; checkpoint ao terminar | instruções do usuário | a tarefa nova não carrega o histórico da anterior |
| `git diff --stat` primeiro; build e teste silenciosos (só o fim e os erros) | instruções do usuário | saídas grandes ficam no contexto e são reenviadas |
| Uma espera longa em vez de várias curtas | instruções do usuário | cada espera reenvia o contexto inteiro |
| Documento com mais de ~20 KB: só a seção necessária; histórico em arquivo separado | instruções do usuário | evita carregar o que ninguém vai usar |
| Imagens só quando necessárias, reduzidas, uma vez | instruções do usuário | prints e páginas digitalizadas pesam |

As "instruções do usuário" são `~/.codex/AGENTS.md` e `~/.claude/CLAUDE.md`. A skill mostra o texto antes de gravar e não troca um valor já configurado sem o seu ok.

### Sobre o limite de 365 mil

É um limite **conservador**: acompanha o ponto em que o Claude Sonnet costuma compactar (não há valor oficial documentado) e preserva mais detalhe em tarefas longas. Numa simulação sobre os mesmos logs, limites menores economizaram bem mais (250 mil: ~24%; 150 mil: ~38%), com mais risco de o agente precisar reler o que foi resumido. O ganho de 365 mil isolado não foi medido e é menor que esses. Quem preferir economizar mais pode reduzir o valor.

## Como medir

[`scripts/consumo.py`](../scripts/consumo.py) lê os logs locais do Codex e do Claude Code. Só lê: não envia nada e não altera arquivos.

```bash
python3 scripts/consumo.py            # últimos 7 dias
python3 scripts/consumo.py --dias 1   # só hoje
```

Mostra tokens por dia e projeto e as sessões que passaram de 200 mil de contexto ou de 20 M de entrada. São tokens, não dinheiro: o preço depende do seu plano. O formato dos logs é interno das ferramentas e pode mudar numa atualização.

Meça antes de aplicar e de novo depois de alguns dias de trabalho parecido.

## Como desligar

1. **Codex:** em `~/.codex/config.toml`, apague as duas linhas ou restaure o backup `config.toml.bak-AAAAMMDD-HHMM` (o backup também desfaz o que você mudou depois dele).
2. **Regras:** apague o bloco correspondente de `~/.codex/AGENTS.md` e `~/.claude/CLAUDE.md`.
3. **Claude Code:** a compactação automática se ajusta em `/config`.
4. **A pergunta:** para não usar a skill, apague os links `padrao-consumo` em `~/.claude/skills` e `~/.agents/skills`.
