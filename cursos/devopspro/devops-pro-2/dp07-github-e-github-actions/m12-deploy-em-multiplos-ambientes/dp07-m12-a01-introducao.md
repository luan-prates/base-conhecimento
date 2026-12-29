---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Deploy em Múltiplos Ambientes"
aula: 1
titulo: "Introdução"
duracao: "04:35"
status: transcrita
conteudo_id: 937
video_id: "747de914-bd62-42d8-a446-43a25a1ae760"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Deploy em Múltiplos Ambientes](dp07-m12-deploy-em-multiplos-ambientes.md)

← [Proteção de Environments](../m11-gerenciamento-de-ambientes/dp07-m11-a04-protecao-de-environments.md) · [Como criar environments](../m12-deploy-em-multiplos-ambientes/dp07-m12-a02-como-criar-environments.md) →

## Conteúdo

Repositório

https://github.com/KubeDev/primeira-pipeline-cicd

Manifesto Inicial

```yaml
name: CI-CD
on:
  push:
    branches: ["main"]
  workflow_dispatch:
jobs:
  CI:
    runs-on: ubuntu-latest
    steps:
    - name: Obtendo o código
      uses: actions/checkout@v4.1.5
    - name: Autenticação no Docker Hub
      uses: docker/login-action@v3.1.0
      with:
        username: ${{ secrets.DOCKERHUB_USERNAME }}
        password: ${{ secrets.DOCKERHUB_TOKEN }}
    - name: Build da Imagem Docker
      uses: docker/build-push-action@v5.3.0
      with:
        context: ./src
        file: ./src/Dockerfile
        push: true
        tags: |
          fabricioveronez/aula-primeira-pipeline:v${{ github.run_number }}
          fabricioveronez/aula-primeira-pipeline:latest
  CD:
    runs-on: ubuntu-latest
    needs: [CI]
    steps:
    - name: Obtendo o código
      uses: actions/checkout@v4.1.5
    - name: Configuração de contexto do Kubernetes
      uses: azure/k8s-set-context@v4.0.0
      with:
        method: kubeconfig
        kubeconfig: ${{ secrets.K8S_CONFIG }}
    - name: Execução do Manifesto
      uses: Azure/k8s-deploy@v5
      with:
        manifests: |
          ./k8s/deployment.yaml
        images: |
          fabricioveronez/aula-primeira-pipeline:v${{ github.run_number }}
```

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse capítulo aqui do curso de GitHub e GitHub Actions. Aqui a gente vai fazer o deploy na prática de uma aplicação utilizando múltiplos ambientes. Essa prática aqui era uma continuação da prática que a gente fez alguns capítulos atrás quando fizemos o reaproveitamento de workflow aqui na criação da pipeline. Então você pode utilizar aquele projeto como base, já para você utilizar aqui também. E vamos dar sequência aqui agora com múltiplos ambientes. Eu já tenho aqui o repositório, o nosso primeira pipeline CI e CD.

**[00:45]** Esse cara, ele é um projeto que tem como base aqui o primeiro pipeline CI e CD do KubiDev. E se você está seguindo aqui as aulas sequencialmente, bonitinho, você já tem esse repositório criado. Então, a gente vai ter ele como start aqui nesse projeto também eu tenho aqui também um cluster kubernetes criado a kubectl get nodes de novo eu posso utilizar qualquer cluster kubernetes aqui por acaso eu tô utilizando o aks da Microsoft, mas você pode utilizar DigitalOcean, AWS, Google, tanto faz, não importa. O que importa é você ter aí o Cluster Kubernetes criado e ter também o arquivo Kubiconfig pra gente fazer aqui todas as configurações. Então, vamos voltar aqui pro repositório, dar uma revisada no conteúdo dele e também fazer as configurações corretas, testar para a gente seguir aqui com o projeto.

**[01:49]** Então, vamos lá. Abrindo aqui, eu tenho o main.yaml, que é a minha pipeline principal, onde eu tenho o CI aqui fazendo a integração contínua do meu projeto eu tenho aqui o cd também só que o cd ele tá chamando aqui ó o meu ambiente kubernetes só que pelo outro workflow que eu tenho aqui ó o deploy no kubernetes onde eu tenho o workflow call e ele faz aqui todo o deploy então forma, eu consigo ter um reaproveitamento do meu ambiente. Certo? Então, se eu voltar aqui em deployment, se eu vir aqui em deployment.yml, eu vou ter aqui o deploy do meu arquivo de manifesto.

**[02:41]** E aqui eu tenho o Dockerfile e o meu projeto em Go. Então agora, o primeiro passo é conferir aqui as configurações, porque aqui o main.yml utiliza o Docker Hub Username, o token, e aqui no deploy eu tenho o k8s-config, que é o meu secret com o meu arquivo Kubernetes. Então é importante você vir aqui ó de volta no repositório e testar aqui vindo em séries aqui secret variables actions ver se todos eles estão configurados corretos eu no caso aqui já coloquei as credenciais já coloquei com a 8s config se você não tiver feito ainda só vir aqui em update e eu vou testar aqui ver se o processo funciona, então vou ver aqui actions, vou ver aqui o ci e cd e vou fazer aqui a execução na mão, vamos ver, ele vai executar beleza, deixa eu dar só uma conferida aqui, ó, kubectl get all, eu não tenho nada aqui rodando no meu cluster, aqui não tem nada, ele vai ter que fazer esse processo e passar a fazer o deploy e o CD utilizando aqui o deploy K8S se eu vir aqui agora kubectl get all vamos lá tá lá, minha aplicação funcionando eu pego aqui o external IP coloco ele aqui vamos ver, a minha aplicação tem que estar funcionando

**[04:22]** show de bola funcionando então agora vamos fazer o seguinte vamos construir aqui a pipeline ou melhor vamos evoluir essa pipeline para fazer deploy em múltiplos ambientes

---

← [Proteção de Environments](../m11-gerenciamento-de-ambientes/dp07-m11-a04-protecao-de-environments.md) · [Como criar environments](../m12-deploy-em-multiplos-ambientes/dp07-m12-a02-como-criar-environments.md) →
