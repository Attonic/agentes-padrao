# Piso

## Acessibilidade (primeiro)
- Contraste 4,5:1 no texto; 3:1 em texto grande, ícones, borda de controle e foco.
- Tudo alcançável e acionável pelo teclado, em ordem lógica, com foco visível.
- Campo com rótulo visível (placeholder não é rótulo); erro junto do campo, em texto.
- Botão só com ícone tem nome acessível; imagem informativa tem texto alternativo.
- Cor não é o único sinal. Botão é `button`, link é `a`, títulos em ordem.
- Alvo de toque de pelo menos 24×24 px; procure 44×44 nas ações principais.
- `prefers-reduced-motion` respeitado; zoom não bloqueado.

## 360 px
- Sem rolagem lateral na página (tabela larga rola dentro do próprio bloco ou vira lista).
- Nada cortado ou sobreposto; texto de corpo legível sem zoom (cerca de 16 px).
- Ação principal alcançável; barra fixa não cobre conteúdo nem o campo em foco.

## Conteúdo real
- Nome longo, lista vazia, muitos itens, valor grande, erro da API.
- Carregando sem salto de layout; vazio com próximo passo; erro com o que fazer.
- Sem métrica, depoimento, cliente ou selo inventado; sem "lorem ipsum" ou dado de exemplo sem aviso.

## Coerência
- Cores, fontes, espaços e raios pelos tokens do projeto.
- Mesma ação, mesmo nome e mesmo lugar em todas as telas.
