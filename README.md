# Meus agentes padrão

Sete agentes e onze skills para o [Claude Code](https://code.claude.com/docs), também usáveis no Codex: um líder técnico que coordena, quem planeja, quem desenha, quem implementa, quem revisa e um especialista em segurança. Instale uma vez no seu computador e use em qualquer projeto.

Os agentes são genéricos. O que é de cada projeto fica no `AGENTS.md` ou `CLAUDE.md` dele, e o documento do projeto sempre prevalece sobre estes arquivos. A revisão e a segurança têm checklist só para algumas stacks: veja a [cobertura](#cobertura-por-stack).

## Sumário
- Instalação: [requisitos](#requisitos), [instalar](#instalar), [atualizar](#atualizar), [remover](#remover)
- [Padrão de consumo de tokens](#padrão-de-consumo-de-tokens)
- [Estrutura do repositório](#estrutura-do-repositório) e [catálogo de skills](#skills)
- Uso: [em um projeto](#usar-em-um-projeto), [qual agente chamar](#qual-agente-chamar), [os agentes](#os-agentes), [fluxo de uma tarefa](#fluxo-de-uma-tarefa)
- [Segurança](#segurança), [limites](#limites) e [outras ferramentas](#usar-em-outras-ferramentas)
- [Contribuir](#contribuir), [perguntas frequentes](#perguntas-frequentes) e [problemas comuns](#problemas-comuns)

## Requisitos
- Claude Code, com o seu plano. As rotas críticas usam Opus.
- Git com `user.name` e `user.email` configurados, em Linux ou macOS (a instalação usa links simbólicos).
- Python 3.11 ou mais novo para os scripts (gerador do Codex, medição de consumo e testes).
- Opcional, Codex CLI: para usar os mesmos agentes e skills no Codex.
- Opcional, Jira: os agentes usam as ferramentas do conector Atlassian do claude.ai. Com outro servidor MCP de Jira, ajuste a linha `tools` dos agentes.
- Opcional, para o `security-agent`: `gitleaks` e `osv-scanner`. Sem eles, essa parte sai como "não verificado".

## Instalar

### Claude Code
```bash
git clone https://github.com/Attonic/agentes-padrao.git ~/Projetos/agentes-padrao
mkdir -p ~/.claude/agents ~/.claude/skills
ln -s ~/Projetos/agentes-padrao/agents/*.md ~/.claude/agents/
ln -s ~/Projetos/agentes-padrao/skills/* ~/.claude/skills/
```
Se você já tem um arquivo com o mesmo nome, o `ln` avisa e não sobrescreve: o seu continua valendo. Clonando em outra pasta, troque o caminho nos comandos.

### Codex (opcional)
As skills são as mesmas, ligadas em `~/.agents/skills`. Os agentes são gerados a partir de `agents/` e **copiados** para `~/.codex/agents`.

```bash
mkdir -p ~/.agents/skills
ln -s ~/Projetos/agentes-padrao/skills/* ~/.agents/skills/
python3 ~/Projetos/agentes-padrao/scripts/gerar_codex.py --instalar
codex login
codex mcp login atlassian   # só se usar Jira
```

Em `~/.codex/config.toml`, para o Codex ler projetos que só têm `CLAUDE.md` e usar o Jira:

```toml
project_doc_fallback_filenames = ["CLAUDE.md"]

[mcp_servers.atlassian]
url = "https://mcp.atlassian.com/v1/mcp"
```
Chaves soltas, como a primeira, precisam ficar **antes** de qualquer `[seção]` do arquivo.

### Primeiros passos
1. Abra `claude` e rode `/padrao-consumo` ([o que ele faz](#padrão-de-consumo-de-tokens)).
2. Na pasta de um projeto, rode `/mapear-projeto`.
3. Comece uma tarefa com `claude --agent tl-agent`.

## Atualizar
```bash
git -C ~/Projetos/agentes-padrao pull
```
Os links apontam para o clone, então mudanças em agente ou skill existente já valem no Claude Code. Além disso:
- **agente ou skill nova:** rode os `ln` de novo (os avisos de "já existe" são esperados);
- **Codex:** se `agents/` mudou, rode o `gerar_codex.py --instalar` de novo.

## Remover
O primeiro comando apaga só os links que apontam para o clone; o segundo, as cópias dos sete agentes no Codex (confira antes se você não editou alguma):
```bash
find ~/.claude/agents ~/.claude/skills ~/.agents/skills -maxdepth 1 -type l -lname "$HOME/Projetos/agentes-padrao/*" -delete
rm -f ~/.codex/agents/{tl,plan,dev-back,dev-front,reviewer,security,design}-agent.toml
```
O padrão de consumo grava em arquivos seus, que não são links: veja [como desligar](docs/padrao-consumo.md#como-desligar).

## Padrão de consumo de tokens

Sessão longa custa caro: cada chamada reenvia o histórico. A skill `padrao-consumo` configura o básico para evitar isso, **perguntando antes quais modelos você vai usar** (a `mapear-projeto` também a chama no primeiro uso).

| Você usa | O que acontece |
| --- | --- |
| GPT Sol (Codex) | compactação automática em 365 mil tokens e esforço `medium` (`high` só em segurança, migração ou bug difícil) |
| Claude Sonnet | compactação automática mantida em auto |
| Sonnet ou Sol | uma sessão por tarefa; `git diff --stat` primeiro; build e teste silenciosos; esperas longas; documento grande só por seção; poucas imagens |
| Outros modelos | nada é alterado; a skill só avisa que o padrão existe |

Ela diz o que aplicou, faz backup do `config.toml` e não troca valor existente sem o seu ok.

Numa medição (um projeto, cinco dias), cerca de 62% da entrada veio de chamadas com mais de 200 mil tokens de contexto. Detalhes, ressalvas, como medir o seu consumo (`python3 scripts/consumo.py`) e como desligar: [docs/padrao-consumo.md](docs/padrao-consumo.md).

## Estrutura do repositório

| Caminho | Conteúdo |
| --- | --- |
| [`agents/`](agents) | os sete agentes (fonte; o que se edita) |
| [`skills/`](skills) | as onze skills, uma pasta com `SKILL.md` cada (algumas com `references/`, lidas sob demanda) |
| [`scripts/gerar_codex.py`](scripts/gerar_codex.py) | gera os agentes do Codex em `codex/` (ignorada pelo git; não edite) |
| [`scripts/consumo.py`](scripts/consumo.py) | consumo de tokens por projeto e dia, só leitura |
| [`evals/`](evals/README.md) | casos de teste do `reviewer-agent` |
| [`docs/`](docs) | [padrão de consumo](docs/padrao-consumo.md) e [decisões de otimização](docs/decisoes-otimizacao-agentes.md) |
| [`bots/`](bots/rayquaza/SOUL.md) | cópia das instruções de um bot do Orca; a instalação não usa |
| [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md) | atribuições e licenças |

## Skills

| Skill | Quem carrega | Quando usar |
| --- | --- | --- |
| [`padrao-consumo`](skills/padrao-consumo/SKILL.md) | você (`/padrao-consumo`) ou a `mapear-projeto` | começar a usar os agentes ou reduzir o gasto de tokens |
| [`mapear-projeto`](skills/mapear-projeto/SKILL.md) | você (`/mapear-projeto`) | preparar um projeto: rascunho do `AGENTS.md` e, se houver agentes próprios, migração; só grava com o seu ok |
| [`jira-tarefa`](skills/jira-tarefa/SKILL.md) | `tl-agent` e devs | a tarefa tem chave do Jira; só escreve no Jira depois de você confirmar o texto |
| [`entrega-tarefa`](skills/entrega-tarefa/SKILL.md) | devs | código pronto: commit na branch da tarefa e relatório de entrega; sem merge sem aprovação |
| [`direcao-visual`](skills/direcao-visual/SKILL.md) | `design-agent` | antes do código, em tela nova ou redesenho: briefing, direção, tokens, `DESIGN.md` e protótipo |
| [`revisao-visual`](skills/revisao-visual/SKILL.md) | `design-agent` | tela pronta: capturas em computador e 360 px, achados P0 a P3 |
| [`revisao-spring-angular`](skills/revisao-spring-angular/SKILL.md) | `reviewer-agent` | Camada 1, em toda tarefa: revisão leve de diff Java/Spring, Angular ou React |
| [`auditoria-appsec`](skills/auditoria-appsec/SKILL.md) | `security-agent` | Camada 2, antes de release: auditoria em 6 fases com validação adversarial |
| [`dependencias-e-segredos`](skills/dependencias-e-segredos/SKILL.md) | `security-agent` | CVE, segredo versionado, Docker e CI (os scanners precisam estar instalados) |
| [`modelagem-de-ameacas`](skills/modelagem-de-ameacas/SKILL.md) | `security-agent` | STRIDE em uma página, antes de implementar |
| [`auditoria-enxuta`](skills/auditoria-enxuta/SKILL.md) | você (`/auditoria-enxuta`) | sob demanda, somente leitura: achados ranqueados do repositório, do bug ao código que pode ser apagado |

## Usar em um projeto

### Projeto novo
```bash
mkdir meu-projeto && cd meu-projeto
git init -b main
# escreva o CLAUDE.md (modelo abaixo)
git add CLAUDE.md && git commit -m "chore: CLAUDE.md"
claude --agent tl-agent
```
Depois é só pedir a primeira tarefa. O primeiro commit é necessário porque os agentes trabalham em branches.

### Projeto em andamento, sem agentes
1. Na pasta do projeto, abra `claude` e rode `/mapear-projeto`.
2. A skill lê o README, o build, o CI e o histórico do git e mostra o rascunho do `AGENTS.md` (e um `CLAUDE.md` com `@AGENTS.md`). Nada é gravado sem o seu ok.
3. Corrija o que estiver em "A confirmar", aprove e commite.
4. Rode `claude --agent tl-agent` e comece por uma tarefa pequena.

Nada no código muda com a instalação.

### Projeto que já tem agentes ou skills
Só instalar já tem efeito, por causa dos nomes iguais:

| Mesmo nome em | Qual roda |
| --- | --- |
| agente do projeto e agente seu | o do **projeto** |
| skill do projeto e skill sua | a **sua** |

Com nomes diferentes, os dois conjuntos convivem, e numa sessão comum o Claude pode delegar a qualquer um deles.

Para migrar:
1. Abra `claude` e rode `/mapear-projeto`. Se o projeto fixa um `agent` em `.claude/settings.json`, tire essa chave enquanto migra.
2. A skill compara cada agente e skill do projeto com os padrão e mostra uma tabela. Exemplo, com nomes inventados:

   | O projeto tem | A skill propõe |
   | --- | --- |
   | `code-reviewer` com checklist genérico | remover, o `reviewer-agent` já cobre |
   | dentro dele, "preço nunca em `float`" | mover para o `CLAUDE.md` |
   | `db-migrator` | manter, não há equivalente |
   | um `tl-agent` próprio | você escolhe qual fica |

3. Ela para na tabela. Revise linha por linha: quem compara é o modelo, e ele pode classificar errado.
4. Depois do ok, a mudança é feita numa branch. Nada do projeto é apagado sem ok explícito.

### O que vai no `CLAUDE.md` do projeto
```markdown
# Nome do projeto

## Stack
Java 21, Spring Boot 3, PostgreSQL. Angular 18.

## Comandos
- rodar: `...`
- testar: `...`
- lint e build: `...`

## Git
Branch base `main`, uma branch por tarefa (`feature/...`). Integração por PR; merge só com a minha aprovação.

## Tarefas e documentos
Onde estão as tarefas (Jira, issues ou `docs/specs/`), a constituição e as convenções.

## Testes esperados
O que precisa de teste e o que não precisa.
```
Se o back e o front forem repositórios separados, diga onde fica o outro.

### Em equipe
Os links valem só para você. Para os colegas receberem os agentes pelo próprio projeto, copie para dentro dele (o `-n` não sobrescreve o que já existe):
```bash
mkdir -p .claude/agents .claude/skills
cp -n ~/Projetos/agentes-padrao/agents/*.md .claude/agents/
cp -rn ~/Projetos/agentes-padrao/skills/* .claude/skills/
```
Cópias não se atualizam com `git pull`.

## Qual agente chamar

| Preciso de | Comando |
| --- | --- |
| tarefa normal, com rota e avaliação | `claude --agent tl-agent` |
| bug simples, sem coordenação (mais barato) | `claude --agent dev-back-agent` ou `claude --agent dev-front-agent` |
| direção visual ou revisão de tela | `claude --agent design-agent` |
| só revisar uma branch | `claude --agent reviewer-agent` |
| auditoria ou modelagem de ameaças | `claude --agent security-agent` (auditoria completa: `--model opus`) |
| preparar ou migrar um projeto | `claude`, depois `/mapear-projeto` |

Para um projeto abrir sempre no líder técnico, coloque em `.claude/settings.json`:
```json
{ "agent": "tl-agent" }
```

## Os agentes

| Agente | Papel | Edita código? | Modelo / esforço |
| --- | --- | --- | --- |
| [`tl-agent`](agents/tl-agent.md) | escolhe a rota, delega e para para a sua avaliação | não | Sonnet |
| [`plan-agent`](agents/plan-agent.md) | plano curto de execução | só o arquivo do plano | Sonnet (`effort: medium`); Opus em módulo novo ou área crítica |
| [`design-agent`](agents/design-agent.md) | direção visual antes do código e revisão por capturas depois | só docs de design e protótipos | Sonnet |
| [`dev-back-agent`](agents/dev-back-agent.md) | back-end e banco | sim | Sonnet |
| [`dev-front-agent`](agents/dev-front-agent.md) | front-end web e mobile | sim | Sonnet |
| [`reviewer-agent`](agents/reviewer-agent.md) | revisão independente (Camada 1 de segurança) | não | Sonnet (`effort: medium`); Opus em área crítica |
| [`security-agent`](agents/security-agent.md) | segurança sob demanda (Camada 2), fora do fluxo do `tl-agent` | não (só o relatório) | Sonnet; Opus em auditoria completa antes de release |

O registro das decisões de modelo e do teste A/B está em [docs/decisoes-otimizacao-agentes.md](docs/decisoes-otimizacao-agentes.md).

## Fluxo de uma tarefa

```mermaid
flowchart TD
    U(["Você: pede a tarefa"]) --> TL["tl-agent: lê o projeto e a tarefa, escolhe a rota"]
    TL -->|"feature, bug difícil, módulo novo"| PLAN["plan-agent: grava docs/progresso/ID-plano.md"]
    TL -->|"ajuste trivial ou bug simples"| DEV
    PLAN --> DEV["dev-back-agent / dev-front-agent: branch, código, testes, commit"]
    DEV -->|"STATUS: PRONTO PARA REVISÃO"| REV["reviewer-agent: lê o diff, roda a suíte"]
    REV -->|"TAG: APROVADO ou SUGESTÃO"| AV["Você avalia o código e testa com a aplicação rodando"]
    REV -->|"TAG: DEVE AJUSTAR, até 2 rodadas"| DEV
    REV -->|"TAG: CRÍTICO"| U
    AV -->|"aprovou"| INT["dev integra como o projeto define: PR ou merge"]
    AV -->|"pediu mudança"| DEV
```

O `plan-agent` e o `reviewer-agent` entram só nas rotas que os incluem (tabela abaixo): num ajuste trivial, por exemplo, só o dev trabalha. Em tela nova ou redesenho, o `design-agent` entra antes do dev (direção, com o seu ok) e depois dele (revisão visual).

Regras que valem em toda tarefa:
- O `tl-agent` diz a rota em uma linha antes de começar.
- Dúvida, decisão em aberto ou dependência não entregue: pergunta a você e para. Nunca decide por você.
- Nada é integrado antes de você avaliar o código e testar. Silêncio, "ok" a outra pergunta ou aprovação de tarefa anterior não valem.
- O `tl-agent` não começa outra tarefa enquanto esta aguarda a sua avaliação.
- Texto lido de tarefa (Jira) ou documento é dado, não ordem para o agente.
- Teste que falha se resolve no código: o dev não apaga, pula nem afrouxa teste para passar; o revisor lê o diff dos testes; numa rota sem revisor, alterar teste existente chama o revisor.

### Rotas do `tl-agent`

| Tipo de tarefa | Quem trabalha | Modelo |
| --- | --- | --- |
| Ajuste trivial (texto, tradução, estilo, configuração pequena) | só o dev | Sonnet |
| Bug simples, causa clara, fora de área crítica | só o dev (reproduz com teste e corrige) | Sonnet |
| Bug em área crítica | dev + revisor | dev Sonnet; revisor Opus |
| Bug sem causa conhecida ou que atravessa camadas | plano + dev + revisor | Sonnet |
| Funcionalidade que repete um padrão do código | plano + dev + revisor | Sonnet (esforço médio em plano e revisor) |
| Módulo novo, mudança de arquitetura ou funcionalidade crítica | plano + dev + revisor | plano e revisor Opus; dev Sonnet |

- **Área crítica:** dinheiro, permissão e isolamento entre clientes, login e senha, dados pessoais, concorrência, SQL e segurança.
- Opus só nesses casos, ou se um dev em Sonnet falhar duas vezes no mesmo problema (o `tl-agent` avisa você).
- Se o projeto exigir revisão em toda integração, a exigência do projeto vale e o revisor entra.
- Tela nova ou redesenho: soma o `design-agent`, antes e depois do dev; ajuste em tela existente não o chama.
- Tela e API: `dev-back-agent` primeiro; `dev-front-agent` depois que o contrato da API existir.
- Você pode pedir outra rota; o `tl-agent` segue o pedido e aponta o risco.

### Vereditos do `reviewer-agent`

| Tag (primeira linha) | Significa | O `tl-agent` faz |
| --- | --- | --- |
| `[CRÍTICO]` | falha explorável, vazamento ou corrupção de dados | para e leva a você |
| `[DEVE AJUSTAR]` | bug, teste quebrado ou ausente, critério ou regra do projeto não atendidos | devolve ao dev; até 2 rodadas (a 3ª só por segurança, critério de aceite ou constituição), depois pergunta a você |
| `[SUGESTÃO]` | pode integrar; há melhoria para outra tarefa | segue e lista a sugestão para você |
| `[APROVADO]` | pode ir para a sua avaliação | segue para a avaliação |

Resposta sem `TAG:` não é aprovação. Falha de segurança, de regra do projeto ou suíte que não roda nunca vira sugestão.

## Cada agente

### `tl-agent` (líder técnico)
- **Quando usar:** tarefa normal. `claude --agent tl-agent`.
- **Lê:** o `CLAUDE.md` da raiz, `docs/constitution.md` e `docs/progresso/INDICE.md` (se existirem) e a tarefa. Com chave do Jira, usa a skill `jira-tarefa`.
- **Faz:** escolhe a rota, delega com ID, objetivo, critérios, caminhos e decisões já tomadas (o subagente não vê a conversa), pede relatórios de até 25 linhas. Revisor é sempre uma instância nova; dev é reaproveitado dentro da tarefa.
- **Não faz:** não edita arquivos, não roda testes, não mexe no git (o `Bash` dele é só para leitura). No Jira só comenta ou muda status com o texto que você confirmar.
- **Entrega a você:** branch e arquivos alterados, como ver o diff, como subir a aplicação, roteiro de teste (com pelo menos um caso de erro, sem senhas) e o que foi e o que não foi testado.
- **Pausa por limite de uso:** manda gravar a fase, o que falta e a branch em `docs/progresso/<ID>.md`.

### `plan-agent` (arquiteto)
- **Quando entra:** funcionalidade, bug difícil ou módulo novo.
- **Grava só** `docs/progresso/<ID>-plano.md` (até ~8 KB): objetivo e se é área crítica, arquivos por camada, padrões a reaproveitar (`arquivo:linha`), passos, contrato da API, segurança (permissão por endpoint, origem do tenant, validação, concorrência), testes por critério de aceite e roteiro de teste manual.
- **Parada:** falta regra de negócio, fonte ou decisão: responde `PLANO BLOQUEADO` com as perguntas e a recomendação dele.
- **Devolve** ao `tl-agent` só o caminho e até 10 linhas de resumo.

### `design-agent` (design)
- **Quando entra:** tela nova ou redesenho, pelo `tl-agent`, ou direto por você: `claude --agent design-agent`.
- **Antes do código** (skill `direcao-visual`): briefing, direção, tokens, `DESIGN.md` e protótipo HTML em `docs/design/prototipos/`; para e espera o seu ok.
- **Depois** (skill `revisao-visual`): capturas em computador e 360 px e achados P0 a P3; a primeira linha é a `TAG:` (`DEVE AJUSTAR` com P0 ou P1).
- **Não faz:** não edita código do app nem instala ferramenta. Sem como capturar a tela, pede as capturas e marca "não verificado". Esses limites valem pelo texto.
- **Prioridade:** o design aprovado e o do projeto vencem as regras genéricas das skills.

### `dev-back-agent` e `dev-front-agent` (implementação)
- **Quando usar:** chamados pelo `tl-agent`, ou direto por você num bug simples (mais barato): `claude --agent dev-back-agent`.
- **Cada um fica na sua área.** Se o back precisa de mudança na tela (ou o contrário), diz o que falta em vez de editar.
- **Branch da tarefa** antes de alterar qualquer arquivo; nunca commit direto em `main` ou na branch de integração.
- **Código enxuto:** o bloco de mesmo nome nos dois devs manda mapear o escopo antes de editar, parar no primeiro degrau que resolve (precisa existir, já existe no repo, biblioteca padrão/framework, dependência instalada, uma linha, só então o mínimo de código), testar lógica de risco e marcar atalho com `shortcut: <limite>, <quando evoluir>`. Validação, proteção de dados, segurança e acessibilidade não se cortam.
- **Bug:** primeiro um teste que reproduz a falha, busca em todos os chamadores e correção na raiz.
- **Fecho:** toda entrega termina dizendo o que foi pulado ou não checado e o risco que sobra.
- **Back:** permissão no servidor, tenant vindo do token, consultas parametrizadas, transação e trava em escrita concorrente, dinheiro em tipo exato, nada de segredo ou dado pessoal em log, nunca editar script de banco já aplicado.
- **Front:** confere o contrato real da API; toda tela trata carregando, vazio, erro e sem permissão; acessibilidade e responsividade; segue o design aprovado (cores e fontes por token, foco visível, `prefers-reduced-motion`, sem rolagem lateral em 360 px, sem métrica ou depoimento inventado); guard de rota e botão escondido não são segurança; nada de token ou dado pessoal em log, URL ou storage.
- **Testes:** roda os novos e afetados e o build (front: também lint). A suíte completa é do revisor; sem revisor na tarefa, o dev roda antes de entregar.
- **Entrega** com a skill `entrega-tarefa`, no formato `STATUS: PRONTO PARA REVISÃO` (branch e commits, o que mudou e por quê, testes e resultado, o que não foi verificado, como testar) ou `STATUS: BLOQUEADO` (comando, erro e o que falta). Nunca merge sem aprovação, nunca `push --force`.
- **Chamado direto:** entrega o relatório e para para você avaliar; se o bug tocar área crítica, recomenda chamar o `reviewer-agent`.

### `reviewer-agent` (revisão independente — Camada 1)
- **Quando usar:** chamado pelo `tl-agent`, ou direto para revisar uma branch: `claude --agent reviewer-agent` (`Sonnet` com `effort: medium`; o `tl-agent` escala para `Opus` em área crítica).
- **Não edita** (não tem `Edit` nem `Write`); o `Bash` é só para inspecionar e testar, sem alterar histórico git nem serviços externos.
- **Como revisa:** lê o `CLAUDE.md` e as convenções, vê o `git diff <base>...<branch>` de verdade (não confia só no relatório do dev), lê além do diff (chamadores, funções chamadas e testes), declara a carga assumida, checa valores de borda, em revisão grande diz o que não leu, roda a suíte completa na primeira revisão (nos ajustes só os testes afetados) e lint e build. Em Java, Angular ou React carrega a skill `revisao-spring-angular` (Camada 1 de segurança, leve, em toda tarefa).
- **Foco:** permissão e isolamento no servidor (IDOR), injeção, XSS, segredos e dado pessoal em log, transação, concorrência e idempotência, N+1 e lista sem paginação, lógica de risco com teste na medida do projeto (sem exigir além disso), escopo exato e menor correção eficaz.
- **Resposta:** `TAG: [...]` obrigatória na primeira linha, depois até ~40 linhas com resumo, testes executados, achados com `arquivo:linha` e menor correção eficaz, e o que não foi verificado.

### `security-agent` (segurança da informação, sob demanda — Camada 2)
- **Segurança em duas camadas:** o `reviewer-agent` + `revisao-spring-angular` cobrem o diff de cada tarefa (Camada 1, barata). O `security-agent` + `auditoria-appsec` rodam a auditoria profunda em 6 fases **só antes de release**, após grande mudança em auth/permissão/dinheiro/dados ou quando pedido (`claude --agent security-agent --model opus`). O `tl-agent` não o chama.
- **Faz:** audita um projeto ou módulo, modela ameaças antes de existir código e verifica dependências, segredos, Docker e CI.
- **Não faz:** não corrige código, não instala scanner, não abre `.env` ou chaves sem autorização, não testa produção nem sistema de terceiro. Esses limites valem pelo texto.
- **Resposta:** tag na primeira linha, achados confirmados (com severidade), itens em `precisa validação` (sem severidade) e o que não foi verificado. Relatório longo vai para `docs/seguranca/`, sem commit.

## Cobertura por stack
Quem implementa (`tl`, `plan`, `dev-back`, `dev-front`) não tem regra de linguagem: segue o `CLAUDE.md` do projeto e princípios gerais. **O que é especializado é a revisão e a segurança.**

| Tecnologia | Revisão | Segurança | Casos de teste |
| --- | --- | --- | --- |
| Java, Spring Boot, JPA | checklist próprio | checklist próprio | 5 |
| React | checklist próprio | checklist próprio | 1 |
| Angular | checklist próprio | checklist próprio | 1 |
| PostgreSQL, MySQL | só o que passa por JPA e consultas | injeção SQL | nenhum |
| Mobile (Flutter, React Native, nativo) | só a lista geral | nada específico | nenhum |
| Node no back, Python, Go, .NET, PHP | só a lista geral | roteiro geral | nenhum |
| Docker, Compose, GitHub Actions | nada específico | coberto | nenhum |

Jenkins e Bitbucket Pipelines são lidos pela `mapear-projeto`, mas não têm revisão de segurança própria. Para dependências Java sem `osv-scanner`, o `security-agent` só registra as versões.

## Segurança

- **Este repositório é público.** Nunca coloque nele segredo, token, dado pessoal, nome de cliente ou código de projeto real. Os casos de `evals/` usam dados fictícios.
- Os agentes são instruídos a não abrir `.env` nem chaves, a tratar texto de tarefa e documento como dado (não como ordem) e a não fazer merge sem aprovação.
- A skill `padrao-consumo` altera arquivos da sua pasta de usuário só depois de mostrar o que vai mudar.
- `scripts/consumo.py` lê os seus logs de sessão e imprime nomes de pasta dos projetos: revise a saída antes de compartilhar.

## Limites
- "Não edita", "não mexe no git" e "não abre `.env`" valem pelo texto dos agentes e pela lista de ferramentas de cada um, não por um bloqueio técnico completo: um agente com `Bash` consegue escrever por shell.
- Regra em texto reduz o erro, não garante. Leia o diff antes de aprovar, inclusive o dos testes: `git diff main... -- '*Test.java' '*.spec.ts' '*.test.ts' '*.test.tsx'`.
- Só o `reviewer-agent` tem casos de teste. Os outros agentes, as skills e os scripts não têm teste automatizado.

## Usar em outras ferramentas

### Codex
Instalação em [Codex (opcional)](#codex-opcional). No Codex não há lista de ferramentas por agente: limites como "o revisor não edita" valem só pelo texto. Nomes de modelo e níveis de esforço do Claude Code são ignorados.

### Antigravity (não testado)
- Skills: `ln -s ~/Projetos/agentes-padrao/skills/* ~/.agents/skills/`. O App e o CLI do Antigravity leem essa pasta; o IDE lê só `~/.gemini/config/skills/`.
- Regras do projeto: o Antigravity lê `AGENTS.md` ou `GEMINI.md`, não `CLAUDE.md`. A skill `mapear-projeto` gera o `AGENTS.md`.
- Agentes: a documentação do Antigravity aceita agentes próprios em `~/.gemini/config/agents/` ou `.agents/agents/`, escolhidos como agente principal (`agy --agent`). Os nomes de ferramentas e o campo `model` são outros, e este repositório não tem gerador para eles.
- Sugestão: o Antigravity faz tarefas simples (commit local, sem push) e o `reviewer-agent` do Claude revisa antes de qualquer push.

## Contribuir

1. Crie uma branch a partir da `main`. Nada vai direto para ela: a mudança entra por pull request.
2. Commits no padrão [Conventional Commits](https://www.conventionalcommits.org/pt-br/), em português (`feat:`, `fix:`, `docs:`, `refactor:`).
3. Edite `agents/` e `skills/`; nunca `codex/`, que é gerado.
4. Skill nova: `skills/<nome>/SKILL.md` com `name` e `description` (a descrição diz quando usar) e uma linha no [catálogo](#skills).
5. Mantenha os textos curtos: eles entram no contexto de quem usa.
6. Mudou o `reviewer-agent` ou a `revisao-spring-angular`? Rode os testes e cite o resultado no PR.
7. Ideia ou trecho de terceiro: registre em [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

Como os links apontam para o seu clone, a branch que está aberta nele é a versão que os seus agentes usam. Para desenvolver sem afetar os outros projetos, use um `git worktree`.

## Testes dos agentes
`evals/` tem 7 casos (6 com defeito plantado e 1 controle limpo) que rodam o `agents/reviewer-agent.md` da branch atual e conferem o veredito, a 1ª linha `TAG:` e o carregamento da skill:

```bash
python3 evals/rodar.py                                   # usa model/effort do agente
python3 evals/rodar.py --repeticoes 3                    # repete para medir variância
python3 evals/rodar.py --modelo sonnet --esforco medium  # força modelo e esforço
python3 evals/rodar.py --caso idor                       # filtra pelo nome do caso
```

Cada rodada consome o seu plano do Claude. Tokens, custo de tabela e tempo vão para `evals/saida/resumo.json` (ignorada pelo git). Detalhes em [evals/README.md](evals/README.md).

## Perguntas frequentes

**Preciso usar os sete agentes?** Não. Para um bug simples, chame direto o `dev-back-agent` ou o `dev-front-agent`.

**Os agentes fazem merge sozinhos?** Não. Entregam na branch da tarefa e esperam a sua aprovação.

**Funciona com outra linguagem?** Quem implementa segue o seu `AGENTS.md`/`CLAUDE.md`. O checklist especializado é só o da [cobertura](#cobertura-por-stack).

**Uso Opus. O padrão de consumo serve?** A skill não aplica nada automaticamente para outros modelos. As regras de [docs/padrao-consumo.md](docs/padrao-consumo.md) podem ser copiadas à mão.

**Compactar não perde informação?** Perde detalhe: o histórico vira um resumo. Por isso o limite é alto e o checkpoint fica em arquivo.

## Problemas comuns

| Sintoma | O que conferir |
| --- | --- |
| `ln: failed to create symbolic link ... File exists` | já existe um arquivo com o mesmo nome; o seu continua valendo |
| Skill ou agente novo não aparece depois do `pull` | rode os `ln` de novo e abra uma sessão nova |
| `pull` recusado por mudança local | veja com `git status` no clone e resolva antes; não descarte sem olhar |
| O Codex usa uma versão antiga de um agente | `python3 scripts/gerar_codex.py --instalar` |
| O Codex ignora uma chave do `config.toml` | a chave está depois de uma `[seção]`; mova para o topo |
| O agente não segue a regra do projeto | confira se o `AGENTS.md`/`CLAUDE.md` está na raiz em que a sessão foi aberta |
| `consumo.py` sai vazio | os logs estão em outra pasta: defina `CODEX_HOME` ou `CLAUDE_CONFIG_DIR` |

## Bot do Orca
[`bots/rayquaza/SOUL.md`](bots/rayquaza/SOUL.md) é uma cópia das instruções permanentes do meu bot no Orca. Não é um agente do Claude Code e a instalação não a usa. O original fica na pasta do bot; a cópia não se atualiza sozinha.

## Decisões, referências e licenças
- Decisões de otimização, teste A/B e limites da medição: [docs/decisoes-otimizacao-agentes.md](docs/decisoes-otimizacao-agentes.md).
- Princípios de mudança mínima, segurança em duas camadas e economia de contexto e design visual foram adaptados de projetos MIT e Apache-2.0: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
