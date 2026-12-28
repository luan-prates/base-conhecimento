---
tipo: aula
curso: "Analista de Dados"
disciplina: "Criando Aplicativos Web com Streamlit"
modulo: "Como customizar seu aplicativo"
aula: 2
titulo: "Layout"
duracao: "07:11"
status: transcrita
conteudo_id: 1961
video_id: "5c73c6e8-e191-4dcb-b7e6-16804bc114c9"
temas: []
---

# Layout

[Analista de Dados](../../00-analista-de-dados.md) › [Criando Aplicativos Web com Streamlit](../da32-criando-aplicativos-web-com-streamlit.md) › [Como customizar seu aplicativo](da32-m02-como-customizar-seu-aplicativo.md)

← [Input Widgets](../m02-como-customizar-seu-aplicativo/da32-m02-a01-input-widgets.md) · [Cacheamento e Multipages](../m02-como-customizar-seu-aplicativo/da32-m02-a03-cacheamento-e-multipages.md) →

Material: <https://drive.google.com/file/d/10ODXxd2ug9uF1WrtrOFGKn7Id0Sdut3Q/view?usp=drive_link>

## Transcrição

**[00:00]** Só na sala a gente vai explorar alguns elementos básicos do Streamlit sobre layout, ou seja, como a gente pode trabalhar com ele para dispor um pouquinho melhor das nossas informações em tela. Eu não encontrei formas tão customizáveis aqui dentro quanto no plotlib, porque eu acho que não é a ideia do Streamlit essa. Ele não quer competir em termos de customização, ele quer te dar código rápido, dashboard rápido para te partir para a ação direto, mas ele tem algumas funcionalidadezinhas que eu acho que são bem legais para a gente poder trabalhar um pouquinho melhor esses dados. Então, a primeira delas é a gente ter a possibilidade de utilizar aqui no canto o que ele chama de sidebar. É uma sidebar que já apareceu em outros projetos, vai aparecer no nosso projeto principal aqui. E para a gente acessar ela é muito fácil. Eu poderia colocar esses elementos que vocês estão vendo aqui, tanto a artista quanto a seleção de álbum e deixar o gráfico aqui nessa parte principal, jogando isso aqui para sidebar.

**[00:50]** Como? Olha que facilidade. Eu venho aqui, no momento onde a gente define o select box, em vez de escrever só ST, eu vou colocar ST.sidebar. Então, ele já entende que esse elemento aqui vai ser instalado na sidebar. Nada mais precisa ser feito, tudo já foi atualizado, já entende tudo certinho e já colocou a nossa seleção ali. Um display aqui, normalmente, mostrando os valores e assim por diante. Então, a sidebar eu acho que é uma das mais fáceis, vamos dizer assim, da gente poder dar uma certa forma de colocar, por exemplo, variáveis de controle num canto e mostrar os nossos gráficos aqui na direita. Só isso, tá? Não tem nada mais além disso, tá feito. Próxima possibilidade que a gente teria, que eu gosto bastante, são as colunas do Street Image. Aqui vamos precisar, vai ter um pouquinho mais de complexidade, mas assim, nada demais.

**[01:37]** Como é que a gente usaria as colunas? O Street Image nos dá as colunas através do st.columns e a gente tem a possibilidade de passar alguns valores aqui dentro para poder ditar como que essas colunas vão ser organizadas. Então, a primeira forma que a gente tem de ditar isso é colocando números. Então, se eu colocar o número 2, ele vai criar para mim duas colunas, duas colunas lado a lado. Como é que eu uso elas? Primeiro, eu preciso pegar essas colunas para mim, colocá-las em algumas variáveis e depois sair utilizando elas no meu código. Então, eu vou colocar aqui col1 e col2, que quem lembra lá do Python Starter, isso aqui, na verdade, ele devolve um iterável de elementos, ele devolve uma tupla que eu estou desempacotando ela com o desempacotamento de tuplas aqui, col1 e col2. E eu posso começar a utilizar o col1 e o col2 da mesma forma como eu utilizei o st aqui em cima.

**[02:27]** Se eu começar a dar col1.algum elemento, ele já vai posicionar esse elemento na nossa lado a lado. Então, eu vou mostrar isso, eu vou desligar, por enquanto, o nosso display aqui, vou deletar ele e eu vou criar dois gráficos. Deixa eu decidir com vocês quais gráficos que eu vou criar. Eu não pensei nisso ainda. Vamos colocar o nosso bar chart na coluna 1. Então, eu coloco aqui bar chart na coluna 1 e eu vou criar também um outro elemento, um line chart. Aqui eu preciso colocar um underline, line chart, e eu vou acessar uma outra coluna que o Streamlit tem, que esse, desculpa, que esse DataFrame tem, que são algumas especificações da música. Então, ele tem alguns atributos aqui que eu sinceramente nem sei o que significam, eu não sei como eles foram mensurados, speechness, acousticness, algumas informações em relação, talvez, à qualidade da música.

