---
tipo: aula
curso: "Analista de Dados"
disciplina: "Visualização de Dados com Matplotlib"
modulo: "Criando gráficos com Matplotlib"
aula: 2
titulo: "Subplots"
duracao: "07:47"
status: transcrita
conteudo_id: 1921
video_id: "60a55023-4339-4c63-a780-30a1fe2e440f"
temas: []
---

# Subplots

[Analista de Dados](../../00-analista-de-dados.md) › [Visualização de Dados com Matplotlib](../da09-visualizacao-de-dados-com-matplotlib.md) › [Criando gráficos com Matplotlib](da09-m02-criando-graficos-com-matplotlib.md)

← [Orientação a objetos no Matplotlib](../m02-criando-graficos-com-matplotlib/da09-m02-a01-orientacao-a-objetos-no-matplotlib.md) · [Customização](../m02-criando-graficos-com-matplotlib/da09-m02-a03-customizacao.md) →

Material: <https://drive.google.com/file/d/1hASf_PCkUbK4YHd_vmigGTgJT6JaNvlw/view?usp=sharing>

## Transcrição

**[00:00]** Nessa aula, eu vou apresentar para vocês a função subplots. A função subplots permite que a gente crie figuras e eixos de diversas formas, com diversas configurações. Ela é muito semelhante à subplot. A principal diferença dela é que a gente tem mais customização nos nossos dados. A gente consegue ter acesso a figure e ter acesso aos eixos e começar a editar eles de uma forma muito mais completa, que para alguns exemplos e para alguns casos de uso pode fazer mais útil. Então, como é que a gente faz isso? Antes de começar a mostrar ela, eu queria apresentar para vocês um conceito do Python chamado desempacotamento de tuplas. Então, caso vocês não conheçam, essa estrutura que eu coloquei aqui com parênteses, ela é muito semelhante a uma lista, só que quando a gente usa parênteses no Python, ao redor de um conjunto de dados assim, isso aqui leva o nome de tupla.

**[00:50]** Então, eu posso simplesmente vir aqui e perguntar para o Python qual o tipo desse dado e ele vai retornar aqui uma tupla. E a tupla tem uma vantagem bem interessante, que a gente consegue pegar a tupla e aplicar um conceito, que é o conceito chamado desempacotamento de tuplas, que eu defino duas variáveis como sendo, por exemplo, aqui, A e B, como sendo essa tupla. E ao visualizar o valor de A e o valor de B, reparem que a tupla foi desempacotada. O valor 1 foi associado ao A e o 2 foi associado ao B. Por que eu estou mostrando isso aqui antes de apresentar os subplots? Porque muitas funções do Python, muitas vezes a gente quer retornar múltiplos valores, a gente fez muitas operações, dependendo do que for, é importante que eu retorne muitos valores. Então, nesse caso aqui, a própria função plt.subplots, quando a gente for executar ela, reparem que aqui, pode não parecer muito bem, mas tem um parênteses aqui e tem um parênteses aqui.

**[01:46]** Ou seja, isso aqui é uma tupla. Ele retornou uma tupla onde o primeiro elemento é uma figure e o segundo elemento é um eixo. Então, é por isso que muitas vezes, caso vocês pesquisem essa função na internet ou vejam por aí, a gente costuma executar da seguinte forma, figure e eixo como sendo plt.subplots. Ou seja, automaticamente no retorno da função, a gente já vai ter um desempacotamento e eu vou associar o primeiro elemento figure a figure aqui em cima e o segundo elemento x ao eixo aqui embaixo. Feito isso, a gente pode começar a trabalhar com o nosso novo eixo. Então, aqui eu vou pegar x.plot, vou colocar o nosso x e y, vou passar aqui r com traço, vou definir aqui um title para isso, x.title, título, o nosso subplot, vou executar e de novo, a gente vai ter aqui o mesmo print de antes.

**[02:41]** Aqui eu errei, a função não é title, é setTitle e aí temos aí o nosso gráfico plotado como anteriormente. Qual a vantagem de fazer dessa forma? É que agora a gente pode começar a passar parâmetros para o subplot e a gente pode começar a editar múltiplos desses gráficos e configurar eles e fazer muito mais coisa do que a gente podia anteriormente usando a primeira função subplot. Então, para isso, eu vou copiar esse nosso gráfico aqui, vou colocar os valores aqui embaixo e nos subplots eu vou passar nRows como sendo a quantidade de linhas e nCalls como sendo a quantidade de colunas. Então, nesse caso, eu vou definir agora uma figure e um eixo que vai ter uma linha e dois gráficos horizontalmente distribuídos, porque eu tenho duas colunas aqui.

