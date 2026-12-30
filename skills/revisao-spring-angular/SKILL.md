---
name: revisao-spring-angular
description: Checklist de revisão leve (Camada 1, toda tarefa) para Spring Boot/JPA, Angular e React (IDOR, N+1, transações, injection, versões, acessibilidade).
---

**Camada 1 (toda tarefa):** foque nos defeitos introduzidos pela mudança em uma passagem leve. Para auditoria profunda pré-release (Camada 2), use `security-agent` + `auditoria-appsec`.

Antes: veja as versões em `pom.xml` e `package.json`. Não peça API mais nova que a do projeto (Angular 14 não tem signals; Boot 3 difere do 4).

## Sempre (qualquer stack)
- Leia além do diff: chamadores de função cuja assinatura, retorno ou comportamento mudou, funções chamadas e testes.
- Declare a carga assumida (ex.: operador único local ou vários usuários/processos) e cheque corrida *check-then-write*, estado em memória que deveria ser compartilhado e crescimento sem limite.
- Bordas, pela regra do código: vazio, zero, último item, arredondamento, fuso horário e `limite - 1`, `limite`, `limite + 1`.
- Revisão grande: aprofunde os fluxos críticos (auth, escrita, dinheiro, jobs) e declare o que não leu.

## Back
- Cada endpoint: quem pode chamar? Busca por ID sem filtrar dono ou tenant é IDOR.
- Entidade JPA como request (mass assignment) ou como resposta (vazamento).
- N+1: repository dentro de loop, associação lazy percorrida no mapper, lista sem paginação.
- `@Transactional`: chamada interna não passa pelo proxy; exceção checked não faz rollback por padrão; chamada remota dentro da transação.
- Escrita concorrente sem `@Version`, trava ou constraint.
- JPQL ou SQL concatenado com entrada.
- Segredo ou dado pessoal em log e mensagem de erro.
- Fila: consumidor idempotente; publicar só depois do commit.

## Angular
- `bypassSecurityTrust*` e `innerHTML` com dado do usuário.
- Subscription sem encerramento.
- Token ou dado pessoal em URL, log ou storage.
- Guard e botão escondido não são autorização.

## React
- `dangerouslySetInnerHTML`, e `href` ou `src` com dado do usuário (`javascript:`).
- Token ou dado pessoal em URL, log, título ou storage. Se o projeto registrou a decisão (ADR), cite-a em vez de reabrir.
- `useEffect` sem limpeza (timer, listener, requisição sem cancelamento) ou com dependências erradas.
- Cache de dados do servidor: invalide depois de escrita; chave de cache sem usuário ou tenant vaza dado entre contas.
- Guard e botão escondido não são autorização.

## Interface e acessibilidade (web)
- Tela trata carregando, vazio, erro e sem permissão.
- Tudo operável pelo teclado, foco visível, modal prende e devolve o foco.
- Campo e botão de ícone com rótulo; contraste suficiente; erro não só por cor.
- Texto longo quebra em 360 px sem estourar o layout.

Cada achado: `arquivo:linha`, cenário concreto e correção. Sem confirmar no código, não é achado. O formato do veredito é o do agente que chamou.
