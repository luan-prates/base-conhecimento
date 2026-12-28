---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Probabilidade e estatística"
aula: 8
titulo: "Curva de distribuição Gaussiana"
duracao: "07:07"
status: transcrita
conteudo_id: 1885
video_id: "28ac8ed1-1d9d-403e-b4d5-a6e0d1b7d23b"
temas: []
---

# Curva de distribuição Gaussiana

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Probabilidade e estatística](da21-m04-probabilidade-e-estatistica.md)

← [Variância](../m04-probabilidade-e-estatistica/da21-m04-a07-variancia.md) · [Propriedades de uma distribuição gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a09-propriedades-de-uma-distribuicao-gaussiana.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:01]** Agora chegou a parte que a gente vai estudar um outro conceito muito essencial, tão importante quando a gente entender as distribuições de probabilidades. Na verdade é uma prolongação do estudo de distribuição de probabilidades, que são as funções de distribuição de probabilidade. A gente vai tentar matematicamente modelar o formato que os nossos histogramas reais acontecem. Então vamos supor que a gente faça um experimento na cidade de vocês ou mesmo na minha cidade e a gente tente perguntar para várias pessoas qual a altura que essas pessoas têm. Vamos começar fazendo esse experimento só com homens. Vamos supor que a gente foi lá, começou a perguntar a altura de cada um e foi montando um histograma aqui, onde cada ponto com maior altura seria a altura na qual eu vi mais homens. Então existiria esse padrãozinho, esse formatinho aqui, onde existem muitos homens aqui com altura central e homens com baixa estatura e homens com alta estatura estariam distribuídos ao longo dessa curva.

**[00:59]** Isso aqui a gente já viu que a gente pode representar como uma distribuição de probabilidade, só que os matemáticos ao longo do tempo começaram a perceber que dava para tentar construir algumas equações que tinham alguns parâmetros que eles conseguiam fazer um desenho muito parecido com algumas curvas reais da natureza. E a mais importante dessas curvas, ela é tão essencial que ela leva o nome de curva normal. Ela foi desenvolvida por um matemático chamado Gauss, que é um dos mais importantes físicos e matemáticos de todos os tempos. E essa curva, que é uma equação matemática que eu vou mostrar para vocês aqui agora, ela gera esse formato de sino. É uma curva que se a gente começar a ver na natureza, a maior parte dos fenômenos naturais, eles têm uma distribuição que se assemelha a essa distribuição normal, que também leva o nome de distribuição gaussiana.

**[01:53]** Então, não só acontece aqui com alturas de pessoas, mas com muitas estatísticas. Se eu perguntar o peso das pessoas, se eu pegar, por exemplo, medir fios de cabelo de uma pessoa específica, se eu começar a medir dados de uma linha de produção, tamanho de uma peça que a peça está produzindo, se eu pegar, por exemplo, a linha de produção de Coca-Cola, começar a medir qual a quantidade de CO2 que cada uma das garrafas tem, vocês vão perceber que todos esses histogramas vão ter um formato de curva. Claro que eles não vão ter os mesmos números aqui embaixo, os números vão se alterar em função da peculiaridade, mas essa curva é tão popular e tão surpreendente que, assim, tudo aqui ao meu redor eu acredito que, de alguma forma, poderia se encaixar nessa distribuição aqui. Pegar, por exemplo, peso de papel diferente, se eu for na natureza e começar a medir tamanhos de casca de uma tartaruga, ou espessura de uma folha de uma árvore específica, ou altura de árvores de uma certa espécie.

**[02:50]** Bom, a grande maioria das coisas segue essa distribuição normal, por isso que ela é tão importante, tão essencial, e o estudo dela, aliado com o estudo da esperança e da média, que vocês vão ver mais o estudo do desvio padrão, permite que a gente consiga montar uma função matemática com esse formato para a grande maioria dos dados que vocês vão trabalhar. Então, o que acontece? Como que é essa função? Ela foi desenvolvida por esse matemático e ela tem a seguinte cara, talvez vocês vão se assustar um pouquinho com o formato dela, ela é 1 sobre desvio padrão vezes a raiz quadrada de 2π, vezes e, e o e na matemática é um número, elevado a menos um meio, que multiplica x menos a média, dividido pelo desvio padrão, tudo isso aqui ao quadrado.

