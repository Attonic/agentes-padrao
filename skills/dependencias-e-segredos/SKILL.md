---
name: dependencias-e-segredos
description: Verifica dependências vulneráveis, segredos versionados e configuração de Docker e CI. Use quando pedirem para checar CVE, bibliotecas, credenciais vazadas, Dockerfile, compose ou pipeline.
---

Veja o que existe antes: `command -v gitleaks osv-scanner trivy npm mvn`. Não instale nada; o que faltar vai em "Não verificado", com a sugestão de instalar.

## Segredos
- `git ls-files | grep -iE '\.env|\.pem$|\.key$|\.p12$|\.jks$|credential|secret'` lista arquivo sensível versionado sem abri-lo.
- Confira se `.gitignore` cobre esses arquivos.
- Com gitleaks: `gitleaks git --redact -v .` (histórico). Sempre com `--redact`.
- Segredo encontrado: a primeira ação é **revogar e trocar**. Apagar do histórico não basta e reescrever histórico só com autorização.

## Dependências
Envia nomes e versões a um serviço externo: avise antes.
- Front: `npm audit` na pasta com o lockfile. Nunca `npm audit fix`.
- Com osv-scanner: `osv-scanner scan source -r .`
- Back sem scanner: registre as versões do `pom.xml` e do Spring Boot e marque como não verificado.
- Para cada falha: pacote, versão atual, versão corrigida, se o projeto usa o trecho vulnerável (ou "não confirmado").

## Docker e CI
- Imagem com versão fixa, usuário não root, segredo fora de `ENV`, `ARG` e camada, portas de banco não publicadas.
- GitHub Actions: action de terceiro fixada por SHA, `permissions` mínimas, sem `pull_request_target` executando código do PR, segredo fora de log.
