---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Controle de Execução do Workflow"
aula: 7
titulo: "Expressões e Operadores"
duracao: "09:45"
status: transcrita
conteudo_id: 917
video_id: "c09826ce-5c9c-49a3-9382-96a0b8ad947a"
temas: []
---

# Expressões e Operadores

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Controle de Execução do Workflow](dp07-m08-controle-de-execucao-do-workflow.md)

← [Como usar o schedule](../m08-controle-de-execucao-do-workflow/dp07-m08-a06-como-usar-o-schedule.md) · [Funções](../m08-controle-de-execucao-do-workflow/dp07-m08-a08-funcoes.md) →

## Conteúdo

Documentação do GitHub:

https://docs.github.com/en/actions/learn-github-actions/expressions#operators

## Transcrição

**[00:00]** Bom, então agora que você já sabe como disparar as triggers, trabalhar com os eventos no GitHub Actions, vamos ver como é que a gente consegue manipular as informações. E a gente já viu aqui nas aulas anteriores que para acessar as informações de input, contexto e tudo mais no GitHub Actions, eu vou utilizar a expressão, que nada mais é do que, deixa eu compartilhar aqui a tela, Que nada mais é, deixa eu compartilhar aqui a tela, nada mais é do que utilizar aqui o formato chaves, dólar na verdade, e aqui no caso duas chaves para abrir e depois duas chaves para fechar. E aí eu consigo acessar aqui os meus inputs, eu consigo acessar aqui os meus contextos do GitHub e os meus Secrets e tudo mais. Mas além disso eu tenho as expressões onde eu consigo manipular essas informações aqui no meu fluxo.

**[00:55]** Eu tenho aqui a lista de operadores do GitHub Actions, o link vai estar aí embaixo na plataforma para você consultar. E aqui eu tenho diversos operadores diferentes. Eu tenho aqui operadores lógicos de agrupamento. Eu tenho aqui para acessar índices quando eu trabalho com coleções. Para eu trabalhar com operador de negação. Para eu trabalhar com operador menor, maior e por aí vai. Não igual, igual, and, or, o e e o ou e por aí vai. E aí ele vai me retornar aqui os inputs de informação. Então vamos ver aqui alguns exemplos de como eu posso trabalhar aqui com esses operadores e acessar as informações.

**[01:48]** Eu vou mudar aqui de novo para, ao invés de utilizar o Scheduler, eu vou utilizar aqui, deixa eu botar aqui na main novamente, certo? E vamos trabalhar aqui com o Workflow Dispatch. Eu vou botar aqui alguns inputs e a gente vai trabalhar com os operadores. Pelo menos aqui com os principais. Então, eu venho aqui, vou botar o workflow dispatch, certo? E aqui a gente vai declarar alguns inputs, certo? Vou pegar aqui, vou botar aqui um valor numérico beleza opa botei aqui dois pontos botar aqui o valor numérico vou botar aqui o tipo que no caso vai ser string aqui eu não vou entrar em detalhes de description required não vou botar nada disso tá vou botar aqui só o valor default para gente trabalhar só para ser um exemplo e aqui eu vou colocando aqui todos os valores vou botar aqui aqui no caso eu botei string no caso é number number beleza vou botar aqui valor string vou botar aqui o meu type como type como string vou botar aqui também o default vou botar aqui também o default, vou botar aqui um type como boolean e aqui eu vou definir o default como

