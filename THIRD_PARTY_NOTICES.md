# Avisos e atribuições de terceiros

Este repositório adapta princípios e padrões de projetos de código aberto licenciados sob as licenças MIT e Apache-2.0 (indicada em cada item). Nenhum arquivo foi copiado integralmente; todas as ideias foram reescritas em português para este conjunto de agentes e skills.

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

## Impeccable
- Origem: https://github.com/pbakaus/impeccable
- Licença: Apache License 2.0 (https://www.apache.org/licenses/LICENSE-2.0) — Copyright 2025 Paul Bakaus
- O que foi adaptado, com alterações: severidade P0 a P3, ideia do `DESIGN.md` e itens do piso de contraste, estados e responsividade (`skills/revisao-visual/`, `skills/direcao-visual/`).

## Anthropic `frontend-design`
- Origem: https://github.com/anthropics/skills/tree/main/skills/frontend-design
- Licença: Apache License 2.0 (`LICENSE.txt` da skill) — Anthropic
- O que foi adaptado, com alterações: direção ancorada no assunto, sinais de escolha no automático, plano de tokens antes do código e textos de interface (`skills/direcao-visual/`).

## no-slop-design
- Origem: https://github.com/agshinrajabov/no-slop-design
- Licença: MIT License — Copyright (c) 2026 Agshin Rajabov and contributors
- O que foi adaptado: modelo de `DESIGN.md` e registro do contexto de uso (`skills/direcao-visual/`).

## Hallmark
- Origem: https://github.com/Nutlope/hallmark
- Licença: MIT License — Copyright (c) 2026 Hallmark contributors
- O que foi adaptado: só a noção de um piso que não se dispensa (`skills/revisao-visual/`); as regras contra rótulos em maiúsculas espaçadas e textos unidos por " · " não foram adotadas.

## no-slop-ui
- Origem: https://github.com/LeoStehlik/no-slop-ui
- Licença: MIT License — Copyright (c) 2026 Leo Stehlik
- O que foi adaptado: o sistema existente do projeto prevalece e revisão não edita (`skills/direcao-visual/`, `skills/revisao-visual/`).

## Emil Kowalski skills
- Origem: https://github.com/emilkowalski/skills
- Licença: MIT License — Copyright (c) 2026 Emil Kowalski
- O que foi adaptado: quando animar, durações, curvas e movimento reduzido (`skills/revisao-visual/`).

## UI UX Pro Max
- Origem: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Licença: MIT License — Copyright (c) 2024 Next Level Builder
- O que foi adaptado: acessibilidade como prioridade 1 (`skills/revisao-visual/`).

## Taste Skill
- Origem: https://github.com/Leonxlnx/taste-skill
- Licença: MIT License — Copyright (c) 2026 Leonxlnx
- O que foi adaptado: conferir no navegador e regras de textos de interface (`skills/direcao-visual/`, `skills/revisao-visual/`).

## design-anti-slop
- Origem: https://github.com/prathameshagrawal/design-anti-slop
- Sem licença publicada: serviu apenas de inspiração (forçar especificidade antes de desenhar); nenhum texto foi copiado.

---

Texto padrão da licença MIT aplicável aos projetos MIT acima:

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
