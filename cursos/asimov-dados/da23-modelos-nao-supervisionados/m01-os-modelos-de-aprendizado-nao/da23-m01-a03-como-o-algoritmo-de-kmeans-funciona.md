---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos Não Supervisionados"
modulo: "Os modelos de aprendizado não supervisionado"
aula: 3
titulo: "Como o algoritmo de KMeans funciona?"
duracao: "06:28"
status: transcrita
conteudo_id: 1991
video_id: "fed7f9d7-cd8f-457b-a7fe-21c88edd347d"
temas: []
---

# Como o algoritmo de KMeans funciona?

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos Não Supervisionados](../da23-modelos-nao-supervisionados.md) › [Os modelos de aprendizado não supervisionado](da23-m01-os-modelos-de-aprendizado-nao.md)

← [KMeans na prática](../m01-os-modelos-de-aprendizado-nao/da23-m01-a02-kmeans-na-pratica.md) · [Problemas do K-Means](../m01-os-modelos-de-aprendizado-nao/da23-m01-a04-problemas-do-k-means.md) →

Material: <https://drive.google.com/file/d/1WqC2DVJD1ZEkNE5sDrOrXLQtgDuGKkjF/view?usp=sharing>

## Transcrição

**[00:00]** Então, agora que vocês já viram no código o que nosso modelo faz, do que ele é capaz, quero discutir com vocês um pouquinho da essência por trás dele, da técnica que ele utiliza para chegar nas suas conclusões. Então, vim aqui para o tablet, representei aqui um probleminha bem simples, onde eu tenho duas features, x1 e x2. Muito provavelmente essas features devem ter algum y, alguma classe já pré-definida, que talvez seja esse cluster aqui, esse cluster aqui, esse cluster aqui. Mas, para o nosso modelo, como ele utiliza aprendizado não supervisionado, esses clusters aqui não fazem diferença, porque ele vai chegar na sua própria conclusão simplesmente vendo x1 e x2. E essa técnica que a gente vai discutir aqui, ela serviria se existissem também x3, ou x4, ou x5, any features.

**[00:46]** A única diferença é que visualmente a gente precisaria representar isso em mais dimensões. Se eu tivesse colocado aqui 3 dimensões, x1, x2, x3 seriam outras dimensões. 4, 5, 6 dimensões ficaria difícil de representar visualmente nesse gráfico aqui, mas matematicamente o processo é o mesmo e o resultado é igual. Esse tipo de modelo aqui também consegue resolver problemas que a gente fez no curso lá de classificação, onde foram classificados imagens escritas à mão. Existiam 728 dimensões, é impossível representar isso aqui visualmente, mas a técnica por trás segue a mesma lógica. Então, vamos voltar aqui e se ater ao problema de duas dimensões, só para fins didáticos. Então, o nosso modelo tem um hiperparâmetro apenas, que é o chamado K.

**[01:32]** Esse K, ele representa quantos clusters eu quero encontrar aqui dentro. Nesse caso específico, está muito claro que a gente quer encontrar 3 clusters, mas nem sempre a gente vai saber quantos clusters a gente precisa. Porque, por exemplo, se a gente for trabalhar com N dimensões, 10 dimensões, 20, 100 dimensões, é impossível fazer uma visualização gráfica. Vão ter técnicas que eu vou apresentar para vocês depois, para poder encontrar um K ótimo. Mas, nesse caso, vamos começar com K igual a 3. E qual que é o passo a passo do nosso algoritmo? Primeiro passo, a gente define K e inicializa K centroides. O que eu quero dizer com isso? Nós vamos vir aqui no gráfico e colocar aleatoriamente 3 pontos diferentes, 1 para cada classe.

**[02:18]** Eu vou fazer aqui em 3 cores diferentes, a verde, a vermelha e eu vou fazer uma azul. Então, se reparem que eles foram iniciados de forma aleatória, é isso que o nosso modelo faz. Ele coloca esses pontos no gráfico de forma aleatória. Eu vou só mudar de local aqui o nosso K, só para ter um pouquinho mais de espaço aqui no algoritmo. E esse é o primeiro passo, coloca esses 3 pontos aleatoriamente. Depois, a gente vai repetir até convergir. Esse passo de repetição até o modelo convergir é muito comum em matemática numérica, onde a gente repete algum processo iterativamente. É muito semelhante também ao nosso Gradient Descent, onde o processo era repetido até que a gente chegasse a uma solução boa. Nunca é a solução perfeita, porque não é uma solução analítica, mas é uma solução adequada.

