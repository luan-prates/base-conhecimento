---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 2
titulo: "Triggers no Workflow"
duracao: "04:15"
status: transcrita
conteudo_id: 912
video_id: "623f4a33-7f06-4eb5-be1e-2ccec7b0799a"
temas: []
---

# Triggers no Workflow

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Introdução](../m08-controle-de-execucao-do-workflow/dp07-m08-a01-introducao.md) · [Como usar o workflow_dispatch](../m08-controle-de-execucao-do-workflow/dp07-m08-a03-como-usar-o-workflow-dispatch.md) →

## Conteúdo

Documentação com as Triggers do GitHub Actions:
 https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows

## Transcrição

**[00:00]** A primeira aula aqui que nós vamos falar vai ser sobre triggers no nosso workflow. O que são triggers? As triggers vão ser os gatilhos, vão ser os eventos que vão disparar os nossos workflows. São os eventos que vão fazer com que os nossos workflows iniciem. E o workflow pode ser definido e configurado de diversas formas diferentes. Você pode executar de diversas formas diferentes. Você pode executar de diversas formas diferentes, mas tudo isso tem um fluxo. Como é que é o fluxo do workflow assim que um evento acontece? O evento vai acontecer ali, por exemplo, um push no seu código, na sua branch main, no seu código, na sua branch main, ou um pull request, ou a criação de um card, enfim, vários eventos acontecem no seu repositório de Git. E assim que acontece um evento, o GitHub vai buscar no diretório .git.workflows os workflows que assinam esse evento.

**[01:06]** assinam esse evento e aí com isso encontrado ali um workflow que dispare esse evento o workflow ele vai ser disparado ele vai ser inicializado levando em consideração a base de código corrente ou seja você fez um push na branch sei lá feature e você disparou evento, você assinou esse evento em um workflow. Toda vez que for feito um post na branch de feature, ele deve disparar essa automação, esse workflow. Então, o que vai acontecer? Vai ser disparado levando em consideração toda a base de código da branch feature, certo? E não vai ser considerado da branch main, apenas se o evento acontecer na branch main. Então, isso tem que estar bem guardado para você, tem que ser bem assimilado, porque eu vejo muitos erros em relação a isso.

**[02:00]** Puts, acontece ali um evento, você acha que vai ser disparado ali com a base de código da main, mas acha que vai ser disparado com a base de código da main, mas na verdade vai ser disparado com outra base de código. E aí você acaba achando que é um erro, mas não é. É simplesmente o próprio comportamento do GitHub. Eu quero mostrar para você aqui uma página da documentação do GitHub, que vai estar aí embaixo na plataforma, onde eu tenho aqui os eventos que você pode utilizar para disparar os workflows, quais triggers que você pode definir. Então, aqui eu tenho eventos de proteção, de regra de proteção, eu tenho aqui de issue criada, eu tenho de milestone criado, a gente não vai abordar sobre issue nem sobre milestone, mas eu tenho aqui também sobre push, que é quando você envia o código para uma branch.

**[03:01]** Cara, aqui é a lista completa de todos os eventos que você pode definir no workflow a gente não vai ver essa lista toda porque a lista aqui ó ela é gigante eu vou mostrar para você aqui no nosso curso os principais que você vai utilizar mas depois dá uma olhada aqui nessa lista. Como eu disse, o link da documentação vai estar aí embaixo. É importante você conhecer para você saber as possibilidades. Então, pega aqui, dá uma olhada, testa, valida, faz os seus laboratórios. Se você não fizer em todos, tenta vir aqui na maioria e nos principais que você acredita que vai utilizar certo então o link vai estar aí embaixo e aqui no curso a gente vai ver os principais a gente vai falar aqui sobre o workflow dispatch sobre o push o pull request o scheduler o workflow call e o repository dispatch esse aqui vão ser os que você mais vai ver aí no mercado que você vai utilizar bastante então são esses que a gente vai ver certo começando com o workflow dispatch então vamos lá

---

← [Introdução](../m08-controle-de-execucao-do-workflow/dp07-m08-a01-introducao.md) · [Como usar o workflow_dispatch](../m08-controle-de-execucao-do-workflow/dp07-m08-a03-como-usar-o-workflow-dispatch.md) →
