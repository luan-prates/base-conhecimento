---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 8
titulo: "Projeto – Aprimorando o projeto do supermercado"
duracao: "04:53"
status: transcrita
conteudo_id: 1794
video_id: "114aff21-6818-491d-b8d3-0f5cf9d4ce03"
temas: []
---

# Projeto – Aprimorando o projeto do supermercado

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Exercício de planejamento de layout](../m05-layouts-profissionais-com-dbc/da29-m05-a07-exercicio-de-planejamento-de-layout.md) · [Projeto – Estilização do menu lateral](../m05-layouts-profissionais-com-dbc/da29-m05-a09-projeto-estilizacao-do-menu-lateral.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Fala, galera. E agora, para fechar com chave de ouro esse módulo de estilização, eu quero pegar o projeto, aquele projeto feio que a gente fez lá na última sessão, que está aqui. É essa cara aqui, que vocês já conhecem. E eu quero, utilizando o Dash Bootstrap Components, dar uma reformulada nele e enriquecer ele a ponto de ele ficar com essa cara. É um projetinho mais profissional. Então, a gente vai usar aí colunas, componentes, vamos usar alguns cartões, vamos usar algumas outras coisinhas, vamos colocar alguns elementinhos a mais nele. E eu quero que a gente consiga transformar e manipular o layout dele para que ele tenha essa cara, para que vocês peguem um pouco da prática de como misturar tudo isso até agora. E aí, para poder fazer isso, eu vou utilizar um último componente, uma última biblioteca, que eu descobri bem recentemente, inclusive foi até entre a preparação das últimas duas aulas, que eu acho que faz sentido a gente colocar aqui, que é esse Dash Bootstrap Team Explorer.

**[00:55]** Então, é um site criado pelos desenvolvedores do Dash Bootstrap Components. Não é nada ligado aos desenvolvedores oficiais da biblioteca, mas é um pequeno módulo que eles criaram para que a gente consiga utilizar os temas que a gente estava utilizando lá. A parte da construção do Bootstrap, seriam aqueles temas que a gente instala dentro do app. Eles acharam uma forma de a gente colocar os temas com cores também nas imagens. Então, reparem que eu estou usando um tema aqui, chamado Mint, e automaticamente todas as cores dos meus gráficos foram trocadas para bater com esse tema. E aí, para isso, a gente usa essa biblioteca aqui. É uma biblioteca bem legal, inclusive tem uns projetos aqui da plataforma que eu construo um dashboard que consome dados da API do Facebook, onde eu uso essa biblioteca aqui e clico no canto, eu consigo selecionar e trocar o tema em tempo real da minha aplicação, e ele também faz uso desse trocador de temas de gráficos aqui.

**[01:58]** Então, para isso, eu vou focar nessa aula, nessa parte específica, se vocês querem acessar esse site, digitem Dash Bootstrap Team Explorer no Google, e a gente vai focar nisso aqui, que é Apply Bootstrap Teams to Figures. A gente vai clicar aqui e ele explica como se dá para a gente poder fazer a troca em tempo real das nossas figures, do tema das nossas figures, para que ele bata com o tema que eu escolhi. Então, ele tem aqui, por exemplo, o Mint, o Pulse, o Flatly, que são todos aqueles teminhas que estavam naquele Bootstrap Teams que a gente viu nas últimas aulas. E aí, para isso, é bem simples, a gente só instala a biblioteca, puxa essa biblioteca aqui, esse componente Load Figure Templates, a gente vai colocar numa lista o template que a gente quer, vai chamar essa função, Load Figure Templates, posso colocar um ou vários, e depois, na hora de instanciar minha figura, eu venho aqui, crio a figura, e na hora do template, eu passo uma variável, uma string contendo esse template.

**[03:00]** Essa é a lógica, eu vou mostrar na prática como fazer isso. Então, eu vou começar esse projeto aqui dentro do código que a gente terminou no módulo anterior, que foi esse pequeno projeto que a gente fez com essa cara aqui. Vamos só recapitular ele. Então, se vocês lembrarem, a gente criou o nosso layout bem simples, onde eu simplesmente fui colocando os componentes e dando IDs para eles. Então, eu tenho aqui um H5, um checklist, que seriam esses dois elementos aqui. Esse aqui é o H5, esse aqui é o meu checklist. Aí, eu volto aqui para um outro H5 contendo variável de análise, um radio items e depois três gráficos. Então, é esse o layout que a gente viu aqui. Embaixo, eu coloquei o callback, que trata tudo isso.

**[03:45]** Lembra que fazia algumas operações um pouquinho complexas aqui com o groupby, para que a gente conseguisse encaixar no plot da forma como eu gostaria. E aí, eu fiz com que esses gráficos fossem atualizados toda vez que houvesse alguma troca de valores em algum desses componentes aqui em cima. Então, a intenção aqui é a gente reorganizar, colocar os valores dessa forma. Ou seja, percebam que a gente tem componentes aqui em cima que eu quero passar eles para a esquerda. Talvez vocês já vão pensando aí. Bom, talvez eu tenha que colocar em uma coluna. São duas colunas aqui. E eu vou criar alguns gráficos a mais. Tem um gráfico aqui de barras contendo vendas ou rating em função da data do ano. Esse meu gráfico aqui embaixo, ele ocupa um tamanho bem grande. E tem alguns gráficos maiores que eu coloquei aqui para analisar informações de gênero e das cidades especificamente.

**[04:36]** Deixa eu ver se é isso. Aqui, eu tenho as cidades. Aqui, eu teria que colocar o gênero. E aqui, eu teria que colocar esse dado aqui. Então, são esses dois gráficos a mais, mas dispostos de uma outra forma. Essa é a ideia. E eu vou simplesmente reorganizando o nosso código para que a gente tenha essa cara final.

---

← [Exercício de planejamento de layout](../m05-layouts-profissionais-com-dbc/da29-m05-a07-exercicio-de-planejamento-de-layout.md) · [Projeto – Estilização do menu lateral](../m05-layouts-profissionais-com-dbc/da29-m05-a09-projeto-estilizacao-do-menu-lateral.md) →
