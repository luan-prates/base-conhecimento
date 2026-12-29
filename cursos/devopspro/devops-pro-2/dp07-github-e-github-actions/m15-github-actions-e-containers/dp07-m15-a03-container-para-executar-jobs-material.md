---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "GitHub Actions e Containers"
aula: 3
titulo: "Container para Executar Jobs - Material"
duracao: ""
status: material
conteudo_id: 953
video_id: ""
temas: []
---

# Container para Executar Jobs - Material

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [GitHub Actions e Containers](dp07-m15-github-actions-e-containers.md)

← [Container para Executar Jobs](../m15-github-actions-e-containers/dp07-m15-a02-container-para-executar-jobs.md) · [Container como Action](../m15-github-actions-e-containers/dp07-m15-a04-container-como-action.md) →

## Conteúdo

Workflow Inicial

```yaml
name: Teste Container
on:
    workflow_dispatch:
jobs:
    build-test:
        runs-on: ubuntu-latest
        steps:
            - name: Checkout
              uses: actions/checkout@v4
            - name: Verificar a versão do Python
              run: python3 --version
            - name: Instalação curl Alpine
              run: apk add curl
            - name: Executando o curl
              run: curl https://www.google.com
```

Documentação do GitHub Actions

https://docs.github.com/en/actions/using-jobs/running-jobs-in-a-container

---

← [Container para Executar Jobs](../m15-github-actions-e-containers/dp07-m15-a02-container-para-executar-jobs.md) · [Container como Action](../m15-github-actions-e-containers/dp07-m15-a04-container-como-action.md) →
