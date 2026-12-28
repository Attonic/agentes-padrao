---
name: entrega-tarefa
description: Commita na branch da tarefa, publica conforme o projeto e padroniza o relatório de entrega dos devs. Use ao concluir a implementação.
---

1. Leia git/integração do `AGENTS.md` ou `CLAUDE.md` (ele prevalece).
2. Confirme que está na branch da tarefa, nunca em `main` ou na branch de integração.
3. Rode `git status` e `git diff`; use `git add` por caminho só nos arquivos da tarefa (nada de `.env`, chave ou artefato de build).
4. Commite no padrão do projeto. Menção à IA e `Co-Authored-By` só se o projeto pedir.
5. Push e PR antes da avaliação **só se o projeto mandar**; sem definição, pare no commit e pergunte.
6. Nunca `push --force`. Merge só após aprovação do usuário e se o projeto permitir.
7. Se algo falhar, deixe o commit na branch e responda `STATUS: BLOQUEADO` com comando, erro e o que falta.

## Formato do relatório de entrega
```
STATUS: PRONTO PARA REVISÃO
Branch e commits
O que mudou e por quê
Testes rodados e resultado
Testes existentes alterados ou removidos, e por quê (ou "nenhum")
O que não foi verificado
Como testar manualmente (passos/tela e resultado esperado)
```
Se algo obrigatório falhar ou não puder rodar: `STATUS: BLOQUEADO`, com comando, erro e o que falta.
