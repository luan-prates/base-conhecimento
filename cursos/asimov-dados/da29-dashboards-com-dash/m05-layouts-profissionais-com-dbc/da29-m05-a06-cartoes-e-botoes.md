---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 6
titulo: "Cartões e Botões"
duracao: "06:59"
status: transcrita
conteudo_id: 1804
video_id: "b4ad96e7-f1bd-4fa2-870e-7fa76897075f"
temas: []
---

# Cartões e Botões

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Componentes de Layout](../m05-layouts-profissionais-com-dbc/da29-m05-a05-componentes-de-layout.md) · [Exercício de planejamento de layout](../m05-layouts-profissionais-com-dbc/da29-m05-a07-exercicio-de-planejamento-de-layout.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu quero apresentar para vocês um outro componente importante, que são os botões. Os botões a gente pode estar criando dentro do Dash Bootstrap Components usando o dbc.button. Então, a gente tem aqui uma série de botõezinhos e tem um conceito importante que eu quero que vocês entendam, que quando a gente utilizou um template padrão de customização aqui, se vocês repararem, a gente tem uma série de botõezinhos que eles mostraram para a gente como diferentes botões ficam dentro dos temas. E aqui embaixo a gente tem escrito Primary, Secondary, Success, Info e todos eles têm o mesmo texto, só que as cores mudam. Isso acontece porque o Bootstrap, ele usa essas palavras reservadas, Primary, Secondary, Success, Info, para ter algumas séries de classes nos seus botões e dependendo do tema que a gente está utilizando, a gente pode colocar esses termos como cores e automaticamente ao trocar para um outro tema, todo o tema de cores é adaptado em função disso.

**[00:59]** Em função dessas strings que a gente passar aqui dentro. Então, ele vai entender o Primary, o Secondary, o Success, justamente como isso. Primário, qual a cor primária do meu template? Ah, esse azul aqui. Qual que é a secundária? Seria essa. Qual que é o tom de verde que eu escolho quando eu quero representar alguma coisa que envolva sucesso ou quando envolva uma informação, ou um aviso, ou um erro, ou um problema, como é o caso desse Danger aqui. Então, essas palavrinhas reservadas, o Dashboard Strap Component se apropriou e utiliza ao representar as cores, que é o que apresenta aqui. Então, a gente tem vários botões que foram criados aqui e a cor é simplesmente trocada e representada dessa forma. E ao fazer desse jeito o meu código, se eu simplesmente trocasse o tema, todas as cores do botão seriam trocadas para corresponder ao novo tema.

**[01:51]** E o mais importante aqui, pessoal, é que eu não quero sair executando muito código com vocês nessa documentação. Eu estou mais passando por cima dela, porque é isso que eu quero que vocês consigam fazer na prática. É olhar para ela, entender quais são os principais parâmetros e o que dá para fazer com cada um delas ao navegar nessa documentação, porque não convém vocês decorarem todos esses componentes aqui. Eu mesmo não conheço eles e quando eu tenho algum novo projeto e tenho alguma coisa na cabeça, eu vejo, venho aqui e vejo quais opções a biblioteca me dá e como usar cada uma delas, que é tudo muito auto-explicativo. Então, nesse caso aqui ele está dando alguns exemplos e variando com cores. Aqui ele está mostrando como que eu uso botões e como que eu combino eles nos meus callbacks.

**[02:37]** Então, toda vez que eu quiser utilizar algum botão com algum callback, eu utilizo o atributo nClicks dele. Toda vez que ele for clicado, esse atributo nClicks vai ser alterado, que corresponde à quantidade de vezes que o botão já foi clicado. E isso eu linko ele utilizando o ID dele aqui em cima. Aqui eu tenho uma outra opção de botões passando um atributo chamado Outline, ou seja, se eu botar o Outline igual a True, o botão fica invertido, é como se ele não ficasse aquela cor principal dele. Eu poderia configurar também o tamanho do botão, usando Size, Large, Medium e Small. Aqui eu tenho um botão formato de bloco, grandão. Isso aqui é feito utilizando uma classe associada a Div, ali em cima, e aqui ele mostra alguns outros exemplos.

**[03:26]** Mas isso vocês conseguem que se virar sozinhos olhando na biblioteca, é isso que eu quero que vocês consigam fazer. Um outro elemento que eu quero apresentar aqui nessa aula seriam os cards. Então, os cards são como se fossem pequenos cartões que a gente pode utilizar para estilizar o nosso projeto, apresentar algum valor de alguma forma, colocar gráficos aqui dentro, criar esses outlines aqui, ou dar algum destaque para alguma informação. E os cards, eles são feitos da seguinte forma. A gente começa utilizando o dbc.card, depois a gente tem alguns outros elementos que podem ir dentro do cartão, mas não são obrigatórios. Então, nesse cartão em específico, ele começou colocando o card image, ou seja, a imagem que vai representar o cartão.

**[04:13]** Se vocês lembrarem e verem, sei lá, em redes sociais, Instagram, Facebook, às vezes vão acontecer esses cartõezinhos, muitas vezes em algumas comunidades no Facebook... Comunidades não, desculpa, é grupos no Facebook, talvez tenham essa disposição de cards, como a imagem aqui, um título e grupo, e o texto aqui embaixo, um botãozinho. Então, ele representou dessa forma, ele simplesmente passou um dbc.image e embaixo ele passou um dbc.cardbody, que seria esse corpo do meu cartão, e embaixo ainda colocou um botão. Então, reparem que dentro de um card eu poderia passar qualquer outra coisa, poderia passar formulário, poderia passar Dashboard Strap Components, poderia até voltar nos componentes anteriores do curso e colocar o que eu quiser aqui dentro. Isso aqui é bem versátil, eu posso inserir o que eu quiser, fazer qualquer formatação.

**[05:01]** E o mais interessante aqui é vocês notarem que algumas dessas palavras reservadas se comportam de maneira diferente e fitam bem com cartões, mas não é necessário. Eu mesmo, às vezes, uso colocando gráficos aqui dentro direto e me aproveito do fato dos cartõezinhos terem essas linhas aqui em volta. Uma outra opção de cartão seria ele sem nada. Vocês podem estar passando, por exemplo, um título, um subtítulo, um texto, e ele fez isso aqui usando simplesmente tags HTML, mas também é possível fazer utilizando um cabeçalhozinho para o nosso projeto. Posso colocar um cabeçalho aqui, um título. Então, aqui ele tem um cardreader, cardbody. Então, esses são os principais. Cardheader aqui, body e o footer são importantes.

**[05:50]** O image, caso vocês queiram, mas sempre que quiserem explorar mais o universo dos cartões, venham aqui na documentação, que vai ter bastante especificação sobre como montar cada um desses cartões aqui. E aqui embaixo, de todas essas documentações, o Dash Bootstrap Components, vocês vão ter um conjunto de atributos que cada um desses elementos tem, que vocês podem editar. Então, tem bastante coisa aqui. Eu não conheço nem metade, para ser sincero. Eu já fui aprendendo muitas delas ao programar. E a última que eu achei interessante aqui também seria a cor do cartão. Dá para colocar a cor do cartão para fechar com a cor do tema. Então, aqui ele simplesmente colocou um dbc.card e ainda passou color.go.primary, que nem a gente tinha feito no Burnham.

**[06:37]** Ok? Então, é isso. O mais importante daqui é vocês entenderem como a documentação está disposta e como se acharem dentro dela, porque ao entender como isso é feito e tentarem fazer por aí, olhar a documentação, vocês vão conseguir entender bem, conseguir usar qualquer um desses elementos e ir além do que tem de exemplo na própria documentação.

---

← [Componentes de Layout](../m05-layouts-profissionais-com-dbc/da29-m05-a05-componentes-de-layout.md) · [Exercício de planejamento de layout](../m05-layouts-profissionais-com-dbc/da29-m05-a07-exercicio-de-planejamento-de-layout.md) →
