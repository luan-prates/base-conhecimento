---
tipo: aula
curso: "Analista de Dados"
disciplina: "Dashboards com Dash"
modulo: "Layouts profissionais com DBC"
aula: 1
titulo: "Que nível de projetos atingiremos?"
duracao: "05:56"
status: transcrita
conteudo_id: 1814
video_id: "ae89b9a6-b5cf-4522-819b-3b729c024c0c"
temas: []
---

# Que nível de projetos atingiremos?

[Analista de Dados](../../00-analista-de-dados.md) › [Dashboards com Dash](../da29-dashboards-com-dash.md) › [Layouts profissionais com DBC](da29-m05-layouts-profissionais-com-dbc.md)

← [Callbacks – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a04-callbacks-dashboard-de-vendas.md) · [Revisão de HTML](../m05-layouts-profissionais-com-dbc/da29-m05-a02-revisao-de-html.md) →

Material: <https://drive.google.com/file/d/1H3sGGjNUM-ASXB7fCuibI9gUohxcEA54/view?usp=sharing>

## Transcrição

**[00:00]** Fala, pessoal. Sejam bem-vindos ao modo de estilização e customização dos nossos projetos. Então, até agora, a gente estudou como criar gráficos utilizando Plotly e como pegar todos esses gráficos aqui e mais algumas coisinhas e criar dashboards usando Dash. Então, vocês já estudaram aqui layouts, a gente até criou um dashboard no módulo passado, entendemos bem os callbacks, como dar vida a essas coisas e fazer a coisa funcionar. Só que a gente não estudou muito bem ainda a estilização. Os projetos estão um pouco feios, estão um pouco travados. Esse projeto aqui foi o que a gente desenvolveu no último módulo. É um projeto que, de certa forma, usava um pouco de todos os conceitos. A gente inputou dados, a gente criou o layout de certa forma, a gente conseguiu dar vida a isso usando callbacks. Ele funciona, ele faz o que ele tem que fazer, a gente consegue fazer cortes nos dados.

**[00:46]** Só que ele não está muito bonito e até agora a gente não discutiu muito bem. Pô, como é que eu faço botar esse gráfico aqui em cima? Como é que eu faria botar esse outro gráfico aqui? Se eu quiser fazer com que esse cara se adapte melhor à tela. É isso que a gente vai estudar nesse módulo. E eu quero ensinar vocês a como utilizar uma biblioteca que eu gosto muito, chamada Dash Bootstrap Components, para, ao invés de fazer projetos como esse, a gente ser capaz de criar facilmente projetos com essa cara. Então, reparem como esse projeto aqui é melhor. Os gráficos estão dispostos de forma muito melhor. Esse é um projeto que é responsivo à tela. Então, eu poderia arrastar a minha tela aqui. Reparem que os gráficos vão diminuindo e a proporção de tamanho desse gráfico aqui do canto fica melhor. E essa biblioteca, vocês vão perceber que ela também se adapta a celulares muito facilmente.

**[01:33]** Então, dependendo do que acontecer, eu posso redimensionar a minha tela e daqui a pouco chega num certo ponto que os meus gráficos, eles se reordenam para ficar perfeitamente fitados dentro de uma tela pequena como a do celular. E tudo isso é possível porque essa biblioteca aqui, que é o Dash Bootstrap Components, que eu vou ensinar para vocês, ele foi derivado de um projeto muito maior, muito mais importante, chamado Bootstrap, que é isso aqui. Então, eu não sei se vocês já tiveram contato com outras linguagens de programação, HTML, CSS, JavaScript, mas o Bootstrap é um framework feito para desenvolvimento front-end na internet. Ele é muito maior do que o Python, foi feito usando JavaScript, HTML e CSS em 2011 por uma equipe do Twitter e eles padronizaram a forma como projetos web eram feitos dentro do Twitter e depois disponibilizaram isso para o mundo através dessa biblioteca aqui.

