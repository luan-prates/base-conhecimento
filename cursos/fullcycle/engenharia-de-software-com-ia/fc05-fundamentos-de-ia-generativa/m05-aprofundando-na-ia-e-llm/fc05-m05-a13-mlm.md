---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Fundamentos de IA Generativa"
modulo: "Aprofundando na IA e LLM"
aula: 13
titulo: "MLM"
duracao: "05:18"
status: transcrita
conteudo_id: 16384
video_id: "94ec6528-c0ff-4bfe-a9aa-0a0db45fd1ad"
temas: []
---

# MLM

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Fundamentos de IA Generativa](../fc05-fundamentos-de-ia-generativa.md) › [Aprofundando na IA e LLM](fc05-m05-aprofundando-na-ia-e-llm.md)

← [Pré treinamento](../m05-aprofundando-na-ia-e-llm/fc05-m05-a12-pre-treinamento.md) · [Fine Tuning supervisionado](../m05-aprofundando-na-ia-e-llm/fc05-m05-a14-fine-tuning-supervisionado.md) →

## Resumo da plataforma

### MLM e predição por lacunas
Masked Language Modeling substitui parte dos tokens de uma sequência por máscaras e treina o modelo para reconstruir os termos ausentes. Diferentemente do CLM, já referenciado anteriormente, a previsão não acontece apenas no próximo token, mas em posições internas da frase. Isso muda o objetivo do treinamento: em vez de continuar uma sequência, o modelo aprende a inferir palavras faltantes a partir do contexto ao redor.

### Contexto bidirecional
O ponto central do MLM é o uso de contexto bidirecional. Como a palavra mascarada fica no meio da sequência, o modelo pode usar tanto os tokens anteriores quanto os posteriores para fazer a predição. Em uma frase como `O [MASK] hoje está muito azul`, a inferência depende do que vem antes e depois da máscara, o que favorece tarefas em que entender o sentido global importa mais do que gerar texto token a token.

### Máscaras parciais no treinamento
O mascaramento não cobre a frase inteira, porque o modelo ainda precisa de contexto suficiente para inferir o conteúdo ausente. Um procedimento típico é mascarar cerca de 20% das palavras de forma aleatória durante o pré-treinamento. Esse equilíbrio preserva informação contextual e, ao mesmo tempo, cria dificuldade suficiente para que o modelo aprenda relações semânticas e sintáticas úteis.

### Aprendizado por comparação com o alvo
Depois de prever os tokens mascarados, o modelo compara sua saída com os valores esperados e ajusta pesos e vieses por backpropagation. A mecânica de otimização é a mesma já usada em outras redes neurais profundas; o que muda aqui é a tarefa de treinamento. O sinal de erro vem da diferença entre a palavra prevista e a palavra original escondida pela máscara.

### Por que MLM é forte em compreensão
Retomando a distinção entre modelos voltados a continuação de sequência e modelos voltados a inferência contextual, o MLM tende a ser melhor em compreensão de texto do que em geração livre. Ele aprende a detectar pistas distribuídas ao longo da frase e a reconstruir significado mesmo com partes faltando. Isso o torna especialmente adequado para classificação, busca semântica e outras tarefas em que interpretar contexto é mais importante do que produzir uma resposta longa token por token.

### Limitação para geração de texto
Gerar texto fluentemente exige modelar a dependência causal entre os tokens já produzidos e o próximo token a ser emitido. Como o MLM foi treinado para preencher lacunas com acesso aos dois lados da sequência, seu objetivo não coincide com o fluxo natural de geração autoregressiva. Por isso, arquiteturas como BERT, que usam MLM, se destacam em entendimento de linguagem, mas não são a escolha natural para chatbots gerativos.

### Intuição prática de leitura
Uma boa intuição é pensar em leitura seletiva de documentos. Ao procurar textos sobre um assunto, o leitor costuma bater o olho em palavras-chave espalhadas no meio do conteúdo para decidir rapidamente se aquele documento trata do tema desejado. O MLM aprende um comportamento análogo: usa fragmentos contextuais distribuídos na sequência para inferir significado e identificar de que assunto o texto trata.

### Pré-treinamento sem supervisão externa
Tanto o CLM quanto o MLM se encaixam em pré-treinamento sem supervisão externa, ou unsupervised, porque o próprio texto fornece o alvo de aprendizado. No CLM, remove-se o próximo token esperado; no MLM, escondem-se alguns tokens internos com máscaras. Em ambos os casos, não é necessário um anotador humano rotulando exemplos manualmente, porque o corpus já contém a informação que o modelo precisa para aprender.

## Transcrição

**[00:00]** Bom pessoal, agora que eu já expliquei pra vocês como funciona a CLM, eu vou falar de uma outra. Ela vai ser muito mais simples e muito mais rápida, então essa aula vai ser super curtinha. Porque como eu já expliquei a CLM, elas são parecidas, só mudam uma estratégia. Então eu não preciso te explicar tudo que eu acabei de te explicar. Vamos lá, a próxima que eu tenho pra te falar é a MLM, que é a Masked Language Modeling. Essa MLM, ela vai ter ali um modelo que ele faz uma coisa diferente. Em vez dele olhar da esquerda para a direita e tentar entender qual a próxima palavra que ele vai gerar, ele vai fazer o seguinte, ele vai olhar bidirecionalmente, beleza? Então ele não está olhando mais só para frente, ele consegue olhar para trás e para frente. E aqui olhando bidirecionalmente, como é que a gente faz isso? A gente faz uma máscara faltando palavras no meio, não só no final.

