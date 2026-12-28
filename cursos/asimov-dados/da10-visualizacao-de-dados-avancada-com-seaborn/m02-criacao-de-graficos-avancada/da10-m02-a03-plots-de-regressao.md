---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados Avançada com Seaborn"
modulo: "Criação de gráficos avançada"
aula: 3
titulo: "Plots de regressão"
duracao: "07:00"
status: transcrita
conteudo_id: 1954
video_id: "2aa10780-77cb-4526-89ef-a605b83b4346"
temas: []
---

# Plots de regressão

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados Avançada com Seaborn](../da10-visualizacao-de-dados-avancada-com-seaborn.md) › [Criação de gráficos avançada](da10-m02-criacao-de-graficos-avancada.md)

← [Plots categóricos](../m02-criacao-de-graficos-avancada/da10-m02-a02-plots-categoricos.md) · [Quiz – Criação de gráficos avançada](../m02-criacao-de-graficos-avancada/da10-m02-a04-quiz-criacao-de-graficos-avancada.md) →

Material: <https://drive.google.com/file/d/1RRktsnmxujuodbMug2YUeAC9I-NSjFw-/view?usp=drive_link>

## Transcrição

**[00:01]** Nessa aula eu vou apresentar para vocês plotes de regressão que o Matplotlib... Nessa aula eu vou apresentar para vocês os plotes de regressão que o Seaborn nos dá para que a gente consiga mostrar numericamente relações lineares entre duas variáveis do nosso conjunto de dados. Então eu tenho aqui o nosso conjunto de dados de tips... Opa, escrevi errado. Então eu tenho aqui o nosso conjunto de dados de tips e eu quero começar agora com elas correlacionar algumas variáveis. A gente já viu isso na primeira aula quando a gente utilizou o PerPlot mas o Seaborn tem gráficos específicos para que a gente faça isso de maneira mais especializada do que simplesmente aquela simplificação de antes. Então para isso eu vou utilizar o primeiro método chamado LMPlot que significa Linear Model Plot.

**[00:50]** Vou passar para ele aqui o nosso padrão de sempre, ou seja, qual que é a coluna do eixo X. Qual que é a coluna do eixo Y. E os nossos dados. E aqui ele criou para a gente um gráfico de regressão entre esses dois valores. Eu poderia vir aqui, e como a gente já viu até anteriormente, usar o parâmetro rio e poder fazer uma segregação. Ou seja, será que existe uma diferença na relação linear entre homens e mulheres quando eles pagam mais? Posso concluir que ambos tendem a deixar mais gorjeta quando eles pagam mais. Olhando nesse conjunto de dados aqui a gente pode afirmar que sim, a gente tem em certa forma uma relação linear entre esses dois conjuntos de dados aqui e indifere se é homem ou mulher.

**[01:41]** Tem uma leve diferença aqui que até cai um pouco dentro da incerteza do modelo. E aqui um aspecto interessante do Linear Model Plot é que a gente tem alguns outros atributos que a gente pode passar para customizar um pouco esses nossos dados. Eu vou começar utilizando aqui o Markers. O Markers vai pedir uma lista de que tipo de marcador que eu quero utilizar. Na documentação do Seaborn, vocês vão ver que existem muitos tipos de marcadores diferentes. Eu vou utilizar alguns aqui, que é a marcação de bolinha, e eu vou passar aqui o V, que seria a marcação de um triângulo deitado. Ao executar isso aqui, reparem que ele vai passar na ordem que ele for encontrando o nosso rio.

**[02:29]** Primeiro ele viu o male, depois ele viu o female, e ele atribuiu a bolinha ao male e o triângulo para baixo como o female. Existem outras opções, eu poderia passar um X aqui, mas como eu disse, na documentação existem muitas outras opções. Um outro atributo interessante é a gente poder aumentar um pouco o tamanho dessas bolinhas. Para isso, eu vou utilizar aqui um outro atributo, que é o chamado scatter KWS. Quais seriam os keywords, ou seja, argumentos adicionais do Seaborn. Nesse caso, a gente está acessando... Lembre que eu comentei no começo da sessão que o Seaborn é escrito em cima do Matplotlib. Tanto esse atributo quanto esse atributo, eles são do Matplotlib. Para isso, eu vou passar um dicionário, dizendo que eu quero alterar o parâmetro S e eu quero colocar 100.

