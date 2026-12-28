---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Data loading e RAG"
aula: 2
titulo: "Chunking"
duracao: "06:50"
status: transcrita
conteudo_id: 16547
video_id: "82cb467b-3f2d-4ce2-8783-307b5cced9b5"
temas: []
---

# Chunking

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Data loading e RAG](fc18-m07-data-loading-e-rag.md)

← [Introdução a Data Loading e RAG](../m07-data-loading-e-rag/fc18-m07-a01-introducao-a-data-loading-e-rag.md) · [Data loading com o WebBaseLoader](../m07-data-loading-e-rag/fc18-m07-a03-data-loading-com-o-webbaseloader.md) →

## Transcrição

**[00:01]** E, pessoal, o lance é o seguinte, tá? Uma vez que você consegue entender essa ideia, como eu disse, não é algo trivial, né? nós começamos a cavar um buraco que é bem fundo. E um dos buracos que é bem fundo, mas é algo que a lang chain nos ajuda muito e acaba sendo extremamente fácil trabalhar dessa forma, é o seguinte. Vamos imaginar que eu tenho um PDF. Esse PDF aqui tem mil páginas. Imagina pegar e gerar um único vetor de mil páginas. Imagina na hora que eu vou fazer uma busca e ele vai trazer aquele PDF de mil páginas, eu colocar mil páginas aqui nesse meu contexto. Então, isso aí acaba complicando bastante.

**[00:54]** Então, como que normalmente a gente trabalha aqui nesses casos? A gente trabalha da seguinte forma, a gente utiliza uma técnica que é chamada de chunking. O que o chunking, no final das contas, acaba fazendo aqui para mim? O chunking pega um documento PDF, por exemplo, de 1.000 páginas, ele vai pegar esse PDF de 1.000 páginas, e ele vai separar essas minhas mil páginas aqui em, por exemplo, um conjunto de mil tokens. Então, o que acontece? Se eu separo isso e faço chunking aqui com 1.000 tokens, significa que depois que eu faço esse cara, eu não vou ter mais um documento de 1.000 páginas. Eu posso ter 500 documentos pequenos aqui para mim. E cada documento desses aqui, adivinha o que vai acontecer? Esses documentos vão ser o quê? Um registro no banco de dados.

**[02:15]** Então, na hora que eu for fazer minha busca semântica, eu não vou buscar mais por um PDF, eu vou buscar por pedaços de PDF que façam mais sentido naquela minha busca. Qual que é um dos problemas de se fazer isso? Vamos imaginar que na hora que eu estou cortando isso aqui com tokens ou alguma coisa, eu tenha o seguinte. Eu posso colocar assim, imagina que a frase original É a seguinte, o valor do produto é mil, tá? Mas, dependendo, o valor é gratuito. Uma frase esquisita aqui, mas tudo bem. E aqui continua a frase. Aí o que acontece? Eu faço uma busca e falo, qual é o valor do produto?

**[03:12]** E aí, vamos imaginar qual o valor, vou até colocar, o valor é mil, dependendo do valor, o produto é gratuito. O que acontece? O que acontece aqui é o seguinte, vamos imaginar que na hora que ele está fazendo esse token aqui, é feito um corte, e o corte vai dar exatamente aqui. vai responder para mim apenas esse pedaço. Ele vai continuar aqui. Então, o que vai acontecer? Eu vou perguntar qual o valor do produto e vai aparecer que o produto é gratuito. E eu perdi aquele contexto anterior porque ele não entrou como dado na minha busca. Ou seja, ele está perdendo uma parte que é importante desses documentos.

**[04:11]** Então, para evitar essa perda de contexto, pelo menos no início, a gente tem um conceito que a gente chama de overlap. O que é o conceito de overlap? O conceito de overlap é o seguinte, eu vou cortar o documento em mil tokens, mas eu vou ter um overlap de 100. O que isso significa? Significa que, mesmo na hora de eu fazer o meu embedding aqui, além de eu pegar os meus tokens que eu estou pedindo para ele cortar, ele pega 100 tokens anteriores ao corte que eu pedi.

**[05:03]** Então, eu garanto, pelo menos, que eu não perca o início ou um pedaço que pode ser importante de documento. Imagina que eu peguei o documento 1, 2, 3, 4, daí peguei o 6, entre o 4 e o 6 faltou o 5, e o 5 é onde falava o valor de fato. Então, eu consigo pegar os dados um pouco anteriores do documento 5 e eu não perco totalmente o contexto. Então, overlap é uma margem de segurança para evitar problemas dessa forma. Isso significa que ele vai resolver o problema? Não. Um outro ponto importante é, quanto mais tokens você coloca, maior o contexto, mais você consegue trabalhar. Obviamente, quanto maior o overlap, menor o seu risco também. Mas quanto mais tokens, mais overlap, mais dados eu estou colocando no contexto, mais caro fica pra mim, maior a latência, vai depender de muita coisa. Então, a quantidade de tokens, a quantidade de overlap ali que você vai trabalhar, você vai ter que testar muito, tá? Não existe um valor fixo, tá? Normalmente tem muita gente que trabalha com 800, 1.000, 1.500, overlap de 200, 250, então vai depender muito do tipo de documento, tamanho e coisas desse tipo, tá? Então...

**[06:17]** Essa que é a ideia de chunking. E, sem isso, fica quase que inviável você conseguir fazer a ingestão de dados no banco de dados, sem cortar esses documentos em documentos pequenos, porque, senão, não adianta eu colocar um livro inteiro aqui de informações, porque vai sair caro, vai encher a minha janela de contexto e, no final das contas, às vezes, eu nem precisava de todas as informações. Fechou? Então era isso que eu queria trazer aqui pra gente sobre chunkings e agora a gente vai finalmente colocar a mão na massa.

---

← [Introdução a Data Loading e RAG](../m07-data-loading-e-rag/fc18-m07-a01-introducao-a-data-loading-e-rag.md) · [Data loading com o WebBaseLoader](../m07-data-loading-e-rag/fc18-m07-a03-data-loading-com-o-webbaseloader.md) →
