---
tipo: aula
curso: "Analista de Dados"
disciplina: "Matemática para Análise de Dados"
modulo: "Cálculo"
aula: 4
titulo: "O que são derivadas?"
duracao: "08:36"
status: transcrita
conteudo_id: 1868
video_id: "6ba570c7-f5da-4669-be2c-773dc5815420"
temas: []
---

# O que são derivadas?

[Analista de Dados](../../00-analista-de-dados.md) › [Matemática para Análise de Dados](../da21-matematica-para-analise-de-dados.md) › [Cálculo](da21-m02-calculo.md)

← [Limites](../m02-calculo/da21-m02-a03-limites.md) · [A definição matemática de derivadas](../m02-calculo/da21-m02-a05-a-definicao-matematica-de-derivadas.md) →

Material: <https://drive.google.com/file/d/1bdyGk4Urf4sPggfAQa9lGNPPkeUVVqdC/view?usp=sharing>

## Transcrição

**[00:00]** Beleza, a gente já estudou o que são funções, o que são limites, como é que se comportam os limites. Agora a gente está pronto para entender o que são derivadas, que são um conceito essencial para a ciência de dados e também muito aplicado para muitas outras áreas. Não se resume a simplesmente o nosso universo aqui. Então vamos começar estudando derivadas com um exemplinho bem simples. Vamos supor que vocês foram viajar e foram marcando e pegando informações da distância que vocês já tinham percorrido e o tempo que se passou. Então, por exemplo, depois de uma hora ou 60 minutos aqui, vocês andaram, sei lá, 60 quilômetros. Aí se passou uma hora e meia, vocês andaram 90 quilômetros. Aí se passou duas horas, vocês andaram 120 quilômetros, por exemplo. Ao marcar esses pontos no gráfico, vocês podem chegar a uma conclusão que o ponto, a distância percorrida, ela se comporta como se fosse uma equaçãozinha bem simples aqui de D é igual a T.

**[00:59]** Ou seja, o nosso D, ele é uma função da variável T, que é o tempo, e eles têm uma relação muito próxima. Para cada 60 minutos que eu andei, eu andei 60 quilômetros. Eu mantive uma velocidade média de 60 quilômetros por hora. Bem simples, bem bobo, mas a relação aqui tem uma cara como essa. E aqui a gente conseguiu construir uma funçãozinha matemática super simples como é que nossa viagem se comportou ao longo do tempo. Uma função, ela é isso. Ela é uma equação que descreve qual a relação entre as duas variáveis. Se a gente conseguisse ter acesso à função de todas as coisas do mundo, todas as relações e todas as variáveis, a gente poderia ter uma compreensão perfeita de todas as coisas, como se comporta, até mesmo prever o futuro usando isso. Mas na prática, não é bem isso que acontece.

**[01:44]** As equações não são tão bonitinhas como essas. E a gente nem tem acesso a ela pura e simplesmente como um todo, ela acaba variando dependendo de variáveis que a gente não consegue compreender. Mas isso aqui é só como um exemplo super simples, pegando uma referência física para entender esse conceito. Então a função, ela vai me dar quanto vale D para cada tipo de tempo diferente que eu teria. E se eu tivesse mantido esse mesmo padrão de velocidade, eu poderia inclusive fazer inferências sobre aonde eu estaria no tempo se eu tivesse andado por X horas. Isso é função. O que é derivada? O que é derivada é a taxa de variação da distância em função do tempo para cada ponto do tempo. O que eu quero dizer com isso? Quando a gente fala em taxa de variação de uma variável por outra, eu poderia olhar para cada um desses pontos aqui, no ponto uma hora e meia, e imaginar quanto que a gente está andando naquele momento.

**[02:40]** Ou para o ponto de duas horas. Quanto que eu estou andando nesse momento? Quanto que está variando a minha velocidade D em função do tempo? Tendo essa informação, o que a gente sabe olhando esse gráfico? Que me parece que como o gráfico cresce a uma mesma taxa, ou seja, se passado o mesmo tempo eu costumo andar no mesmo tamanho, no eixo Y aqui, muito provavelmente a minha taxa de variação é constante ao longo dessa reta. Mas vão existir cenários onde isso não é. Como é que eu sei qual é a taxa de variação da distância em função desse tempo aqui no período de duas horas? Eu poderia pegar e simplesmente olhar como inclinada está essa reta. Imagina que eu vou fazer uma reta aqui. Seria essa reta, essa inclinaçãozinha dela.

**[03:27]** Se eu estivesse andando mais rápido, o que aconteceria com a minha curva? Ela teria feito isso aqui. Eu teria tido mais variações no eixo D, no eixo Y, do que no eixo X, por conta da minha velocidade que eu aumentei a relação entre D e T. Então essa inclinação aqui, matematicamente a gente pode calcular ela olhando simplesmente aqui um triângulo retângulo. Tem um ângulo aqui, de certa forma, ou eu poderia pegar simplesmente essa reta paralela que eu fiz, a reta azul, e calcular esse ângulo aqui. Quanto maior for esse ângulo que eu chamo de alfa, maior a taxa de variação do D em função do T. E como é que a gente calcula isso? Lá em trigonometria, se vocês lembrarem, que a tangente do ângulo é cateto oposto sobre cateto adjacente.

