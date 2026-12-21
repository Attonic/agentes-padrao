---
name: entrega-tarefa
description: Commita na branch da tarefa e publica conforme o AGENTS.md ou CLAUDE.md do projeto, sem merge sem aprovação. Use quando o código da tarefa estiver pronto e testado.
---

1. Leia a seção de git e integração do `AGENTS.md` ou do `CLAUDE.md`. Ela prevalece.
2. Confira que está na branch da tarefa, nunca na `main` nem na branch de integração.
3. `git status` e `git diff`; `git add` por caminho, só os arquivos da tarefa. Nada de `.env`, chave ou artefato de build.
4. Commit no padrão do projeto. Menção à IA e trailer `Co-Authored-By` seguem o que o projeto definir; sem definição, não inclua.
5. Push e PR antes da avaliação **só se o projeto mandar**. Sem definição, pare no commit e pergunte.
6. Nunca `push --force`. Merge só depois da aprovação do usuário e se o projeto deixar o agente fazer.
7. Se algo falhar, deixe o commit na branch e responda `STATUS: BLOQUEADO`, com o comando e o erro.