**[03:40]** Pode ser uma equação que assusta um pouquinho, e realmente assusta, mas se a gente começar a olhar para os termos dela especificamente, a gente vai perceber que a gente tem aqui dois parâmetros, a gente tem um parâmetro θ, a gente tem um parâmetro σ, que é esse parâmetro aqui, que ele vai ser justamente o nosso desvio padrão, que a gente calculou anteriormente, e a gente tem esse parâmetro μ aqui, que ele vai nos dar o ponto central. E a gente tem, é claro, o nosso x aqui. O que acontece quando a gente começa a estudar e alterar nessa função? Vocês podem colocar no computador, de vocês no próprio Python, escrever essa função e começar a testar valores diferentes para σ e valores diferentes para μ. E o que vocês vão perceber?

**[04:25]** Que vocês sempre vão ter um formato de sino, só que cada um desses parâmetros aqui, ele vai ter um impacto diferente sobre o formato da curva. O parâmetro μ, que é a nossa média, ele vai permitir que a gente faça deslocamentos na curva. Então, esse parâmetro aqui, curiosamente, é o ponto central da minha curva. Vou colocar ele em vermelho aqui. Automaticamente, ele vai permitir que minha curva vá um pouco mais para a esquerda ou um pouco mais para a direita. Lembrando que os parâmetros que eu estou alterando aqui são essa função matemática que tem esse formato aqui em vermelho. E o meu parâmetro desvio padrão, que é exatamente aquele que a gente calculou anteriormente na última aula, ele vai me dizer quão larga é a minha curva, qual a variabilidade dela.

**[05:11]** Quanto maior for esse desvio padrão, a minha curva vai tentar fazer isso aqui. E se meu desvio padrão for muito curto, a minha curva vai começar a fazer isso aqui. Ela vai se comprimir. Então, esses dois parâmetros mi e sigma, eles são muito úteis para a gente entender a natureza por trás dos eventos que a gente está metrificando, a cara deles, poder tirar algumas conclusões sobre eles. E quando a gente for trabalhar com conjuntos de dados reais, na grande maioria das vezes, se vocês plotarem o histograma dos dados de vocês, as barrinhas aqui de baixo, se vocês perceberem que ele tem um formato de sino, como esse daqui, muito provavelmente vocês vão poder utilizar a função normal para modelar como esse processo funciona. E a modelagem vai passar pura e simplesmente em encontrar um sigma e encontrar um mi.

**[05:59]** E, curiosamente, calcular o sigma e o mi é a mesma coisa que eu apresentei na última aula. A gente vai pegar todos os valores que a gente viu no nosso processo da nossa amostra, calcular o desvio padrão usando aquela equação. Eu vou colocar aqui. Lembrem que ela é 1 sobre n, a raiz quadrada, do somatório de cada um dos pontos que eu vi, ou seja, xi menos a média, ao quadrado. Esse aqui é o meu desvio padrão. E a minha média vai ser igual ao somatório de xi dividido por n, onde n é o número de eventos que eu vi. Então, primeiro eu calculo a média, uso a média para calcular o desvio padrão.

**[06:47]** Tendo esses dois valores aqui, eu consigo achar a função ou a gaussiana, que é o nome que se chama para essa curva, que vai representar os meus dados. Na próxima aula, eu quero discutir com vocês um pouquinho sobre algumas propriedades que essa gaussiana tem e que elas vão se replicar para toda e qualquer outra gaussiana.

---

← [Variância](../m04-probabilidade-e-estatistica/da21-m04-a07-variancia.md) · [Propriedades de uma distribuição gaussiana](../m04-probabilidade-e-estatistica/da21-m04-a09-propriedades-de-uma-distribuicao-gaussiana.md) →
