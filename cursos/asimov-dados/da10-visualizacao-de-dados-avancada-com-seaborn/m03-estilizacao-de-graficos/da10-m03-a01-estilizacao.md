---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados Avançada com Seaborn"
modulo: "Estilização de gráficos"
aula: 1
titulo: "Estilização"
duracao: "05:14"
status: transcrita
conteudo_id: 1950
video_id: "f1cfb9d7-383d-484e-9f7a-853d82c4f53c"
temas: []
---

# Estilização

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados Avançada com Seaborn](../da10-visualizacao-de-dados-avancada-com-seaborn.md) › [Estilização de gráficos](da10-m03-estilizacao-de-graficos.md)

← [Plots Matriciais](../m02-criacao-de-graficos-avancada/da10-m02-a05-plots-matriciais.md) · [Teste final – Visualização de Dados com Seaborn](../m03-estilizacao-de-graficos/da10-m03-a02-teste-final-visualizacao-de-dados-com-seaborn.md) →

Material: <https://drive.google.com/file/d/1RRktsnmxujuodbMug2YUeAC9I-NSjFw-/view?usp=drive_link>

## Transcrição

**[00:00]** Bem-vindos à nossa última aula do curso. Nessa aula eu vou falar sobre a estilização dos nossos gráficos. Então, até aqui a gente já viu como criar gráficos do tipo de distribuição, gráficos categóricos, gráficos de regressão, gráficos matriciais. E aqui agora eu queria dar apenas umas dicas que o Seaborn nos dá para estilizar um pouco isso. A principal função de estilização que ele possui é o Seaborn.setStyle. Eu vou passar para vocês alguns dos exemplos que ele tem, como é que ficam os nossos gráficos, que diferenças ele tem. Então, por padrão, eu vim aqui e coloquei o setStyle white. Em geral varia, de acordo com a instalação de vocês, qual que é o padrão dele. Eu acredito que o meu aqui estava white. E o gráfico fica com essa cara aqui, parecido com o que a gente já tinha. No caso aqui eu estou criando um gráfico do tipo countPlot, o nosso primeiro dado que a gente utilizou nessa sessão, que é o dado de gorjetas.

**[00:51]** Eu peguei a coluna sex, plotei aqui. E reparem que a gente tem um gráfico com fundo branco e a gente não tem nenhuma marcação aqui nos nossos ticks. O próximo exemplo que eu utilizei é o Seaborn.setStyle ticks. Então aqui, por mais que pareça bastante, eu troquei a paleta de cores. A paleta de cores não faz parte da estilização. Essa estilização é aplicável apenas ao nosso eixo. Então aqui reparem que ele tem uma marcação aqui, aqui, aqui e aqui embaixo também. Então essa marcação aqui foi feita por esse estilo ticks. Uma outra opção que a gente tem é o dark grid. Então reparem que o nosso dark grid é só um pouquinho mais escuro, não tem nada de dark aqui. Há um tempo atrás o Seaborn tinha uma versão escura que ficava preto, mas eu não encontrei ela, pelo menos nessa versão que eu estou utilizando aqui.

**[01:38]** E a gente também tem a opção dark, que ele simplesmente tira esse grid que a gente está vendo aqui, essas linhas brancas, e deixa vazio, sem nada. É uma outra opção também. E aqui por último a gente teria um white grid, que ele deixa um fundo branco e coloca linhas horizontais no nosso eixo. Então essas seriam as primeiras funções que a gente teria para a estilização. Outras funções, eu recomendo a gente sempre estar utilizando, caso a gente queira fazer algumas coisas mais complexas no Seaborn, a gente vem aqui e criar uma figura e um eixo com o plt.subplots, passar esse eixo que a gente criou como parâmetro do nosso plot. Então reparem que aqui ele foi feito. E eu posso fazer todas as customizações que a gente já viu na sessão de Matplotlib aqui dentro.

**[02:27]** No caso aqui eu deixei o nosso gráfico um pouco maior. Eu poderia vir aqui no eixo e dizer para ele, por exemplo, é a x.setxlabel. Vou passar aqui eixo x, por exemplo. Então aqui embaixo está feita a estilização. Então vocês podem combinar algumas das ferramentas que o Seaborn tem com as do Matplotlib e criar o gráfico que vocês quiserem. Vocês poderiam perfeitamente aqui criar um subplot contendo dois ou três eixos e definir um tipo de plot do Seaborn para cada um deles, controlando através desse parâmetro ax aqui do lado. Algumas das funções do Seaborn, e não são todas, possuem uma configuração um pouco diferente. Eu, para ser sincero, acho isso um pouco confuso, porque algumas possuem um aspecto size, como eu marquei aqui, outras não.

**[03:20]** Então às vezes a gente vai testando, e eu acredito que isso se deu porque provavelmente pessoas diferentes desenvolveram algumas funções do Seaborn ao longo do tempo e aí fizeram com que ele ficasse assim. Algumas funções funcionam em um, as outras funções não funcionam. Mas na função linear model plot, por exemplo, a gente não pode passar os eixos dessa forma como a gente foi feito aqui em cima. Nesse caso a gente tem que passar um size e um aspect aqui, que isso permite que a gente configure o tamanho e qual a proporção desse nosso gráfico. Então aqui nesse caso eu sempre recomendo que vocês testem esses valores, porque eu não me acostumei muito com eles, para ser sincero. Então eu sempre fico testando se eu quero um gráfico maior, pôr um número maior ou um número menor, e ele vai se ajustando até que eu consiga a proporção adequada. Uma outra possibilidade que o Seaborn nos dá é através da função sns.setContext.

**[04:09]** Então aqui eu poderia definir um contexto e eu colocar uma fonte, um size, como 4, por exemplo, e alterar aqui o tamanho das coisas. Isso também é possível fazer no Matplotlib. Eu particularmente nunca utilizei isso aqui, só coloquei para mostrar para vocês que existe essa possibilidade também. Então a princípio é isso. Eu espero que esse curso possa, de alguma forma, dar uma ajuda para vocês em relação à parte de visualização de dados. Eu deixo uma dica também, que existe uma biblioteca muito popular hoje em dia chamada o Plotly. O Asimov Academy tem um curso específico de Plotly e de Dash, que ensina não só a utilizar a biblioteca Plotly, que é uma biblioteca perfeitamente interativa, como nos permite também construir dashboards que a gente pode utilizar para colocar, para mostrar dados em tempo real, como animações.

**[04:57]** Então caso vocês tenham interesse em aprofundar nesse conceito, eu recomendo que deem uma olhadinha nessa parte do curso. Espero que tenham entendido e gostado do curso até aqui, que ele tenha sido útil, e espero vocês em algum outro curso aqui da plataforma. Um grande abraço e até mais.

---

← [Plots Matriciais](../m02-criacao-de-graficos-avancada/da10-m02-a05-plots-matriciais.md) · [Teste final – Visualização de Dados com Seaborn](../m03-estilizacao-de-graficos/da10-m03-a02-teste-final-visualizacao-de-dados-com-seaborn.md) →