**[02:26]** E esse projeto aqui, ele é um grande arquivo do JavaScript, CSS, que tem uma série de coisas que, na hora da gente programar em HTML, outros projetos, as coisas ficam muito mais fáceis. Ele é responsivo e vocês podem ver aqui na própria biblioteca de temas deles, olha quanto projeto legal foi feito usando o Bootstrap, como eles ficam bonitos e, de certa forma, se vocês repararem, esse nosso projetinho aqui, ele se assemelha mais a isso do que esse nosso outro projeto aqui. E o Dash Bootstrap Components é uma das bibliotecas dentro do ecossistema do Dash que eu acho tão legais que fazem com que o Dash saia do primeiro escopo que ele tinha de só criar dashboards. Então, nessa biblioteca aqui, a gente vai ser capaz de customizar o nosso gráfico facilmente usando alguns temas pré-definidos.

**[03:13]** E eu acho, seriamente, que na parte de desenvolvimento de aplicações visuais no Python ou mesmo em outros lugares, eu acho que não compensa muito vocês ficarem perdendo muito tempo com estilização, porque tornar um projeto bonito é uma tarefa muito difícil, exige muita experiência, saber escolher uma paleta de cores que seja agradável aos olhos. Vocês vão precisar estudar e muita referência, perder muito tempo com isso. E, às vezes, eu acho que quando o programador começa a querer fazer tarefas mais visuais e foge um pouco do escopo do back-end da programação, ele acaba se confundindo. Então, eu acho que, para alguns projetos, faz muito mais sentido a gente pegar aplicações como essas, seguir alguns temas como esses, não perder tanto tempo querendo reinventar a roda do ponto de vista do design.

**[03:59]** Tem muita gente que faz design muito melhor do que nós, para a gente focar no que realmente importa no projeto, que é a sua funcionalidade, que é o que ele realmente entrega para o usuário final. E essa biblioteca aqui é uma mão na roda, porque ela vai facilitar muito a forma como os layouts são construídos nos projetos e como os componentes ficam bonitos aqui dentro. E vocês vão perceber que, dentro da biblioteca, também vão existir agora uma série de outros componentes para a gente poder utilizar. Então, eu tenho aqui, por exemplo, vou dar um exemplo simples, um card, eu poderia, com poucas linhas de código, essas linhas daqui reproduzem um cartão como esse, super bonitinho, posso colocar uma imagem aqui, um título, algum texto, um botão, poderia dispor de outras formas. Tem uma aula aqui que eu vou dar, que é muito importante, sobre layout, como vocês fazem para o projeto de vocês ter a cara e a disposição que vocês quiseram.

**[04:47]** Então, eu, por exemplo, aqui, não pode parecer, mas eu fiz um elemento todo usando esse layout, tem uma grande coluna aqui que preenche esse cartão, tem uma outra grande coluna aqui, eu quebrei essa segunda coluna aqui em outras três linhas, na primeira eu coloquei três colunas, e aqui eu deixei uma coluna em uma coluna, por isso que ele tem essa cara, foi muito fácil de fazer desse jeito. E tem uma série de outros componentes, por exemplo, eu tenho aqui o modal, que ele é um componente que eu posso clicar no botão, ele abre uma telinha para mim, aqui poderia ter outras coisas, eu poderia utilizar um drop-down menu diferente aqui do próprio Dash Bootstrap Components, ele é muito bonito, é diferente do Dash Core Components que a gente vem estudando até agora. Todos esses aqui eu vou dar uma passadinha com calma com vocês, mas fiquem à vontade para dar uma olhada na documentação, ela é bem auto-explicativa.

**[05:33]** Eu não vou entrar em detalhe em todos, eu vou entrar nos principais, vou garantir que vocês entendam os principais e que vocês saibam procurar quando quiserem utilizar alguma outra ferramenta. Mas essa biblioteca aqui, eu acho que vai ser uma grande virada de chave, do ponto de vista da cara qual os dashboards e as aplicações de vocês vão ter a partir de agora. Então, vamos lá.

---

← [Callbacks – Dashboard de vendas](../m04-primeiro-projeto-dashboard-de-analise/da29-m04-a04-callbacks-dashboard-de-vendas.md) · [Revisão de HTML](../m05-layouts-profissionais-com-dbc/da29-m05-a02-revisao-de-html.md) →