**[03:53]** verdadeiro, certo? Tão simples quanto isso aqui. E agora eu vou colocar aqui alguns exemplos de manipulação que a gente pode fazer. exemplos de manipulação que a gente pode fazer vou remover aqui esse action vou colocar aqui operação com string vou colocar aqui alguns exemplos então eu vou fazer aqui algumas verificações utilizando os operadores primeiro vou ver aqui e botar aqui o meu GitHub.Hector vou pegar aqui o contexto do GitHub e ver quem tá executando esse cara aqui é quem tá executando automação no caso aqui vai ser a minha conta FSV aula aqui a minha conta FSV aula no caso só tenho eu então sou eu que vou estar executando e aí eu vou verificar aqui se o meu ator na quem tá executando essa automação vai ser igual o input que eu coloquei aqui no caso o padrão é valor XPTO, não vai ser então eu vou botar aqui no inputs ponto valor string eu vou fazer essa comparação e aí ele vai mostrar aqui verdadeiro ou falso eu vou inserir aqui também mais um mais uma action que vai fazer aqui a manipulação de operação com number e aí eu vou colocar aqui um run para ele retornar aqui o verdadeiro ou falso caso deixa eu pegar aqui né caso o meu input .numero valor numérico seja sei lá maior que 20 beleza e aqui eu vou criar mais um

**[05:54]** para colocar aqui para operação boolean e aí eu vou executar aqui um comando para retornar para mim opa para retornar aqui para mim só é o valor que eu coloquei aqui no valor booleano só que utilizando o note para ele fazer aqui na verdade o retorno inverso tá aqui aqui inputs.valor boolean. E aí ele vai pegar aqui. Caso seja verdadeiro, ele vai retornar falso. Caso seja falso, ele vai retornar verdadeiro. São algumas operações que a gente tem aqui, que a gente pode utilizar. É claro, não vou mostrar todos aqui. Aqui a ideia é só você ter uma ideia de como utilizar expressão e operador em conjunto para manipular essas informações o ideal é que você depois que os seus workflows pegue aqui as informações e vá manipulando aqui também certo? então vem aqui vou adicionar e eu vou botar aqui adicionando operadores beleza vem aqui no commit beleza deixa eu ver se ele subiu subiu aqui vir aqui em actions agora e agora como eu botei o workflow dispatch eu vou ter que executar ele manualmente aqui no caso eu vou botar 50 vou deixar valor xbto e valor bo boolean. Executo. O que vai acontecer?

**[07:27]** Ele vai disparar aqui. Vai estar aqui, ó. É workflow evento. Vai estar aqui em teste. Certo? E ele vai disparar aqui mostrando os retornos para mim. Deixa ele vir aqui. Ah lá, já foi. Beleza. O que vai acontecer aqui agora? A operação com string vai retornar falso. Por quê? Porque o ator é diferente. Não é o ssv-aula. A operação com número vai retornar verdadeiro. Por quê? Porque aqui no caso, deixa eu voltar aqui. Aqui no caso, o valor que eu coloquei é maior que 20, então ele vai retornar aqui verdadeiro, e aqui no final ele vai retornar aqui para mim o falso, porque eu botei verdadeiro no valor de input, e ele retornou aqui para mim o oposto.

**[08:22]** Se eu executar aqui de novo com outros inputs de dados, ele vai retornar pra mim outros resultados. Então, eu volto aqui no workflow evento, boto aqui, por exemplo, 10, vou botar aqui o nome do ator, que é fsv-aula, e aqui o valor booleano eu vou botar como falso. Executo de novo, veja aqui na minha ação ele sendo disparado, ok ele vai mostrar aqui em teste, beleza, startou aqui, ele está fazendo aqui as configurações iniciais, vai mostrar aqui as operações sendo executadas, de vez em quando eu tenho que fazer um refresh aqui tá porque ele não mostra que em tempo real então aqui ó operação agora deu verdadeiro porque o ator é igual que eu imputei a operação com número ele vai retornar falso porque é menor que 20 e aqui ele vai retornar verdadeiro porque eu coloquei ali falso. Então, como eu disse, aqui são algumas operações que você pode fazer, alguns controles que você pode fazer aqui com o operador junto com as expressões e isso vai te ajudar a criar fluxos de tomada de decisão que a gente vai ver daqui a pouquinho.

---

← [Como usar o schedule](../m08-controle-de-execucao-do-workflow/dp07-m08-a06-como-usar-o-schedule.md) · [Funções](../m08-controle-de-execucao-do-workflow/dp07-m08-a08-funcoes.md) →
