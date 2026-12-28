---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Aplicativos Web com Streamlit"
modulo: "Introdução ao Streamlit"
aula: 1
titulo: "Introdução ao Streamlit"
duracao: "05:28"
status: transcrita
conteudo_id: 1965
video_id: "8b54d0fe-1c17-43ba-8fc2-fa8f8c9f274e"
temas: []
---

# Introdução ao Streamlit

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Aplicativos Web com Streamlit](../da32-criando-aplicativos-web-com-streamlit.md) › [Introdução ao Streamlit](da32-m01-introducao-ao-streamlit.md)

[Rodando o primeiro Dashboard](../m01-introducao-ao-streamlit/da32-m01-a02-rodando-o-primeiro-dashboard.md) →

Material: <https://drive.google.com/file/d/10ODXxd2ug9uF1WrtrOFGKn7Id0Sdut3Q/view?usp=drive_link>

## Transcrição

**[00:00]** Fala, pessoal. Sejam todos bem-vindos ao mais novo curso aqui da Asimov Academy, da biblioteca Streamlit. Eu vou ensinar vocês a como utilizar essa biblioteca, que é muito poderosa, que eu fiquei muito feliz quando eu comecei a utilizar ela. E ela vai nos dar uma alternativa muito mais simples do que o Plotly, para poder construir aplicativos web e dashboards para os nossos dados. Então, eu já vou começar esse curso mostrando para vocês a página principal da biblioteca, mostrando alguns projetos que vocês vão poder desenvolver com ela, fazendo algumas comparações das principais diferenças entre o Streamlit e o Plotly, que vinha até então sendo utilizado como nossa principal biblioteca de construção de aplicativos web e dashboards. E o Streamlit chega para dar uma via mais rápida do que o Plotly.

**[00:45]** Eu vou discutir com vocês ao longo desse vídeo aqui. Então, o Streamlit é uma biblioteca que ganhou muita notoriedade nos últimos dois anos, cresceu bastante em termos de popularidade e os desenvolvedores dela colocam ela como a maneira mais rápida para construir e compartilhar apps de aplicativos de dados. Desculpa, apps de dados. O que eles querem dizer com isso? Na verdade, seriam dashboards. Dashboard nada mais é do que uma aplicação onde a gente tem um painel interativo para poder interagir, visualizar, brincar, explorar nossos conjuntos de dados, seja eles qual tipo forem. E o Streamlit é uma alternativa que esse videozinho aqui descreve muito bem o quão simples ele é. Vocês vão ver, para quem já veio aí dos cursos de Plotly, reparem que com poucas linhas de código, e isso eu vou discutir com vocês nas próximas aulas, vocês vão ver na prática, vão começar a codar com o Streamlit, vão ver que, na verdade, os códigos saem nessa velocidade aqui.

**[01:40]** A gente começa a colocar poucas linhas de código, já monta os nossos próprios dashboards, às vezes, com dez linhas de código, já tem gráfico, já tem texto, é tudo muito fluido, tudo muito rápido aqui dentro. E para mostrar isso na prática, eu vou fechar essa aba aqui e eu deixei aberto alguns projetos da própria comunidade do Streamlit, mostrando coisas que a gente pode fazer com a biblioteca, todos os aplicativos que foram feitos com o Streamlit. Esse aplicativo aqui, ele é uma espécie de galeria de tipos de projetos que a gente pode estar construindo com o Streamlit. Tem uma série de elementos diferentes que a gente pode colocar nos nossos códigos. Eu tenho esse segundo aqui, que seria uma espécie de um analisador de séries temporais, onde eu posso colocar controladores, da mesma forma como eu também tinha lá no Dash, só que utilizando os gráficos do Streamlit, e ele tem praticamente, eu vou dizer aí, grande parte das funcionalidades que o Plotly tem a um custo muito menor.

**[02:35]** Então, inclusive, está até colocado o código, é possível mesclar aí texto com controladores, com gráficos, com código. Esse outro aqui também, ele é um analisador de popularidades de bibliotecas geradoras de site. Então, ele fez um scrape nas principais bibliotecas geradoras de sites do GitHub, mostrou que, em termos de popularidade, a gente pode até tirar alguns desses filtros aqui, o gráfico, ele responde. A gente tem acesso aqui no canto a um sidebar, vocês vão ver quão fácil é configurar isso nas próximas aulas, misturado aqui com gráficos. Eu tenho outro aqui que ele também tem uma disposição de dados, a gente pode ver aqui que isso aqui é um data frame, e a forma como os data frames são colocados aqui dentro é muito simples. Então, eu tenho esse projeto aqui, onde eu consigo mostrar, por exemplo, um mapa, e da mesma forma como a gente também tinha lá no Plotly.

**[03:27]** Esse outro aqui, por exemplo, é um prompt que foi construído integrado com a API do ChatGPT e permite que a gente teste, mande algumas operações matemáticas para ele aqui. Vamos ver, por exemplo, um v5. Ele já vai executar a operação e devolver para a gente. Claro que a gente poderia colocar algumas operações um pouco mais complexas aqui. Esse outro aqui é o PrettyMap, ele pega algumas cidades do mundo, como, por exemplo, aqui é Barcelona, em Espanha, e cria um mapa com uma representação diferente aqui, mas mais bonitinha, vamos dizer assim. Então, todos são projetos que a gente poderia estar construindo dentro do Streamlit, só que a dúvida que fica é qual a diferença entre esses projetos que a gente está vendo aqui, que eu estou fazendo uma grande propaganda dizendo que eles são muito mais fáceis do que o Dash, em relação aos projetos de Dash?

**[04:12]** É que nos projetos de Dash, por mais que a gente tivesse muito mais código a ser desenvolvido para poder encaixar todos os componentes, eu até então percebi uma customização praticamente infinita, e esse projeto que eu tenho aqui em tela, que é o Stocks Monitor, ele representa muito bem isso. Repara que a gente desenvolveu ele aqui nas imóveis, a gente colocou elementos na tela da forma como a gente bem entendeu. A gente colocou cards aqui num canto, colocamos um gráfico aqui no canto, colocamos texto aqui em cima, mesclado com esse texto, eu consigo, de repente, aproximar esse número desse texto aqui de cima, posso colocar um controlador desse jeito aqui, posso colocar aqui no canto, em duas colunas, colocado aqui na nossa última posição um seletor para a gente poder fazer uma alteração no nosso gráfico aqui embaixo. Posso ver a minha carteira dispusa aqui em cima, reparem que a gente tem aqui como se fosse uma sidebar, só que posicionada de uma maneira diferente.

**[05:05]** Então o Plotly vai nos dar customização, eu diria que praticamente infinita, é um custo alto em termos de desenvolvimento de código, enquanto que o Streamlit vai nos dar facilidade para poder implementar códigos da forma mais fácil possível e desenvolver os nossos aplicativos web. Então espero que vocês estejam animados, da mesma forma como eu estou. Próxima aula já vai começar pegando mão na massa e desenvolvendo alguns projetos.

---

[Rodando o primeiro Dashboard](../m01-introducao-ao-streamlit/da32-m01-a02-rodando-o-primeiro-dashboard.md) →
