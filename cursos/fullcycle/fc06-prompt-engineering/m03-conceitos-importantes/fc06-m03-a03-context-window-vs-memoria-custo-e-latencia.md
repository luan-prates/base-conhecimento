---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Conceitos importantes"
aula: 3
titulo: "Context Window vs memória, custo e latência"
duracao: "06:07"
status: transcrita
conteudo_id: 16598
video_id: "6a951bc4-3855-4bd4-b42c-34e1f1778233"
temas: []
---

# Context Window vs memória, custo e latência

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Conceitos importantes](fc06-m03-conceitos-importantes.md)

← [Context Window para Prompt Engineering](../m03-conceitos-importantes/fc06-m03-a02-context-window-para-prompt-engineering.md) · [Janela de contexto vs parâmetros](../m03-conceitos-importantes/fc06-m03-a04-janela-de-contexto-vs-parametros.md) →

## Resumo da plataforma

### Reprocessamento iterativo dos tokens
A janela de contexto já foi definida anteriormente; o ponto novo aqui é o custo interno de usar esse espaço. Durante a geração, o modelo não olha apenas para o último token isoladamente: ele reconsidera a sequência disponível para prever o próximo token. Retomando a frase "Go é...", ao gerar "rápida" e depois "eficiente", o modelo passa a trabalhar com um contexto que cresce a cada iteração. Isso faz cada novo token depender de um processamento sobre o histórico acumulado, e não apenas sobre a última palavra gerada.

### Ordem de complexidade O(n²)
Esse comportamento leva a um custo computacional que pode crescer na ordem de O(n²) em relação ao tamanho do contexto considerado. A intuição é simples: quanto mais tokens existem, mais relações entre eles o modelo precisa avaliar, e esse trabalho se repete ao longo da geração. Por isso, aumentar contexto não afeta apenas o limite máximo suportado; afeta também o volume de computação necessário para produzir cada resposta. Janela grande amplia capacidade, mas também amplia o custo operacional de usá-la.

### Memória, custo e latência como consequência direta
Mais contexto implica mais memória consumida durante o processamento, porque o modelo precisa manter e manipular mais informação ao longo da inferência. Esse aumento de memória se converte em custo de infraestrutura e, em serviços pagos por uso, também pressiona o custo por chamada. Ao mesmo tempo, o processamento de mais tokens aumenta o tempo até a resposta, elevando a latência do sistema. Retomando o cenário da aplicação, adicionar contexto sem critério faz o sistema gastar mais, demorar mais e escalar pior.

### Cache interno e cache miss
Caching já foi apresentado antes; aqui importa entender seu limite dentro do próprio processamento do modelo. Quando uma sequência de tokens já foi processada e pode ser reaproveitada, parte do trabalho é evitada, reduzindo reprocessamento desnecessário. Isso não resolve o problema por completo, porque muitas sequências novas ou ligeiramente diferentes geram cache miss e exigem computação adicional. Em aplicações reais, pequenas variações no prompt, no histórico ou na geração já bastam para diminuir bastante o reaproveitamento.

### Cada token conta no desenho do prompt
A consequência prática é que token não é apenas espaço ocupado na janela: ele também representa trabalho computacional recorrente durante a geração. Por isso, o objetivo de Prompt Engineering não é simplesmente colocar o máximo de contexto possível, mas obter a melhor resposta com a menor quantidade de tokens necessária. Essa lógica explica por que técnicas como truncamento, sumarização, caching e batch prompting existem: elas atacam diretamente memória, custo e latência. Eficiência de prompt é, portanto, uma decisão de engenharia, não apenas de redação.

### Modelo certo para a tarefa certa
Retomando a escolha de modelo já discutida antes, o critério não é usar sempre o modelo com maior capacidade, mas o mais adequado ao problema. Se a tarefa é simples, usar um modelo maior ou com contexto excessivo pode introduzir custo e latência desnecessários sem ganho proporcional de qualidade. A decisão correta equilibra complexidade da tarefa, volume de contexto exigido e restrições operacionais do sistema. Em engenharia de software, isso significa evitar superdimensionamento do modelo da mesma forma que se evita superdimensionar infraestrutura.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu revisitei rapidamente aqui com você o conceito de janela de contexto e limite de tokens que você tem aqui nos seus modelos. E eu também falei que não é porque eu tenho bastante janela de contexto que significa que o meu modelo é maior ou menor. O importante que a gente tem que entender é como que o modelo, no final das contas, acaba trabalhando por baixo dos panos aqui. Então, uma coisa que eu queria trazer e deixar sempre bem claro aqui para vocês É o seguinte, deixa eu aumentar o zoom para ficar mais claro. Toda vez que você está pensando em janela de contexto, vamos imaginar aqui esse gráfico, esse eixo Y, imagina que eu tenho a minha janela de contexto, mas esse meu gráfico X pode ter diversas variáveis ou opções que você pode colocá-lo nesse momento, que é memória, custo e tempo de processamento.

