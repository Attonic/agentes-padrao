---
name: auditoria-appsec
description: Auditoria profunda de segurança em 6 fases (Camada 2, pré-release) para projeto ou módulo web (Spring Boot, Angular, React). Para diff de tarefa (Camada 1), use revisao-spring-angular.
---

**Gatilho (Camada 2 — pré-release):** rode esta auditoria profunda somente antes de release, após mudança grande em autenticação/permissão/dinheiro/dados ou quando pedida explicitamente (recomendado `claude --agent security-agent --model opus`). Para revisão leve de PR/branch do dia a dia (Camada 1), use `reviewer-agent` + `revisao-spring-angular`.

## Fase 1 — Reconhecimento e superfície
- Leia `THREAT-MODEL.md` e ADRs (se existirem); risco já aceito é citado, não reaberto (salvo falha crítica/alta que contradiga o código).
- Mapeie entradas do escopo: endpoints, filas, jobs, uploads, webhooks, e de onde vêm autenticação e tenant.
- Divida projetos grandes por módulo/unidade e feche um antes do próximo. Se existir relatório anterior em `docs/seguranca/`, priorize módulos alterados desde então (auditoria incremental) e declare o que ficou fora.

## Fase 2 — Varredura por unidade (duas direções)
Em cada unidade, percorra (a) das entradas até operações sensíveis e (b) dos controles obrigatórios até caminhos onde faltam:
1. **Autorização:** para cada endpoint, quem pode chamar e de quem é o recurso. Monte a tabela `endpoint | regra | onde é aplicada`. Ausência de regra no servidor é achado.
2. **Autenticação:** validação de token (assinatura, algoritmo, expiração, emissor), sessão/logout, hash e recuperação de senha, limite de tentativas.
3. **Injeção e entrada:** SQL/JPQL concatenado, comando de shell, path traversal, SSRF, desserialização, XSS.
4. **Upload e download:** tipo, tamanho, nome do arquivo e dono.
5. **Configuração:** `permitAll` amplo, CSRF, CORS com credenciais, actuator/Swagger expostos, headers, cookie sem `Secure`/`HttpOnly`/`SameSite`, erro com stack trace.
6. **Dado pessoal (LGPD, visão técnica):** coleta, vazamento em log/URL/resposta, retenção e exclusão (sem parecer jurídico).
7. **Agentes e LLM** (se houver): entrada externa virando instrução, ferramenta acima do privilégio mínimo, ação sensível sem confirmação.

## Fase 3 — Entre módulos (cross-unit) e ciclo de vida
- Siga fluxos que cruzam módulos (ex.: cache compartilhado, fila/worker, exportação).
- Cheque ciclo de vida de estados: sessão/token/permissão revogada ou expirada ainda aceita, condição de corrida em escrita/revogação.
- Para cada achado confirmado de severidade média ou superior, busque variantes com a mesma causa raiz no restante do escopo.

## Fase 4 — Validação adversarial
- Antes de confirmar achado crítico ou alto, tente refutá-lo relendo todo o caminho no código (ou peça uma segunda checagem independente se houver subagentes).
- Só confirme violação de fronteira real de confiança com impacto concreto. Ausência de camada extra quando outra já impede o ataque é endurecimento (`Baixa`/`SUGESTÃO`), não vulnerabilidade alta.

## Fase 5 — Classificação (certeza vs. severidade)
Separe o veredito de evidência da severidade:
- **`confirmado`** (caminho completo no código): recebe severidade abaixo.
- **`precisa validação`** (depende de proxy, WAF, IAM ou config fora do repo): **sem severidade** — registre o trecho no código e o fato exato que o dono precisa checar.
- **`refutado`**: descarte com motivo curto.

| Severidade (só para `confirmado`) | Critério |
| --- | --- |
| Crítica | explorável sem privilégio especial, expõe ou corrompe dados |
| Alta | derrota controle explícito com usuário comum ou condição simples |
| Média | violação real de fronteira com impacto limitado ou pré-condição incomum |
| Baixa | exposição mínima ou endurecimento |

## Fase 6 — Relatório vinculado
- Grave o detalhe em `docs/seguranca/AAAA-MM-DD-<escopo>.md` (sem commit) com cobertura explícita do que foi e não foi lido.
- Cada achado confirmado traz: `arquivo:linha`, cenário concreto, menor correção eficaz e o teste que falharia hoje.
- No chat, devolva só o resumo executivo (<= 30 linhas) e o caminho do arquivo.

<sub>Metodologia em duas camadas e 6 fases adaptada de `cloudflare/security-audit-skill` (MIT); veja `THIRD_PARTY_NOTICES.md`.</sub>