**[04:14]** Eu vou representar esse mesmo valor aqui. Cateto oposto, cateto adjacente, e aqui eu tenho o nosso ângulo alfa. E eu poderia calcular essa taxa de variação simplesmente usando essa relação, cateto oposto sobre adjacente. Nesse caso, o que é? Seria o Y dividido pelo meu X, que seria todo o valor que eu já percorri em X. Como a nossa unidade aqui, eu escrevi aqui em horas, mas a relação aqui embaixo está em minutos, nesse meu caso, eu teria aqui o alfa, ele seria igual a 120 quilômetros dividido por 120 minutos. Ou seja, independente do ponto que eu estivesse na minha reta, eu sempre estaria uma taxa de variação de um quilômetro por minuto, que são as unidades que eu estou fazendo. Então esse é o conceito de derivada, é a gente tentar entender como varia uma função em relação à outra, só que nesse caso aqui ficou super simples, porque a minha equação é constante ao longo do tempo.

**[05:09]** Só que se vocês olharem para um outro gráfico, eu poderia pegar um trecho não tão reto, uma estrada não tão boa, cheio de curvas e lomba, engarrafamento, e talvez a distância em função do tempo tenha sido alguma coisa assim. Não foi uma coisa tão reta, tão linear. Então vocês devem estar percebendo que aqui as taxas de variações não são iguais. Tem momentos onde eu estou andando mais rápido, por isso que a velocidade d, eu vou colocar aqui o d por t, tem momentos onde a velocidade está maior, porque eu estou conseguindo percorrer distâncias maiores no mesmo intervalo de tempo. Aqui no caso eu não poderia voltar, eu deveria ter feito de novo esse trecho aqui, porque eu não estou voltando. Eu só não estou subindo da mesma forma.

**[05:54]** Deixa eu só refazer, porque eu fiz meio rápido aqui, não faz muito sentido. Então aqui vão ter momentos onde eu estou andando mais devagar, aqui eu fiquei praticamente parado, e aqui eu voltei a andar rápido. Então as taxas de variações, elas são exatamente iguais a essa retinha que eu estou fazendo aqui. Seria a inclinação daquele ponto. E se vocês perceberem, se eu chamar a taxa de variação de uma função g, se eu vou dar um nomezinho g aqui para ela, ela também é função de x, porque para cada valor de x diferente, eu tenho uma taxa de variação diferente aqui do lado. Aqui nesse ponto eu tenho essa inclinação, aqui nesse ponto eu tenho essa inclinação, aqui eu teria essa inclinação.

**[06:39]** Isso aqui é uma derivada. Essa taxa de variação, a inclinação desse ângulo, é o que a gente vai tentar estudar. E aí para que serve isso? Qual que é a utilização de uma derivada? Nesse exemplo específico, eu poderia simplesmente olhar para a minha distância, e as derivadas representariam quão rápido eu estou, a minha velocidade naquele ponto. Tem pontos que como eu não tenho taxa de variação de distância por tempo, eu não estou andando, eu estou parado. E assim por diante. Tem pontos que eu estou andando muito rápido. Então nesse exemplo específico, eu poderia ter aplicado para analisar distâncias e tempos. Só que existem infinitas aplicações onde a gente poderia entender e estudar como essas relações, essas taxas lá se comportam.

**[07:26]** Aquele mesmo pesquisador que a gente estava comentando anteriormente falando sobre o café, o de física, por exemplo, que quer, sei lá, fazer algum tipo de alteração no tipo do material que está aqui, ele vai ver que a taxa de variação da temperatura do café em função do tipo de material ele altera. Ou se a gente aumentar o vento, por exemplo, ou a temperatura ao nosso redor, ele vai influenciar na temperatura ao longo do tempo de uma forma diferente. Então aqui estão as aplicações de taxas de variações. E é pegando esse conceito que a gente vai tentar na próxima aula estudar um pouquinho mais da matemática por trás dele. Se tem alguma forma da gente deduzir isso matematicamente. Mas lembre-se, o que importa mesmo é o conceito. Eu quero que vocês fiquem com isso. Que derivada é a taxa de variação no tempo. A diferença de uma derivada e de uma função é que a função ela representa como aquela variável se comporta em função da outra para qualquer ponto no tempo.

**[08:19]** E a derivada tem a diferença de que as taxas de variação da variável Y dependem também da variável X. Essa é uma outra função que a gente vai representar. Mas vamos entrar em detalhes disso na próxima aula.

---

← [Limites](../m02-calculo/da21-m02-a03-limites.md) · [A definição matemática de derivadas](../m02-calculo/da21-m02-a05-a-definicao-matematica-de-derivadas.md) →
