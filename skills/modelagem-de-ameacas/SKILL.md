---
name: modelagem-de-ameacas
description: Modelagem de ameaças (STRIDE) curta para uma funcionalidade ou arquitetura, antes de implementar. Use quando o desenho envolver login, permissão, dinheiro, dado pessoal, upload, integração externa ou agente de IA.
---

Uma página. Só o que muda decisão de projeto.

1. **Ativos:** o que vale proteger aqui.
2. **Atores:** anônimo, usuário, usuário de outro tenant, admin, sistema externo.
3. **Fluxo e fronteiras de confiança:** por onde o dado entra e onde muda de dono (navegador, API, banco, fila, terceiro, LLM).
4. **Ameaças por fronteira (STRIDE):** falsificação de identidade, adulteração, repúdio, vazamento, negação de serviço, elevação de privilégio. Pule o que não se aplica.
5. **As até 7 mais relevantes**, em tabela: ameaça | impacto | mitigação | teste que comprova.
6. **Decisões em aberto** para o usuário. Não decida por ele.

Aponte mitigação desproporcional ao risco e proponha a mais simples.