**[03:27]** Aqui a gente teve um erro, eu já explico por que, eu vou deletar esses dados e vou executar novamente. E aí reparem que agora a gente tem o nosso eixo criado com dois eixos dentro da nossa figure e aqui embaixo, se eu ver o nosso eixo que retornou do Ax, agora ele não é mais um matplotlib.axes como antes, ele é uma lista contendo esses dois elementos. Então, isso aqui é importante para que a gente consiga manipular esses caras aqui dentro. Como é que a gente faz isso agora? Tem muitas formas de eu fazer isso e eu vou utilizar uma forma bem simples que eu vou dizer for Axes em Ax, ou seja, eu vou iterar sobre essa lista. Então, dentro de cada iteração, o Axes vai assumindo os valores que estão aqui dentro. Então, cada vez ele vai pegar esse plot e aí, para isso, eu vou acessar Axes.plot e vou plotar x e y aqui, por exemplo.

**[04:19]** Então tá aí, a gente iterou sobre esse dado e fez o plot dessa forma. Eu poderia simplesmente vir aqui e também passar .setTitle, poderia passar setXLabel e assim por diante. Essa é uma forma de fazer. A outra forma de fazer seria eu pegar, por exemplo, o nosso eixo, vou definir aqui da mesma forma, nessa célula de cima, e eu poderia simplesmente pegar e dizer Ax e pegar o elemento 0, ou seja, eu estou pegando o primeiro eixo, .plot x e y, vou colocar aqui a cor red, vou copiar isso aqui, vou colocar eixo 1 aqui e vou botar um green, por exemplo. Essa aqui é uma segunda forma que a gente teria de plotar nesses nossos dois eixos, utilizando o plt.subplots.

**[05:06]** Eu recopiei aqui agora o que a gente tinha anteriormente. Posso mostrar para vocês uma outra função do plt, que é a função typeLayout. Que, reparem que ela dá uma ajustadinha no nosso gráfico, ele não fica tão comprimido aqui no canto. Então é uma função que é relevante se te usar, na apostila eu coloquei uma referência a isso. Caso a gente queira que o nosso gráfico fique um pouquinho mais ajustado à tela. Mas a principal função de ajuste de tamanho, porque vocês repararam que agora a gente está só criando os gráficos, eles estão ficando comprimidos na esquerda, mas a gente não alterou o tamanho deles. Então a função que eu particularmente mais uso, eu chamo de figSize. Então a função, é um parâmetro, desculpa, da função subplots, que permite que a gente configure esse figSize.

**[05:51]** Esse parâmetro figSize, ele também está disponível lá em cima, quando a gente instanciou a figure com plt.figure. Poderia passar o mesmo parâmetro e editar o tamanho dela. Aqui a gente vai passar uma tupla contendo quais são os valores que indicam largura e altura. Então eu vou passar aqui um 20 e 10. Em geral costumam ser valores que criam gráficos bem grandes. Olha, ficou bem grande, preencheu bem a minha tela. Para alguns conjuntos de dados é interessante que a gente manipule para poder visualizar de uma forma mais adequada. Se eu colocar 30, se eu não me engano, eu já tenho o preenchimento total da largura. E o 8 fica um pouquinho melhor. Então está aí, dois gráficos criados e com tamanho maior. Então reparem que a gente pode ajustar o tamanho da figure passando o parâmetro figSize. E os eixos dentro de si se comportaram e se distribuíram dessa forma.

**[06:36]** A última coisa que eu gostaria de mostrar para vocês é como é que é o comportamento quando a gente coloca múltiplas colunas. Múltiplas linhas, desculpa. Então se eu vim aqui no meu eixo, reparem que eu não editei o figSize, eles ficaram todos preenchidos dessa forma. Reparem que eu não editei aqui o figSize, eles ficaram todos preenchidos dessa forma. Os quatro. E aí reparem que agora o nosso eixo contém uma lista de listas. Então se eu pegar o primeiro elemento, eu estou trabalhando com a primeira linha. Se eu pegar o primeiro elemento da primeira linha, eu estou manipulando esse valor aqui. Se eu pego o segundo elemento da primeira linha, eu estou manipulando esse aqui. Se eu altero a linha aqui, eu estou pegando esse cara. E se eu alterar o 1, eu estou trabalhando com esse valor. Então isso aqui é uma forma que a gente tem.

**[07:22]** O Matplotlib nos devolve esse array criado contendo todos os eixos dispostos dessa forma para que a gente vá manipulando de acordo com a nossa intenção. Então espero que o subplot tenha ficado claro. Na próxima aula a gente vai trabalhar um pouco com algumas customizações dos nossos dados, alguma manipulação excessiva de rotas, títulos e legendas. Espero que até aqui tenha ficado claro. Um grande abraço e até mais.

---

← [Orientação a objetos no Matplotlib](../m02-criando-graficos-com-matplotlib/da09-m02-a01-orientacao-a-objetos-no-matplotlib.md) · [Customização](../m02-criando-graficos-com-matplotlib/da09-m02-a03-customizacao.md) →