**[03:24]** Eu acho que isso aqui é utilizado para alguns modelos de machine learning. Vamos pegar aqui um elemento que é o danceability. Talvez seria uma métrica para como ele acredita que a música é dançável, talvez o ritmo dela seja uma batida em comparação a uma música que é mais lenta, talvez seja alguma coisa disso. Então, vamos colocar aqui um danceability, só que eu vou colocar isso na coluna 2 e olhem o resultado. Vou atualizar o meu gráfico, o display vai sumir e agora eu tenho músicas lá do lado. E ele está colocando que a música Feel Good tem a maior dançabilidade, tem uma batida talvez um pouco mais intensa do que Dirty Harry, que eu gosto de gorilas, eu imagino que pode ser, talvez tenha uma batidinha a mais. Vamos ver outra música aqui, talvez, outra banda, gorilas. Só tenho que ler isso tudo.

**[04:10]** Plastic Beach, as duas em nota alta. Vou pegar um outro cantor, talvez. Vamos ver um Lady Gaga. Lady Gaga, Poker Face e Just Dance. Enfim, acho que a ideia aqui era mais falar sobre layout, pessoal, não sobre música. Então, reparem que a gente já conseguiu colocar essas informações lado a lado e olhem que interessante, o nosso outro elemento que foi aqui embaixo, ele foi colocado não na primeira coluna nem na segunda, mas ele foi colocado da mesma forma como era feito antes, porque como o string processa as coisas de cima para baixo, ele entendeu que eu criei duas colunas em algum momento do tempo, usei ela com o bar, usei ela com o line chart e quando eu voltei a plotar no ST, ele entende que é tudo esticado embaixo do que foi postado aqui em cima, ou seja, aqui.

**[05:00]** Se em algum momento eu vim aqui colocar, por exemplo, um st.sidebar e inserir algum outro elemento, como, por exemplo, um button aqui, vou botar um button test, ele vai inserir embaixo do que já foi plotado e se eu colocasse ele embaixo do st.right, que a gente colocou aqui em cima, ele colocaria aqui embaixo, então é tudo de cima para baixo. Então, eu poderia escrever um código normal, abrir duas colunas, voltar para um texto, depois abrir mais três colunas e assim por diante. Essa é a forma que vocês têm de customizar os gráficos e as informações aqui dentro e só encaixando elas utilizando a anotação de ponto, bem fácil de novo. Então, beleza, vamos seguir aqui. Que outras formas eu tenho de dispor essas colunas? Eu acho que a gente tem mais uma, em especial, que seria, ao invés de passar um número, que ele vai dividir as nossas colunas igualmente, em duas ou em três, a gente poderia passar um iterável e dizer como que a gente quer essa disposição.

**[05:52]** Então, vamos supor que eu queira que esse gráfico aqui ocupe 30% da tela e esse aqui 70% em termos de disposição horizontal. Então, eu viria aqui e colocaria 0.7, que indicaria os 70% ou 0.3, que indicaria 30%. E reparem agora que a gente tem esse gráfico aqui um pouco mais esticado. É isso, tá? Então, em termos de layout, essas são as principais configurações. Vocês podem clicar aqui também, tem outras configurações do Streaming que são interessantes. A parte dos settings, a gente pode, naturalmente, ligar e desligar o Wide Mode, foi aquele que eu CPI lá em cima no Page Config. Ou eu poderia vir aqui e trocar para o tema, tanto para um tema dark, que ele tem ativamente, quanto para um tema light, tá? Então, reparem o tema dark dele também, bem bonito, por padrão. Então, essas seriam as principais ideias dele de layout, tá?

**[06:38]** Próxima aula, a gente vai falar um pouco sobre Caching, como é que funciona a estrutura básica dele sobre Caching, e a gente vai fechar esse módulo falando sobre componentes. Esse curso de Streaming, ele vai estar, como todos os outros da plataforma, em constantes atualizações. A gente vai adicionar novos projetos, novas versões, novas formas de utilizar, componentes novos, técnicas novas, tá? Então, fiquem sempre atentos aí que a coisa vai cada vez melhorar, porque essa biblioteca aqui, eu gosto bastante dela, eu pretendo construir vários projetos a partir disso aqui. Então, até a próxima aula.

---

← [Input Widgets](../m02-como-customizar-seu-aplicativo/da32-m02-a01-input-widgets.md) · [Cacheamento e Multipages](../m02-como-customizar-seu-aplicativo/da32-m02-a03-cacheamento-e-multipages.md) →
