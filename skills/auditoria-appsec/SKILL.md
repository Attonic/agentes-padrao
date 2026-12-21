---
name: auditoria-appsec
description: Roteiro de auditoria de segurança de um projeto ou módulo web (Spring Boot, Angular, React), por camada e com severidade. Use quando pedirem auditoria, análise de segurança ou checagem antes de release. Para revisar um diff, use revisao-spring-angular.
---

## 1. Superfície
- Liste as entradas do escopo: endpoints, filas, jobs, uploads, webhooks.
- Ache a configuração de segurança e de onde vêm usuário e tenant.
- Divida por módulo se for grande e feche um antes do próximo.

## 2. Verificações, nesta ordem
1. **Autorização:** para cada endpoint, quem pode chamar e de quem é o recurso. Faça a tabela `endpoint | regra | onde é aplicada`. Sem regra no servidor é achado.
2. **Autenticação:** validação de token (assinatura, algoritmo, expiração, emissor), sessão e logout, hash de senha, recuperação de senha, limite de tentativas.
3. **Injeção e entrada:** SQL/JPQL concatenado, comando de shell, caminho de arquivo, URL montada com entrada (SSRF), desserialização, XSS.
4. **Upload e download:** tipo, tamanho, nome do arquivo, dono.
5. **Configuração:** `permitAll` amplo, CSRF, CORS com credenciais, actuator e Swagger expostos, headers, cookie sem `Secure`/`HttpOnly`/`SameSite`, erro com stack trace.
6. **Dado pessoal (LGPD, visão técnica):** o que é coletado, onde aparece em log, URL e resposta, e se há retenção e exclusão. Não dê parecer jurídico.
7. **Agentes e LLM**, se houver: entrada externa que vira instrução, ferramenta com permissão além do necessário, ação sem confirmação.

## 3. Severidade
| Severidade | Critério |
| --- | --- |
| Crítica | explorável sem privilégio especial, expõe ou corrompe dados |
| Alta | explorável com usuário comum ou condição simples |
| Média | depende de condição improvável ou tem impacto limitado |
| Baixa | endurecimento |

Cada achado: `arquivo:linha`, cenário concreto, correção e o teste que falharia hoje.
