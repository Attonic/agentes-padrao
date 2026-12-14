---
name: mapear-projeto
description: Gera o rascunho do AGENTS.md de um projeto (stack, versões, comandos, git, testes) para os agentes padrão. Use quando o projeto não tem AGENTS.md nem CLAUDE.md ou quando pedirem para mapear ou preparar um projeto.
---

1. Se já existe `AGENTS.md` ou `CLAUDE.md`, proponha só o que falta, como diff.
2. Leia: README, `AGENTS.md`, arquivos de build (`pom.xml`, `package.json`, `pubspec.yaml`), compose, CI (`Jenkinsfile`, `bitbucket-pipelines.yml`), `git branch -a`, `git log -15`. Nunca leia `.env` nem chaves; de `application*.yml`, não copie valores.
3. Registre só o que viu, com `arquivo:linha`. O que não der para confirmar vai em "A confirmar". Comando que você não rodou é marcado "não testado".
4. Monte o rascunho do `AGENTS.md`, com até 80 linhas:
   - **Stack:** versões exatas e o que NÃO usar por ser mais novo que o projeto.
   - **Comandos:** rodar, testar, lint, build (e `JAVA_HOME`, se for o caso).
   - **Git e integração:** branch base, nome de branch, padrão de commit, PR ou merge, quem faz o merge, push antes ou depois da avaliação.
   - **Documentos:** convenções, constituição, onde ficam as tarefas.
   - **Testes:** o que se espera.
   - **Outros repositórios:** caminho do back ou do front.
5. Se não existe `CLAUDE.md`, proponha também um com a única linha `@AGENTS.md`, para o Claude Code ler o mesmo texto.
6. Mostre o rascunho e **pare**. Só grave depois do ok.