**[00:56]** E daí com isso ele vai precisar preencher as lacunas. Ele não vai olhar só... Olha... O céu está azul. O céu hoje está cinza. Você, por exemplo, vai colocar... O céu... Não põe está? Hoje... Não, perdão. Eu comi nas frases aqui. Hoje... O céu hoje está muito azul. Precisa ser um pouquinho maior para conseguir fazer o exemplo. Hoje eu ia fazer besteira. O céu hoje está muito azul. Você pode colocar, então, por exemplo... O... Máscara... Hoje está muito azul. Tá no meio. Ou o máscara hoje está máscara azul. Um exemplo. Você pode colocar ele desta forma. Então a máscara ela vem no meio do texto. Então essa informação mascarada no meio faz com que ele olhe para ambos os lados. E olhando para ambos os lados é totalmente diferente do que a gente tinha falado do outro modelo. Tá vendo que o outro modelo ele tá calculando só pra frente? Esse modelo ele tem um modelo de cálculo bidirecional. Que vai ajudar ele a pensar um pouquinho diferente, tá bom?

**[01:56]** Então, um cara que faz isso, o Bert, por exemplo, e qual que é a ideia que a gente faz aqui? Nessa ideia de mascaramento, 20% das palavras eu vou mascarar. Eu não vou mascarar tudo. Então, por exemplo, o exemplo que eu dei aqui pra vocês foi um exemplo hipotético. Eu não vou mascarar 50% da frase, pelo amor de Deus. Eu mascaro ali 20% das palavras aleatoriamente durante o treinamento e deixo ela ir atrás disso. e depois você faz a coisa muito parecida, você coloca qual era o esperado e deixa ela processar, depois que ela processa ela vai bater um com o outro e vai fazer a sua organização de pesos e vieses e com isso ela vai fazer um peg bag propagation e melhorar a sua inteligência, beleza? Qual que é o benefício desse modelo?

**[02:43]** Por ele usar o contexto bidirecional, ele vai considerar tanto que vem antes do que vem depois. E depois disso, ele vai ser ótimo pra, por exemplo, compreensão de texto. Ele tem muito mais facilidade de entender o que tá vindo e não tão bom pra geração de texto. Ele não é uma coisa muito de geração. Ele é ótimo pra entender contexto. porque ele consegue pegar coisas faltando e entender onde você quer chegar com aquilo. É muito mais difícil para ele gerar uma conversa, porque a conversa tem sim relação da palavra anterior muito mais forte do que fechar lacunas. Você não vai começar uma conversa quando a gente está pensando em estruturar uma frase, pensando em palavras e depois em tampar essas palavras. É igual para o modelo de Machine Learning. Então, ali ele está olhando como que ele vai fazer esta atividade de formas diferentes. Uma delas é, eu vou fazer só linear para frente e vou começar a construir frases. Isso é o jeito como a gente pensa para a construção de frases. Outra coisa é como que eu consigo interpretar um texto. Então, se eu falasse para você, olha, busca para mim aí documentos sobre tal assunto. Possivelmente o seu olho, na hora que você estivesse olhando, ia bater. Putz, é...

**[03:50]** algumas palavras-chave ali no meio do documento pra saber se aquilo ali é o assunto. Aí depois você lê com calma e fala, putz, é esse assunto mesmo, não é assim que a gente faz? Então é muito parecido com isso. Eu tô tentando trazer de um jeito que facilite a nossa compreensão aqui pro nosso dia-a-dia. Então é mais ou menos isso, tá? Ele vai pegar frases, lacunas, fechou as lacunas, com base nesse fechamento de lacunas, ele consegue compreender se ele tá falando de assunto A, assunto B e assim por diante. Então é o MLM e ele é muito bom pra isso, tá bom? Esse cara, ele é sem supervisão e ele consegue dentro do próprio texto, esses dois caras na verdade, quando a gente tá falando, ele é um treinamento sem supervisão, você não precisa ter alguém lá supervisionando eles. Dentro do próprio texto, você consegue preparar ele pra realizar essa tarefa. Então no CLM você vai remover a última palavra e deixar que o modelo faça a previsão.

**[04:41]** E no MNM você vai colocar uma máscara que vai tampar algumas e deixar aquele adivinha. Então aqui você não precisa de um rótulo externo para ambos os modelos e nem você precisa de alguma pessoa ali acompanhando, você pode deixar ele rodando. E o processo de aprendizado aqui então ele é auto-organizado, ele não precisa ser supervisionado. Então quando você estiver olhando sobre esses carinhas eles vão aparecer normalmente com o nome unsupervised, que significa que ele não é supervisionado por um humano, ele consegue tocar a vida sozinho. Beleza? Esses são os dois principais modelos que eu tinha pra combinar com vocês pra explicar sobre o pré-treinamento. Já já a gente volta pra falar de Fine Tuning. Um abraço!

---

← [Pré treinamento](../m05-aprofundando-na-ia-e-llm/fc05-m05-a12-pre-treinamento.md) · [Fine Tuning supervisionado](../m05-aprofundando-na-ia-e-llm/fc05-m05-a14-fine-tuning-supervisionado.md) →
