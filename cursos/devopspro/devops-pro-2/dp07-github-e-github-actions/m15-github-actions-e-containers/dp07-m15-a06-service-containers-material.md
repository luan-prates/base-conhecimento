---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "GitHub Actions e Containers"
aula: 6
titulo: "Service Containers - Material"
duracao: ""
status: material
conteudo_id: 956
video_id: ""
temas: []
---

# Service Containers - Material

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [GitHub Actions e Containers](dp07-m15-github-actions-e-containers.md)

← [Service Containers](../m15-github-actions-e-containers/dp07-m15-a05-service-containers.md) · [Introdução](../m16-self-hosted-runners/dp07-m16-a01-introducao.md) →

## Conteúdo

Repositório

https://github.com/KubeDev/Review-Filmes

Pipeline Inicial

```yaml
name: Teste Integração
on:
    workflow_dispatch:
jobs:
    build-test:
        runs-on: ubuntu-latest
        steps:
            - name: Checkout
              uses: actions/checkout@v4
            - name: Setup .NET
              uses: actions/setup-dotnet@v4
              with:
                dotnet-version: 8.0.x
            - name: Teste de Integração
              env:
                ConnectionStrings__DefaultConnection: "Host=localhost;Database=review;Username=review;Password=Passw0rd2023!"
              run: dotnet test ./src/Review-Filmes.Test.Integration/Review-Filmes.Test.Integration.csproj --verbosity normal
```

Documentação

https://docs.github.com/en/actions/using-containerized-services

---

← [Service Containers](../m15-github-actions-e-containers/dp07-m15-a05-service-containers.md) · [Introdução](../m16-self-hosted-runners/dp07-m16-a01-introducao.md) →
