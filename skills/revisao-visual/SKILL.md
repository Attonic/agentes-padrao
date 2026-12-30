---
name: revisao-visual
description: Confere uma tela pronta ou protótipo por capturas em computador e 360 px e lista achados por severidade (P0 a P3), sem editar código. Use depois de implementar tela nova ou redesenho, ou quando pedirem revisão visual, de layout ou de acessibilidade na tela.
---

**Não corrija código.** Compare com o design aprovado, o protótipo e o `DESIGN.md`; eles prevalecem sobre as regras genéricas. Gosto pessoal não é achado.

## Capturas
Cada tela do escopo em computador (1440 px) e 360 px, com os estados que der para provocar (carregando, vazio, erro, sem permissão).
1. Use o que o projeto já tem (ex.: `npx --no-install playwright screenshot --viewport-size=360,800 --full-page <url> <arquivo.png>`). Não instale nada.
2. Só com Chrome/Chromium: `google-chrome --headless=new --screenshot=<arquivo.png> --window-size=1440,900 <url>`. **Para 360 px, `--window-size=360` não serve** (a página é montada com 500 px): capture um HTML com `<body style="margin:0"><iframe src="<url>" style="width:360px;height:800px;border:0">` usando `--window-size=500,800`.
3. Sem como capturar (ou página que não abre em moldura, ou exige login), peça as capturas ao usuário e marque "não verificado". Nunca avalie tela pelo código e chame de revisão visual.

Capturas fora do repositório (pasta temporária), salvo pedido.

## O que conferir
Nesta ordem: 1) acessibilidade e tarefa principal; 2) fidelidade ao aprovado; 3) 360 px; 4) estados e textos; 5) acabamento.
Piso em [references/piso.md](references/piso.md); movimento e detalhe em [references/acabamento.md](references/acabamento.md), só quando houver animação ou o piso já passar.
Teclado, foco, contraste, `prefers-reduced-motion` e cores fixas não aparecem na captura: confira no código com `Grep` ou no navegador, e diga como conferiu.

## Severidade
- **P0:** impede a tarefa (ação inacessível, conteúdo coberto ou cortado, teclado preso).
- **P1:** dificuldade séria ou falha WCAG AA, rolagem lateral em 360 px, divergência do aprovado, dado inventado, erro ou vazio sem saída.
- **P2:** incômodo com contorno (alinhamento, hierarquia, texto confuso).
- **P3:** acabamento. No máximo 5.

## Saída
1ª linha: `TAG: [DEVE AJUSTAR]` (há P0 ou P1), `TAG: [SUGESTÃO]` (só P2/P3) ou `TAG: [APROVADO]`.
Cada achado em 1 ou 2 linhas: severidade, tela e largura, o que se vê, menor correção (`arquivo:linha` se souber). Feche com o que foi capturado e o que não foi verificado. Nova rodada: só os achados anteriores e o que a correção tocou.
