---
tipo: aula
curso: "Analista de Dados"
disciplina: "Modelos de Classificação e Regressão"
modulo: "Como os modelos de Machine Learning aprendem?"
aula: 19
titulo: "Entropia"
duracao: "08:17"
status: transcrita
conteudo_id: 1340
video_id: "7a8bbdad-72e7-4a55-8168-38353682c98d"
temas: []
---

# Entropia

[Analista de Dados](../../00-analista-de-dados.md) › [Modelos de Classificação e Regressão](../da22-modelos-de-classificacao-e-regressao.md) › [Como os modelos de Machine Learning aprendem?](da22-m02-como-os-modelos-de-machine-learning.md)

← [Como treinar um modelo de Softmax?](../m02-como-os-modelos-de-machine-learning/da22-m02-a18-como-treinar-um-modelo-de-softmax.md) · [Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a20-cross-entropy.md) →

Material: <https://drive.google.com/file/d/1pfnDNeOyuB_jqBEdOtAZCezj2LtaSwtt/view?usp=sharing>

## Transcrição

**[00:00]** Agora eu quero explicar para vocês um conceito que é um dos mais importantes no mundo do Machine Learning, que é a entropia. Talvez você já tenha ouvido falar em entropia na escola, na parte de física, ou mesmo quem estudou matemática, teoria da informação já ouviu falar desse conceito. Ele é um conceito que é extremamente útil para treinar modelos de classificação, vai ser muito útil para a gente conseguir construir a nossa função de custo aqui, só que ele também vai nos acompanhar em outros modelos de Machine Learning que a gente for aprender daqui para frente. Então essa é uma aula que eu sugiro que prestem bastante atenção, e sempre que vocês ouvirem esse termo entropia, voltem a ela no futuro para fixar bem os conceitos. E eu encontrei aqui uma forma de explicar entropia que é a que mais me agrada, porque eu acho que existem muitas formas e elas são um pouco confusas às vezes. E eu gosto de partir da explicação de entropia explicando o conceito de surpresa.

**[00:50]** Então eu criei aqui um experimento fictício, eu quero que vocês reflitam comigo mais do ponto de vista intuitivo do que entrando na matemática propriamente dita. Vamos supor que eu crie aqui três caixas e eu coloque em cada uma delas uma quantidade diferente de bolas azuis e bolas vermelhas. Vamos supor que essa caixa aqui, que é a caixa número 1, essa aqui é a número 2 e essa aqui é a número 3, na caixa número 1 eu venho aqui e tiro uma bola aleatoriamente. E eu quero refletir com vocês o quão surpreso vocês ficariam se a gente aleatoriamente pegasse uma bola azul. A gente não ficaria muito surpreso, porque a gente já sabe a priori que tem muito mais bola azul do que bola vermelha. Só que se a gente colocar a mão e tirar uma bola vermelha, a gente vai ficar muito mais surpreso. Então vocês podem perceber que o conceito de surpresa é proporcional ao inverso da probabilidade do evento.

**[01:37]** Ou seja, para eu ficar surpreso com o evento K, a probabilidade desse evento tem que ser baixa. Nesse caso, eu vou ter uma probabilidade, uma surpresa alta se eu tirar, por exemplo, uma bola vermelha, ou vou ter uma surpresa baixa se eu tirar uma bola azul. O problema dessa definição do conceito de surpresa é que se a gente plotar uma função inversa, uma pela outra, a gente tem o seguinte gráfico. Vou colocar aqui surpresa e probabilidade. Isso aqui tem uma indefinição. Quando eu faço o meu P tender ao infinito, a surpresa tende a zero, mas ela nunca se encontra no zero. A gente tem aqui uma assíntota, isso aqui vai até o infinito. E o mesmo vale para cá. Quanto mais eu aproximo do zero, nesse eixo X aqui, mais a minha surpresa vai para o infinito.

**[02:25]** Então, nesse caso, convém a gente transformar essa equação de surpresa em algo um pouquinho mais palpável, que tenha um gráfico aqui do lado que condiz um pouco mais com essa realidade da coisa. Então, se eu colocasse, por exemplo, a surpresa, em vez de ser 1 sobre P, eu colocar o log de 1 sobre P e plotar, ou seja, só aplicar o logaritmo disso, eu vou ter uma mudança de comportamento, que quando eu tiver probabilidade 1, a minha surpresa vai ser zero. E lembrem, probabilidades não vão para o infinito, elas sempre param no 1, tem 100% de alguma coisa. Então, com essa equação aqui, quando a probabilidade for igual a 1, a minha surpresa vai ser igual a zero. E quando a minha probabilidade for igual a zero, a minha surpresa vai ser indefinida.