**[00:58]** Por que eu estou dizendo isso? Todas as vezes que eu for enchendo a minha janela de contexto, mesmo que eu não exceda, você vai perceber naturalmente que o modelo vai precisar usar mais memória. Segundo ponto, se ele usa mais memória, eu tenho mais custo, porque eu vou precisar de mais placas, mais memória, o que tem isso custo. E, obviamente, que quanto maior, mais contexto eu utilizar, maior vai ter o tempo para eu processar toda essa informação. Uma coisa que é importante que vocês consigam entender claramente é que, internamente, o modelo avalia a relação de todos os tokens para a gente. Então, o custo computacional chega a bater O de n². Isso vai sendo exponencial. Por que acontece? Toda vez que eu coloco assim, o gol é Imagina que eu tenho essa frase que eu acabo colocando aqui para o meu modelo, certo? Então, eu coloco assim, ó, a linguagem Go é... Vou colocar aqui.

**[02:12]** O que o modelo, no final das contas, vai fazer? Ele vai pegar todos esses tokens e, baseado com todos esses tokens juntos, ele vai tentar prever qual é o próximo. E daí, quando ele vai tentar prever qual é o próximo, o que acontece? Ele vai prever que, por exemplo, o Goal É pode ser rápido. Ele pode trazer. Beleza. Aí, o que pode acontecer no próximo caso? Ele vai pegar todos esses tokens de novo e pode colocar Eficiente. Estou dando um exemplo. Então, o que acontece? Ele começa com esses três tokens. Obviamente, um token não é uma palavra, necessariamente, mas vamos fingir, nesse caso, que é uma palavra por completo. Quando eu coloco o goal é, ele vai tentar trazer o próximo token para rápido, por exemplo. E, quando ele for para a próxima iteração, ele vai pegar agora o goal é rápido e ele previu o próximo token, que é o E. Depois disso, o que ele pode fazer? Ele pode chegar e ele vai pegar todos esses tokens novamente, reprocessar para pegar o eficiente. Então, você consegue entender que para cada token que você acaba trabalhando, ele reprocessa tudo novamente. E isso gera um custo enorme, memória enorme. Obviamente, né, pessoal, que...

**[03:38]** só para dizer e tentar deixar claro também, não é porque a gente está trabalhando dessa forma que o modelo vai fazer isso o tempo todo. Por quê? Porque ele trabalha com o cache também. Então, toda vez que ele vê o Go é rápido e eficiente, isso aí provavelmente vai entrar num cache. Quando ele vê esse conjunto de tokens juntos, ele não precisa reprocessar tudo novamente. Mas, novamente, galera, muita coisa bate em cache miss, ou seja, tem muita coisa, muita informação da forma como ela é gerada, da forma como os tokens são gerados e tudo mais, não vai ser cacheado. Então, a gente tem que lembrar que cada token acaba contando. E, obviamente, que se você sabe disso, que gasta mais memória, que tem mais custo e mais tempo de processamento, No final das contas, isso vai afetar quem? Você. O seu sistema. Vai afetar diretamente você. Então, a grande regra, de forma geral, que você tem que pensar na parte de Prompt Engineering é como que eu consigo ter a melhor resposta com a menor quantidade de tokens a ser utilizada, tá? E isso não é simples, tá? Tanto que a gente vai ver que nós temos diversas formas, inclusive, de testar inclusive qual é o melhor prompt com o menor tamanho para ter o resultado que a gente trabalha. E a gente vai poder fazer isso e a gente vai ver, inclusive, pontos bem parecidos aqui ainda nessa disciplina. Então, é importante que você entenda que toda vez que eu estou falando em janela de contexto, tokens, eu estou falando em custo, tempo e processamento. Se você quer trabalhar bem com prompt engineer e não tiver isso em mente o tempo todo, às vezes você vai...

**[05:28]** fazer com que a empresa ou o software que você trabalhe vai ter um custo muito mais elevado, vai ter uma latência muito maior para responder e, por isso, é importante a gente relembrar esses aspectos. E, novamente, utilize o modelo certo para a tarefa certa. Cada modelo tem uma especialidade e cada modelo, às vezes, para resolver um problema simples, você não precisa de uma bazuca para matar uma formiga. Então, é esse aspecto que a gente tem que levar em conta. Fechou? Mas, temos mais coisas por aí que a gente tem aí que rever. Então, vamos nessa!

---

← [Context Window para Prompt Engineering](../m03-conceitos-importantes/fc06-m03-a02-context-window-para-prompt-engineering.md) · [Janela de contexto vs parâmetros](../m03-conceitos-importantes/fc06-m03-a04-janela-de-contexto-vs-parametros.md) →
