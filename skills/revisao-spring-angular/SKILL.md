---
name: revisao-spring-angular
description: Checklist de revisão para Spring Boot/JPA e Angular (IDOR e tenant, N+1, transações, injection, versões). Use ao revisar diff, branch ou PR com código Java ou Angular.
---

Antes: veja as versões em `pom.xml` e `package.json`. Não peça API mais nova que a do projeto (Angular 14 não tem signals; Boot 3 difere do 4).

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

Cada achado: `arquivo:linha`, cenário concreto e correção. Sem confirmar no código, não é achado. O formato do veredito é o do agente que chamou.
