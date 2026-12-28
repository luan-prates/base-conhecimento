---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados com Matplotlib"
modulo: "Criando gráficos com Matplotlib"
aula: 4
titulo: "Plots Especiais"
duracao: "05:14"
status: transcrita
conteudo_id: 1912
video_id: "9eeb0bec-775c-4e80-8208-ebb04a1bb27a"
temas: []
---

# Plots Especiais

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados com Matplotlib](../da09-visualizacao-de-dados-com-matplotlib.md) › [Criando gráficos com Matplotlib](da09-m02-criando-graficos-com-matplotlib.md)

← [Customização](../m02-criando-graficos-com-matplotlib/da09-m02-a03-customizacao.md) · [Quiz – Criando gráficos](../m02-criando-graficos-com-matplotlib/da09-m02-a05-quiz-criando-graficos.md) →

Material: <https://drive.google.com/file/d/1hASf_PCkUbK4YHd_vmigGTgJT6JaNvlw/view?usp=sharing>

## Transcrição

**[00:01]** Nessa aula eu quero mostrar para vocês alguns plots diferentes que o matplotlib nos dá. E quero mostrar onde é que vocês podem fazer para encontrar outras referências de como criar plots mais complexos. Até agora a gente conseguiu entender quais são os elementos básicos, as figures, os eixos, como é que a gente faz para editar os elementos ao redor, como é que a gente coloca dados, como é que a gente troca a cor, como é que a gente coloca legendas, enfim. Agora eu quero mostrar outros tipos de gráficos que não são mais esses do tipo de linha, como a gente tem criado até aqui. Então o primeiro deles, eu vou usar o plt.scatter, que, reparem, eu não estou criando nenhuma figure, nenhum eixo aqui, estou simplesmente usando plt.scatter, da mesma forma como a gente utilizava o plt.plot. Vou passar aqui o meu x e y de antes, vou executar, e aqui ele cria um gráfico de pontos para a gente.

**[00:52]** Um outro gráfico muito útil, que na próxima sessão a gente vai trabalhar diretamente com eles, são os gráficos do tipo histograma. Então histograma serve para a gente conseguir analisar como determinada variável se comporta e como ela se distribui. Então para isso, eu vou fazer um import aqui do random, a biblioteca random do Python, e eu vou importar, desculpa, from random import sample. Então existem muitas formas de a gente gerar números aleatórios, eu vou usar uma bem simples aqui. Vou criar alguns dados aleatórios utilizando sample. E aqui eu digo para ele que eu quero que ele gere números no intervalo 1 até 1.000, e eu quero 100 valores. Então eu vou executar isso aqui, se a gente vê o resultado, é o que a gente obteve, a gente teve 100 valores nesse intervalo de 0 a 1.000.

**[01:41]** Por que eu fiz isso? Porque agora eu quero criar um gráfico do tipo histograma utilizando o método plt.lib e mostrar como é que estão distribuídos esses valores nesse intervalo 0 a 1.000. Então para isso, eu poderia utilizar o método plt.lib, eu poderia utilizar o plt.list, direto, passaria os meus dados aqui, e a gente teria um histograma aqui contendo essa distribuição. Um outro tipo de gráfico que o método plt.lib nos dá é o boxplot. Então se vocês não conhecem o boxplot, eu recomendo darem uma lidinha na próxima sessão, onde eu vou aprofundar mais o boxplot na biblioteca Ciborg. Mas ele é um gráfico que também nos dá a distribuição de dois valores em torno de uma segunda variável, de um valor em relação a uma segunda variável. Então para isso, o próximo exemplo que eu vou mostrar para vocês aqui e agora é utilizando o boxplot. Caso vocês não conheçam o boxplot, eu vou dar uma explicação mais profunda na próxima sessão, mas ele é um tipo de gráfico que permite que eu mostre como é que estão distribuídas uma variável em redor da outra.

**[02:37]** Então eu vou criar alguns dados aleatórios aqui, e eu acredito que isso aqui vai ficar um pouquinho mais claro. Então para isso eu vou utilizar o próprio NumPy, vou utilizar o método random dele e vou criar uma distribuição normal, aonde a minha média é zero e o meu desvio padrão vai ser a variável std, e eu vou criar quatro listas, aliás, três listas contendo desvios padrões diferentes. E eu vou criar aqui 100 valores nesse intervalo. E aí para isso, eu vou colocar for std em range 1 até 4. Então o que está acontecendo? Eu vou executar. Isso aqui, se vocês repararem, vai ficar um pouco grande, mas aqui dentro, se eu perguntar o len disso, a gente tem uma lista com três colunas, com 100 valores cada uma delas, e cada uma dessas colunas possui valores com média zero, tiradas de uma distribuição, aonde o desvio padrão na primeira delas é 1, na segunda é 2, na terceira é 3.

**[03:43]** Então se não ficou muito claro, eu vou utilizar o plt.boxplot e eu vou plotar os nossos dados e vamos ver o resultado dessa distribuição. Então reparem aqui que exatamente o que a gente gerou aqui foi o que apareceu aqui embaixo. O boxplot é um gráfico que nos diz que nossos dados estão distribuídos com média aqui no meio, para esses três caras, e 25% dos dados se concentram nessa primeira parte, outros 25% se concentram da base da caixa até o meio da caixa, 25% do meio da caixa até a parte superior da caixa, e os outros 25% estão aqui. Então ele é um gráfico muito semelhante ao nosso histograma para dizer distribuição, como é que os dados estão distribuídos. E a gente pode fazer ele no Matplotlib utilizando simplesmente o plt.boxplot.

**[04:31]** Então é isso. Eu não vou conseguir entrar em muitos aspectos do Matplotlib, essa aqui é uma sessão de certa forma até um pouco introdutória, eu diria básica, em relação ao Matplotlib, para passar os principais fundamentos para vocês. Eu deixo como dica aqui a própria documentação da biblioteca que eu já apresentei no começo da sessão, que ela contém uma série de exemplos de como é que a gente pode criar gráficos diferentes, e todos esses exemplos aqui, se vocês clicarem, por exemplo, ele vai ter o código-fonte associado e comentado, explicando como é que o criador desse código fez para criar ele. Então espero que por enquanto tenham entendido como é que fazer para criar alguns gráficos básicos. Na próxima sessão a gente vai entrar em CBR, espero vocês lá.

---

← [Customização](../m02-criando-graficos-com-matplotlib/da09-m02-a03-customizacao.md) · [Quiz – Criando gráficos](../m02-criando-graficos-com-matplotlib/da09-m02-a05-quiz-criando-graficos.md) →