**[03:20]** No caso do scatter KWS, que seriam os seus keywords, ou seja, os seus argumentos, eu quero alterar o size para 100. Ao rodar, reparem que minhas bolinhas ficaram bem maiores, os meus triângulos também. Mas aqui a gente fez uma coisa interessante. A gente pegou e criou os dois plots dentro do mesmo... As duas regressões dentro do mesmo gráfico. Eu poderia, se eu quisesse, executar isso aqui e colocar em colunas diferentes. Vou apagar essas customizações. Vou voltar para o nosso código original. E aqui eu quero dizer que eu vou quebrar, vou fazer múltiplas regressões em função do time, por exemplo. Reparem que aqui ele criou dois gráficos para a gente. Um de almoço e um de jantar.

**[04:05]** Uma coisa que a gente pode notar é que tem muito mais informações em relação ao jantar e que as duas relações lineares se preservam independente do período que as pessoas estão comendo. E se eu quiser, eu poderia vir aqui também e colocar row. Ou seja, eu quero fazer uma quebra em linhas através do dia da semana. Então, ao executar aqui agora com row igual a day, reparem que ele fez uma quebra na vertical em todos os dias da semana. Então, aqui no caso, a gente está analisando sexta-feira no almoço, sexta-feira no jantar, sábado no almoço, no jantar e assim por diante. Domingo, e aqui que dia é? Ele disse que seja quinta-feira. A gente não viu...

**[04:50]** Desculpa, me expressei errado. Esse aqui é quinta-feira, sexta, sábado e domingo. Sábado e domingo está fechado para almoço e aqui domingo e sábado a gente vê até que as relações lineares não se preservam tanto. Alguns dados de mulheres têm uma relação um pouco menor nesse dia. Tenderam a dar menos gorjeta em função da conta paga. E no domingo essa relação se inverteu. Então isso aqui é uma forma bem interessante da gente poder de novo analisar múltiplas regressões lineares e a grande vantagem do LMPlot é que ele já faz uma estimativa para a gente matematicamente, baseado no modelo de regressão linear. De certa forma simples, mas que muitas vezes se a gente só utilizasse o PerPlot lá da primeira sessão, a gente não teria a mesma certeza se há ou se não há alguma regressão linear.

**[05:37]** Muitas vezes acontece, como eu disse, de muitos pontos eles acabarem ficando sobrepostos e a gente não tem uma ideia de como é que as coisas estão se fordaçando ali. E muitas vezes essa curva aqui nos dá um ótimo indício para que a gente consiga entender se há ou se não há algum tipo de relação entre os dados. E o último parâmetro que eu quero mostrar para vocês antes da gente entrar efetivamente em estilos é o parâmetro aspect. Então a gente poderia alterar esse valor ele vai mudar algumas dimensões dos nossos dados. Então nesse caso eu vou passar aqui no caso eu comprimi, colocando 0.6. Se eu passar um parâmetro 1.6, ele vai aumentar. Então eu sugiro que vocês brinquem com esse valor para encontrar alguma relação que fique adequada para a tela de vocês. Eu também teria o parâmetro size.

**[06:23]** Então vamos passar aqui um aspect 1.6, size 8. Então a gente conseguiu agora criar um gráfico bem maior utilizando esses parâmetros aqui. Então vocês podem brincar um pouco com esses parâmetros. Aspect e size são dois parâmetros que estão presentes apenas no linear model plot, se eu não me engano. E eu também não sei de cabeça valores que ficam adequados de acordo com a tela. Muitas vezes eu tenho que ficar brincando, testando com os valores para encontrar algum gráfico que fique de um tamanho adequado. Então espero que tenham entendido e visto a ideia por trás do gráfico de regressão do CBR. E até a próxima aula.

---

← [Plots categóricos](../m02-criacao-de-graficos-avancada/da10-m02-a02-plots-categoricos.md) · [Quiz – Criação de gráficos avançada](../m02-criacao-de-graficos-avancada/da10-m02-a04-quiz-criacao-de-graficos-avancada.md) →
