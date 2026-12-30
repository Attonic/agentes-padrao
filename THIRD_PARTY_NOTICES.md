# Avisos e atribuições de terceiros

Este repositório adapta princípios e padrões de projetos de código aberto licenciados sob a licença MIT. Nenhum arquivo foi copiado integralmente; todas as ideias foram adaptadas em português para este conjunto de agentes e skills.

## Ponytail
- Origem: https://github.com/dietrichgebert/ponytail
- Licença: MIT License — Copyright (c) 2026 DietrichGebert
- O que foi adaptado: escada de mudança mínima completa, teste obrigatório para lógica de risco, convenção de comentário `shortcut:` e revisão orientada a código conectado e menor correção eficaz; e auditoria somente leitura do repositório inspirada no `ponytail-audit` (`agents/dev-back-agent.md`, `agents/dev-front-agent.md`, `agents/reviewer-agent.md`, `skills/revisao-spring-angular/SKILL.md`, `skills/auditoria-enxuta/SKILL.md`).

## Cloudflare security-audit-skill
- Origem: https://github.com/cloudflare/security-audit-skill
- Licença: MIT License — Copyright (c) 2025-2026 Cloudflare, Inc.
- O que foi adaptado: estratégia de segurança em duas camadas (revisão leve de diff vs. auditoria profunda sob demanda em 6 fases), validação adversarial de achados, separação entre `confirmado` (com severidade) e `precisa validação` (sem severidade), e distinção entre vulnerabilidade e defesa em profundidade (`agents/security-agent.md`, `skills/auditoria-appsec/SKILL.md`, `skills/revisao-spring-angular/SKILL.md`).

## Solana AI Kit (`solanabr/ai-kit`)
- Origem: https://github.com/solanabr/ai-kit
- Licença: MIT License — Copyright (c) 2026 Superteam Brazil
- O que foi adaptado: princípios de economia de contexto — carregamento sob demanda ("load little, route the rest"), descrições curtas de agentes/skills e relatórios extensos em arquivo vinculado em vez do chat (`agents/*.md`, `skills/entrega-tarefa/SKILL.md`, `README.md`).

---

Texto padrão da licença MIT aplicável aos projetos acima:

```text
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
