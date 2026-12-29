---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Ambiente de Execução do Workflow"
aula: 4
titulo: "Contextos"
duracao: "08:04"
status: transcrita
conteudo_id: 903
video_id: "636e9d1b-e327-42fb-9a75-252bb77977a4"
temas: []
---

# Contextos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Ambiente de Execução do Workflow](dp07-m06-ambiente-de-execucao-do-workflow.md)

← [Variáveis de Ambiente](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a03-variaveis-de-ambiente.md) · [Variáveis](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a05-variaveis.md) →

## Conteúdo

Workflow:

```yaml
name: Como usar variavel de ambiente e contexto do GitHub Actions
on:
    push:
        branches: [main]
env:
  ENV_WORKFLOW: "Valor WORKFLOW"
jobs:
  contextos:
    runs-on: ubuntu-latest
    env:
        ENV_JOB: "Valor JOB CONTEXT"
    steps:
      - name: Contexto github
        env:
          GITHUB_CONTEXT: ${{ toJson(github) }}
        run: echo "$GITHUB_CONTEXT"
      - name: Contexto env
        env:
          ENV_CONTEXT: ${{ toJson(env) }}
        run: echo "$ENV_CONTEXT"
      - name: Contexto job
        env:
          JOB_CONTEXT: ${{ toJson(job) }}
        run: echo "$JOB_CONTEXT"
      - name: Contexto steps
        env:
          STEPS_CONTEXT: ${{ toJson(steps) }}
        run: echo "$STEPS_CONTEXT"
      - name: Contexto runner
        env:
          RUNNER_CONTEXT: ${{ toJson(runner) }}
        run: echo "$RUNNER_CONTEXT"
```

## Transcrição

**[00:00]** Bom, agora a gente vai falar sobre outros elementos que a gente pode trabalhar aqui no workflow que dão informações para a gente também, que são os contextos. Os contextos são formas de armazenamento de informações sobre o nosso fluxo de trabalho, sobre variáveis, sobre secrets. São informações que eu tenho ali, que o próprio GitHub me dá, e eles separem em alguns contextos para eu saber exatamente qual informação pegar ficou meio confuso né mas basicamente os contextos eles são informações já pré-armazenadas do GitHub e determinadas até por mim que eu vou utilizar para saber melhor como utilizar contextos tem também na documentação, você vê que boa parte do que tem de informação, de armazenamento de dados no GitHub Actions, a própria documentação já vai me dar isso aqui.

**[00:55]** Inclusive eu tenho como acessar aqui o artigo em português, acessar também a documentação em português. Eu gosto de tentar sempre utilizar aqui o inglês, mas você pode pegar aqui e acessar o contexto, ou melhor, a documentação aqui em português também, certo? Então, o contexto, como eu disse, são informações que são armazenadas no GitHub e eles são separados por nomes de contexto e aqui ó você vê quais são os contextos que eu tenho disponíveis ou seja eu tenho aqui ó o GitHub o contexto chamado GitHub onde eu tenho informações diretas do meu GitHub eu tenho aqui o envi que são informações de variáveis do meu workflow do meu job ou do meu step. Eu tenho aqui o vars, que a gente vai ver daqui a pouquinho.

**[01:47]** Eu tenho informações sobre o meu job, sobre os jobs, sobre os steps, sobre os meus runners, sobre secrets, sobre strategies e também sobre matriz. E também tenho aqui os inputs. A gente vai ver depois sobre inputs, matriz e o strategy. Mas você vê que eu tenho diversos objetos que eu posso acessar com outro contexto para obter as informações que eu possa precisar. Para você verificar melhor quais são os tipos de valores que você pode pegar em cada contexto, você pode ver na documentação específica de cada um deles. Aqui, por exemplo, no GitHub, ele mostra aqui as informações que podem ser coletadas.

