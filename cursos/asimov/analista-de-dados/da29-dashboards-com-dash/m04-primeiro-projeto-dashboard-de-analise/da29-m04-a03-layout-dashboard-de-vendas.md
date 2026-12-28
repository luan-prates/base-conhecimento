---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Primeiro projeto – Dashboard de análise de vendas em supermercados"
aula: 3
titulo: "Layout – Dashboard de vendas"
duracao: "08:13"
status: transcrita
conteudo_id: 1828
video_id: "ff3d999c-decc-4e50-9184-c3606a94427d"
temas: []
---

# Layout – Dashboard de vendas

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Primeiro projeto – Dashboard de análise de vendas em supermercados](da29-m04-primeiro-projeto-dashboard-de-analise.md)

← [Ingestão de dados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a02-ingestao-de-dados.md) · [Callbacks – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a04-callbacks-dashboard-de-vendas.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Agora que a gente já trabalhou um pouco na ingestão de dados, fizemos um pré-processamento, que nesse caso quase não teve, o conjunto de dados era bem simples, é hora de trabalhar no layout. Então, no layout, eu quero só dar uma revisadinha com vocês no HTML Components, no Dash Core Components. Eu deixei aberto aqui a documentação da biblioteca. E só para recapitular qual é a diferença entre o Dash Core Components, que aqui no nosso projeto leva o nome de DCC, e o HTML Components, que aqui leva o nome de HTML. Os Dash Core Components vão ser todo um conjunto de ferramentas que vai permitir que a gente interaja com o nosso dado. Tem ali vários seletores, é como se fosse um grande formulário. Então, eu posso utilizar componentes aqui onde eu faço seleção em dados.

**[00:45]** Isso aqui se chama um drop-down menu. Eu poderia ter um drop-down menu múltiplo, como esse. Tem um sliderzinho aqui. Tudo isso aqui eu posso colocar no meu dashboard, puxando essas informações e interagindo com os meus dados. Então, entendam isso como sendo elementos, componentes, que são os nomes, para a gente interagir com o nosso conjunto de dados. O HTML Components, ele deriva do HTML. Como eu disse, não era necessário que vocês tivessem feito um curso, entendessem HTML, para poder fazer esse curso aqui. Tudo que a gente vai fazer não usa HTML. Mas os nomes das possibilidades que a gente tem nesse componente de HTML aqui são derivados do HTML. Então, até daqui a pouco é um pouco interessante você só darem uma revisadinha num artigo que a gente deixou de revisão de HTML, só para vocês entenderem o que são essas tags, o que cada uma delas faz.

**[01:38]** Mas vocês vão perceber que é muito simples. Na maioria das vezes, eu acabo utilizando as mesmas. E o que é isso aqui? Os componentes de HTML são todos elementos que vão nos ajudar a estilizar, colocar nomes, textos, colocar coisas de layout mesmo no nosso projeto. Então, as principais que a gente vai acabar utilizando são a div, aqui embaixo. Quero que vocês entendam a div como sendo uma caixa. HTML.div, a gente vai colocar nossos componentes, as coisas tudo dentro de caixinhas. Então, a div é muito importante. Os h's, h1, h2, h3, h4, isso aqui é heading. Então, ele vai de 1 a 6, h1 até h6. E é basicamente como se fosse um título. Quanto menor esse número, maior fica o tamanho. Então, vocês vão perceber que eu vou utilizar ali às vezes h3, h5, h4.

**[02:26]** Os tamanhos vão diminuindo em função de quanto eu vou aumentando esse número. São pequenos títulos. E por último aqui, eu costumo utilizar bastante o p. O p é como se fosse um parágrafo. Eu posso colocar texto aqui dentro. Esses componentes aqui, caso vocês queiram brincar mais com eles, vocês podem vir na própria documentação do Dash, colocar dash-html-components ou dash-core-components e ver tudo que a biblioteca tem. Tem muita possibilidade aqui. Nesse projeto em específico, eu vou utilizar um checklist, que é isso aqui. Vai permitir que a gente faça a seleção do nosso conjunto de dados. Ou seja, esse elemento que está aqui é um checklist. E um radio-item, que é um elemento que, diferente do checklist, se vocês repararem aqui, a gente pode selecionar múltiplos ao mesmo tempo.

**[03:13]** Eu posso ter múltiplas seleções, posso ter todas as cidades. No radio, eu só posso ter um de cada vez. Ele tira o que ele estava utilizando anteriormente e coloca no novo. E o radio está aqui embaixo. É o radio-items. Então, são os componentes que eu vou utilizar nesse projeto e do html-components são todos esses que eu te mostrei. O div, o h1 e o p. Então, voltando para o nosso componente principal aqui, para o nosso layout. Vamos lá. Eu vou começar utilizando o html-h5 e eu vou colocar um título. Na verdade, eu quero só replicar esse meu cidades aqui para permitir que a pessoa escolha isso. Então, eu vou colocar cidades. Ele não vai ter nada. Então, isso aqui, se eu salvar, o nosso projeto já vai ter um textinho cidades aqui.

**[03:59]** Eu vou fechar isso aqui para não confundir vocês. E lembrem, esse projeto da esquerda aqui é o projeto objetivo e esse projeto aqui é o que a gente está replicando. E o que eu quero fazer agora? Eu quero colocar um checklist. Então, para isso, eu vou utilizar o dash-core-components. Vamos passar aqui um checklist e ele pede duas coisas. Primeiro, ele vai pedir para a gente uma lista de todas as opções que ele quer. E por último, ele vai dizer quais que já estão marcadas. A gente tem que dizer dentro das que a gente passou quais nascem marcadas. São as duas coisas principais. Como aqui a gente está fazendo um tratamento em cima de cidades, eu quero que ele me diga que as opções são as cidades que eu tenho. Então, eu vou pegar o espacinho aqui em cima só para a gente testar o que iria aqui.

**[04:46]** Então, se eu colocar City, eu tenho várias opções. Eu tenho mil entradas nesse DataFrame. Só que de repetidas, eu poderia utilizar, por exemplo, o ValueCounts do Python, do Pandas, aliás. Ele vai contar para cada uma dessas cidades quantas ocorrências eles têm. E reparem que o índice resultante aqui é único. Ou seja, eu vou ter uma ocorrência para Yangon, e uma para a cidade aqui, Neu Piton. Nem sei se existe na cidade, sendo sincero. Se eu pegar o índice disso, eu tenho aqui diretamente os três valores. E eu posso utilizar isso aqui, que é essa lista de valores aqui, colocando direto aqui o meu checklist. Então, eu vou salvar. Vamos ver se já funciona. Ele já aceitou. Ele permitiu aqueles valores.

**[05:34]** Ele nasceu sem nenhum marcado. Então, eu vou fazer o seguinte. Agora, na hora de dizer para ele quais que eu quero que estejam marcados, eu vou replicar isso aqui. Ele vai dizer que todos esses aqui são os que existem, e todos esses aqui, que são os mesmos dos de cima, já nascem marcados. E, por fim, eu vou colocar um nome nesse meu componente para poder acessar ele no futuro através dos callbacks. Então, aqui eu vou colocar CheckCity. Esse é o nome desse meu componente. Beleza? Próximo componente importante. Aqui eu vou colocar outro H5. Eu vou colocar qual que é a variável de análise, ou seja, o que eu estou vendo. E aí, após isso, eu vou replicar aqui o Dash Core Components, mas dessa vez eu vou utilizar o Dash Radio Items, que é esse elementinho com radio que a gente pode ir marcando.

**[06:24]** E eu vou colocar na mão aqui que eu quero um Gross Income. Eu quero a coluna correspondente ao faturamento e o do Rating. Eu vou tirar esse elemento aqui de cima. Eu só usei como referência para poder colocar os valores aqui, mas ele não faz parte do meu código. E eu vou dizer que eu quero que, por padrão, ele já venha marcado Gross Income. E, por fim, eu vou colocar um ID que eu vou chamar de Main Variable. Ok? Eu vou salvar, voltar no meu projeto, e a gente já tem isso aqui tudo feito. Eu já tenho tanto as seleções quanto as cidades. E aí, por fim, eu vou criar agora três componentes do Dash Core Components de Graph. O Graph é um componente que ele espera alguma figure dentro. Então, a gente precisa criar essas figures completamente e encaixar dentro do Dash utilizando o Dash Core Components.graph.

**[07:15]** Então, aqui, eu não vou colocar nenhum gráfico aqui dentro. Ele vai nascer zerado. Eu vou só dar um ID para isso para que depois eu consiga preencher através do meu próprio callback. Então, eu vou colocar um FigCity, que aqui eu vou criar um gráfico e ele me dá uma análise por cidade. Eu quero um gráfico, também, por tipo de pagamento que as pessoas estão utilizando. E, por fim, eu vou querer um Income Per Product Fee. Então, é isso. Ao salvar e atualizar, reparem que a gente tem agora três gráficos. Eles estão vazios. Depois a gente vai preencher, estilizar, dar uma ajustadinha no layout deles. Mas, em tese, o layout do nosso projeto está pronto. Eu fiz de uma forma simples. O resultado, como vocês podem ver, é simples.

**[08:01]** Já está encaixado aqui. Agora, a gente só precisa dar vida para esse projeto. Eu preciso que ele entenda, quando eu trocar esses elementos aqui, marcar de um lugar para o outro, ele preenche as informações da forma como deveria ser.

---

← [Ingestão de dados](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a02-ingestao-de-dados.md) · [Callbacks – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a04-callbacks-dashboard-de-vendas.md) →