**[03:13]** E isso aqui, principalmente por esse termo de cima aqui, justifica mais eu utilizar essa equação para a surpresa do que essa equação para a surpresa. Mas reparem que são muito parecidas umas com as outras. Se eu pegasse agora, no caso da segunda caixa, da caixa número 2 aqui, e tirasse uma bola azul, eu ficaria pouco surpreso, de certa forma, e se eu tirasse uma bola vermelha, eu ficaria não tão surpreso quanto se eu tivesse tirado uma bola vermelha na caixa número 1 aqui em cima. E do contrário aqui, eu ficaria com surpresa mediana em cada um deles. Justamente por isso, porque as probabilidades aqui são iguais. Então agora vamos supor, como que eu faço para calcular a surpresa média que eu teria a tirar uma bola de qualquer uma das caixas.

**[04:00]** Vamos começar com a caixa número 1, por exemplo. Eu teria que fazer a probabilidade de eu tirar uma bola daqui, que seria 6 por 7, vezes o log de 1 sobre 6 por 7. Por quê? É a probabilidade daquele evento vezes a surpresa daquele evento. E eu somaria com a probabilidade desse segundo evento, que é tirar uma bola 1 sobre 7, vezes o log de 1 dividido por 1 sobre 7. Então o que a gente estaria calculando ao fazer isso aqui? Eu estaria calculando qual a surpresa média que eu teria toda vez que eu fosse interagir com aquela caixa. Quanto de surpresa eu estaria tendo? Aqui em média eu estaria tendo pouca surpresa, e aqui eu estaria tendo bastante surpresa por conta desse termo aqui.

**[04:46]** Só que esse percentual, essa chance que eu tenho de ter essa surpresa, não compensa isso daqui. Então se vocês pararem e seguirem essa mesma lógica aqui, e calcularem a expectativa de surpresa para cada uma das caixas, vocês vão ter os seguintes resultados. Para a caixa número 1, usando essa equação de cima aqui, a gente chegaria a 0.41. Para a caixa número 2, a gente chegaria a uma surpresa média de 0.63. E para a última caixa, a gente chegaria a 0.69. Então reparem, isso que eu estou fazendo aqui, eu estou calculando a expectativa de surpresa que eu tenho ao tirar uma bola de cada uma das caixas. Eu ponderei a probabilidade de cada evento vezes o quão surpresa eu ficaria com cada um desses eventos.

**[05:33]** E exatamente isso é entropia. A entropia é a expectativa de surpresa que eu tenho ao lidar com algum evento. Então reparem que aqui a gente está calculando essa entropia em cima de um evento de uma distribuição de probabilidade. E notem, esse conceito se aproxima muito ao conceito da física, que é o conceito de bagunça. Onde eu tenho mais desordem? Na caixa de cima ou na caixa de baixo? Eu tenho na caixa de baixo, porque eu tenho maior confusão de elementos. Eu tenho uma quantidade igual de elementos vermelhos com a de elementos azuis. E na caixa de cima eu tenho pouca desordem. Ou seja, eu teria menos surpresa, porque por mais que eu ficasse muito surpreso ao tirar aquela pequeno valorzinho v ali, na grande maioria das vezes eu não ficaria tão surpreso assim. E no longo prazo, o elemento de cima tem menos desordem, ou seja, tem menos surpresa do que o elemento de baixo.

**[06:23]** Na teoria da informação existe uma outra definição de entropia, e talvez vocês tenham ouvido falar em outros lugares de outras definições, mas eu particularmente gosto muito mais dessa, porque eu acho mais simplista. Então, partindo desse princípio, eu posso definir a entropia como sendo o somatório da probabilidade do meu evento x vezes o log de 1 sobre a probabilidade do evento. Talvez vocês conheçam o conceito de entropia de uma outra forma, uma forma mais como essa, por exemplo, onde a entropia é menos o somatório de p vezes o log de p. Mas essas duas equações, essa equação de cima e essa equação de baixo, elas são iguais. Por quê? Porque eu poderia simplesmente fazer uma decomposição e aplicar alguns princípios dos próprios logaritmos.

**[07:12]** Então, o que eu teria aqui? O somatório de p, e aí a divisão de 1 sobre 1 sobre um outro logaritmo eu poderia separar, então seria log de 1 menos o log de p. Log de 1 é zero, eu ficaria só com somatório de p vezes o log de p, e esse sinal de menos aqui aplicaria aqui. Eu teria chego na mesma equação, essa e essa. Mas por que eu gosto de visualizar do ponto de vista de surpresa? Porque aqui, pensando nesse conceito da surpresa, a gente consegue ir de uma coisa que a gente tem que decorar, isso aqui em geral a gente teria que decorar, para algo que eu posso naturalmente derivar, para algo que eu consigo refletir, criar por mim mesmo. Então, guardem esse conceito, porque esse é um conceito muito importante para todo o caminho de vocês na parte de tratamento de modelos de classificação.

**[08:05]** Espero que tenha ficado claro esse conceito, acho que é o mais importante de todos, que eu gostaria que vocês saíssem desse curso com ele. Qualquer dúvida que tenha ficado em relação a ele, deixe nos comentários abaixo.

---

← [Como treinar um modelo de Softmax?](../m02-como-os-modelos-de-machine-learning/da22-m02-a18-como-treinar-um-modelo-de-softmax.md) · [Cross Entropy](../m02-como-os-modelos-de-machine-learning/da22-m02-a20-cross-entropy.md) →