**[02:36]** E por aí vai. Em cada um deles aqui, eu tenho a documentação que ele explica. Mas para ficar melhor da gente visualizarizar para ficar algo mais didático né para você visualizar melhor eu separei aqui é um workflow onde a gente vai visualizar isso de uma forma bem mais eficiente esse cara aqui eu vou disponibilizar para vocês aí embaixo na plataforma junto com a documentação e eu vou mostrar aqui pra vocês como visualizar esses contextos então eu vou editar aqui certo e eu vou deixa eu abrir aqui o editor que vai ser melhor né deixa eu abrir aqui no VS Code que vai ser melhor a gente visualizar certo e aí a gente vai vir aqui colocar aqui e eu vou pegar aqui a estrutura que eu já montei certo aqui já e no caso eu vou disponibilizar elas aí pra vocês esse cara aqui pra vocês botar aqui só o workflow dispatch como manual e basicamente que eu tô fazendo aqui eu tô criando aqui é uma pipeline workflow onde eu tenho um job que pega o contexto do GitHub e transforma aqui para JSON e armazena numa variável de ambiente e depois imprimir e aí você vai conseguir ver o contexto do GitHub, o contexto Envy, o contexto Job, o contexto Step e o contexto Runner. Todos esses caras que estão aqui na documentação. Os outros a gente vai ver ainda mais para frente quando a gente ver outros conceitos aqui do GitHub. Mas aqui você já vai

**[04:18]** conseguir ver os principais. E esse carinha aqui, o toJson, é uma função que eu utilizo no GitHub Actions, a gente vai ver mais sobre isso na frente também. Eu só quero que você veja aqui os valores, então eu vou pegar aqui, vou adicionar, vou alterar aqui, alterar para contexto, agora com o texto e a gente vai visualizar esse carinha agora executo aqui e agora a gente vem aqui no repositório e visualiza as informações vamos lá deixa eu pegar aqui vamos executar beleza atualizar ele aqui beleza executo vai ter aqui o contexto e aí a gente consegue ver aqui ó em cada um deles a gente consegue ver o output olha lá ele me mostra aqui o output quando eu pego todas as informações do meu contexto aqui do GitHub então você, você vê aqui que eu tenho o repository owner, eu tenho o repository owner id, eu tenho aqui o job, ou seja, eu tenho aqui o job que está sendo utilizado, eu tenho aqui a branch que está sendo utilizada, eu tenho o run id, eu tenho o run number, que a gente utilizou agora há pouco, eu tenho aqui o repository id, eu tenho o evento, que foi aqui disparado, eu tenho aqui todas as informações que o GitHub me dá,

**[05:59]** e a gente consegue trabalhar com esse cara, beleza? A gente consegue trabalhar aqui com todas essas informações do GitHub. Se eu diminuir aqui e for no Envy, eu tenho aqui as variáveis que eu tenho especificado. Então você vê que aqui, as variáveis de ambiente eu consigo pegar tanto pelo pelo nome da variável quanto também aqui ó pelo envi pelo contexto envi se eu pegar aqui o código eu tenho o envi workflow e eu tenho aqui o envi job também definido e eu consigo pegar aqui ó envi workflow e o envi job aqui também utilizando o contexto envi aqui no caso eu tenho o job é o contexto do job ele, utilizando o contexto env. Aqui no caso, eu tenho o job.

**[06:46]** É o contexto do job. Ele me mostra aqui o status de execução. Eu tenho aqui os steps. Ele me mostra aqui as informações dos steps. Eu tenho aqui também o contexto do runner. Aqui ele me mostra qual é o sistema operacional. No caso é o Linux. Ele me mostra a arquitetura. Ele me mostra o nome, ele me mostra o environment, ele me dá diversas informações sobre o runner. E ele me dá aqui também sobre o job. Aqui, no caso, ele já completou o evento de encerramento. Ele mostra que o contexto do job está aqui em cima. Aqui o contexto do job está aqui em cima. Certo? Então, esse uso de contexto, ele vai te dar diversas informações para você trabalhar ali e controlar o fluxo do seu workflow que a gente vai ver nos próximos capítulos.

**[07:37]** Pode parecer bobeira, pode parecer que esses caras aqui, esses contextos não são utilizados, mas você vai utilizar muito para gerenciar o fluxo do seu workflow que a gente vai ver mais para frente. Então, eu recomendo que você veja os contextos, verifique aqui as informações, os objetos, o que você pode pegar neles e a gente vai utilizar mais no decorrer aqui do nosso curso, certo?

---

← [Variáveis de Ambiente](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a03-variaveis-de-ambiente.md) · [Variáveis](../m06-ambiente-de-execucao-do-workflow/dp07-m06-a05-variaveis.md) →
