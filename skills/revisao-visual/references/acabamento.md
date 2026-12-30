# Acabamento

Tokens de movimento do projeto prevalecem sobre os valores abaixo.

## Movimento
- Só com propósito: resposta à ação, mostrar de onde veio, mudança de estado. Ação repetida muitas vezes ou pelo teclado: sem animação.
- Interface abaixo de ~300 ms (janela e gaveta até ~500 ms); saída um pouco mais rápida que a entrada.
- Entrada com `ease-out`; evite `ease-in` e `scale(0)` (comece em ~0,95 com opacidade).
- Nomeie as propriedades (nunca `transition: all`); prefira `transform` e `opacity`.
- Movimento reduzido: troque deslocamento por transição discreta, sem perder o aviso de estado.
- `:hover` só onde há ponteiro (`@media (hover: hover)`); nada importante só no hover.

## Detalhe
- Botão responde ao toque e não deixa enviar duas vezes enquanto carrega.
- Raio interno menor que o externo em blocos aninhados.
- Alinhamento ótico de ícone com texto; números tabulares em colunas.
- Menu, janela e aviso fechados não recebem clique nem Tab; janela devolve o foco.
- Anel de foco e seleção de texto combinam com a paleta.
