# DESIGN.md

Fica na raiz do projeto, salvo regra dele. Curto (até ~100 linhas): só o que já foi decidido. Se o projeto já tem tema ou arquivo de tokens, aponte para ele em vez de copiar os valores.

```markdown
# Design de <produto>
Status: proposta | aprovado em AAAA-MM-DD

## Para quem e para quê
Usuário, contexto de uso, tarefa principal.
## Direção
Uma frase e o motivo. O que o produto não é.
## Cores
Token | valor | uso (fundo, superfície, texto, texto secundário, ação, erro, sucesso, foco).
## Tipografia
Famílias (com licença e de onde são servidas), escala, pesos, números tabulares onde há comparação.
## Espaço, forma e profundidade
Escala de espaçamento, raios, bordas, sombras.
## Movimento
Durações, curvas e o que fica parado.
## Componentes e estados
Reaproveitados do projeto; novos, com motivo; foco, desabilitado, carregando, vazio, erro.
## Telas estreitas
O que muda em 360 px.
## Texto
Tom, idioma, verbos das ações.
## Decisões
Data, decisão, motivo.
```

## Tokens
- Nome por função (`--cor-texto`, `--cor-acao`), não pelo valor (`--azul-500`) no componente.
- Cada cor de texto com o fundo em que vai e o contraste conferido (4,5:1; texto grande, ícone e borda de controle, 3:1).
- Tema escuro só se o projeto tem ou pediu.