**[03:05]** Ok, a gente está de acordo com ela. E o que a gente vai repetir? Dois passos. Primeiro passo, eu vou atribuir pontos ao centroide mais próximo. O que eu quero dizer com isso? Eu vou olhar cada um dos nossos pontos, eu vou linkar eles com esse centroide que está mais próximo, que foi inicializado automaticamente. Então, por exemplo, aqui está muito claro que esse ponto aqui, esse, esse e esse estão mais próximos do nosso centroide de cor azul. Aqui embaixo eu tenho alguns pontos que estão próximos ao vermelho, e esses pontos aqui, talvez todos eles também estejam mais próximos do vermelho, e provavelmente esse pontinho aqui está mais próximo do verde. Então, eu fiz essa associação, eu vou atribuir todos os pontos ao centroide mais próximo. E o segundo passo, eu vou recalcular os centroides baseados no passo 1.

**[03:50]** Então, como é que eu faço isso? Eu vou só apagar essas relações aqui. Então, primeiro a gente definiu os pontos. Agora, eu vou ver todos os pontos que estão vermelhos, eu vou calcular o ponto médio deles. E esse vai ser o meu novo centroide. Talvez o ponto médio do meu vermelho seja aqui. O ponto médio do meu verde, como eu só tenho esse único ponto aqui, ele ficou aqui em cima, ele ficou em cima desse último ponto. E o ponto médio do meu azul, ele ficou aqui. Então, reparem que o meu primeiro centroide, no caso do verde, ele era aqui, e ele agora passou a ser aqui. O meu primeiro centroide do vermelho, ele era aqui, e agora ele deu um passinho para cá. E o meu centroide do azul, ele era aqui e deu um passinho para cá. E a gente vai repetir esse processo até que os centroides não oscilem tanto mais, eles fiquem estáveis.

**[04:37]** Então, o que eu faço? Eu vou apagar o primeiro centroide, nesse caso eu vou só refazer aqui. Eu apago o primeiro centroide, eu esqueço ele, apago todos eles, vou apagar aqui o vermelho, vou apagar as linhas também. E a gente ficou aqui com as novas versões dos centroides. E a gente vai repetir esse processo. Reparem que agora todos esses pontos aqui, eles estão muito mais próximos do verde, eles não eram vermelhos. Então, eles agora passaram a ser verdes. O meu vermelho, esses pontos aqui, seguem sendo próximos a eles. E o meu azul, esses pontos seguem sendo mais próximos a ele. Então, em essência, o que vai mudar? Agora, o meu verde vai ser a média desse novo conjunto de pontos aqui em cima. Então, o verde vai deixar de ser para cá e vai passar aqui. E o meu vermelho vai deixar de ser aqui em cima e vai passar a ser aqui embaixo.

**[05:22]** Então, nessa segunda interação, o vermelho agora já está no centro aqui embaixo, o azul já está aqui no meio e o verde já está aqui em cima. Então, automaticamente eu posso concluir que o meu modelo convergiu, ele saindo de valores aleatórios, ele foi repetindo aquele passo a passo até que os pontos ficassem no centro. E as classes associadas são qual é o centroide mais próximo daquele meu ponto. E a gente pode dizer que ele convergiu em duas ou três interações. A gente repetiu esses processos aqui duas ou três vezes e ele já chegou em uma solução óptima. Essa lógica aqui, matematicamente, é feita de uma outra forma. A gente tem que calcular as distâncias matematicamente, a implementação. Mas em toda essência dos cursos que eu quero passar para vocês é não se ater muito à matemática específica da coisa, só se vocês quiserem implementar, mas entenderem a ideia, o conceito.

**[06:11]** E é isso que eu queria ter passado para vocês, como esse modelo funciona. Eu espero que tenha ficado claro a essência dele, porque ele é muito simples, mas ele é bem poderoso e bem legal. Na próxima aula vamos discutir um pouco sobre como a gente faz para poder encontrar um ponto ótimo de cá e quais são as limitações desse modelo.

---

← [KMeans na prática](../m01-os-modelos-de-aprendizado-nao/da23-m01-a02-kmeans-na-pratica.md) · [Problemas do K-Means](../m01-os-modelos-de-aprendizado-nao/da23-m01-a04-problemas-do-k-means.md) →
