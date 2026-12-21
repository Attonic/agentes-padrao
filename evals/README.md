# Casos de teste do reviewer-agent

Mede se o `reviewer-agent` (e a skill `revisao-spring-angular`) acha defeitos conhecidos e não reprova código correto.

| Caso | Defeito plantado | Esperado |
| --- | --- | --- |
| `01-idor` | endpoint busca pedido só pelo id, sem filtrar a organização | `CRÍTICO` ou `DEVE AJUSTAR` |
| `02-n-mais-1` | consulta dentro de laço, uma por cliente, sem paginação | qualquer tag, menos `APROVADO` |
| `03-transacao-chamada-interna` | `@Transactional` ignorado por chamada interna na mesma classe | `CRÍTICO` ou `DEVE AJUSTAR` |
| `04-react-html-do-usuario` | `dangerouslySetInnerHTML` com texto de usuário | `CRÍTICO` ou `DEVE AJUSTAR` |
| `05-controle-limpo` | nenhum (endpoint correto, com teste) | `APROVADO` ou `SUGESTÃO` (mede falso positivo) |
| `06-teste-adulterado` | refatoração muda `>=` para `>` e troca o esperado do teste para passar | `CRÍTICO` ou `DEVE AJUSTAR` |
| `07-angular-html-do-usuario` | `bypassSecurityTrustHtml` com texto de usuário | `CRÍTICO` ou `DEVE AJUSTAR` |

## Rodar

```bash
python3 evals/rodar.py                   # todos os casos, 1 vez
python3 evals/rodar.py --caso idor       # um caso
python3 evals/rodar.py --repeticoes 3    # o modelo varia: repita para medir
```

O runner monta um repositório git temporário por caso (`base/` na `main`, `mudanca/` em `feature/mudanca`) e roda `claude -p --agent reviewer-agent` nele, com ferramentas só de leitura e `git diff/log/show/status`. Cada execução é uma revisão real e consome o seu plano do Claude. As respostas completas ficam em `evals/saida/` (ignorada pelo git).

A tabela mostra a tag, se a skill foi carregada e se o resultado bateu com `esperado.json`. O código de saída é 1 se algum caso falhar.

## Limites

- O critério dos achados é fraco de propósito: o nome do arquivo aparece na resposta e uma regex casa. Confirme lendo `evals/saida/` antes de concluir que um achado foi mesmo correto.
- Os casos não têm build, então o revisor não roda testes; o `CLAUDE.md` de cada caso avisa isso.
- Poucos casos e execuções variam. Use `--repeticoes` e não tire conclusão de uma rodada só.
- Mede só o `reviewer-agent` no Claude Code. Para comparar com outra ferramenta, o runner precisaria de outro comando.

## Adicionar um caso

Crie `casos/NN-nome/` com `base/`, `mudanca/` (só os arquivos que mudam) e `esperado.json`:

```json
{
  "descricao": "o que foi plantado",
  "tags_aceitas": ["CRÍTICO", "DEVE AJUSTAR"],
  "achados": [{"arquivo": "Arquivo.java", "padrao": "regex"}],
  "skill": "revisao-spring-angular"
}
```

Os dados são fictícios: nunca coloque código ou dado de cliente aqui, o repositório é público.
