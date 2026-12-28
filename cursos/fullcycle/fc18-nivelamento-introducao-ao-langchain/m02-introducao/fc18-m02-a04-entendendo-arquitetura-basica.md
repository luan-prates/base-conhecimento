---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Introdução"
aula: 4
titulo: "Entendendo arquitetura básica"
duracao: "06:55"
status: transcrita
conteudo_id: 16523
video_id: "e24a04db-919a-4355-9430-7695ce855bef"
temas: []
---

# Entendendo arquitetura básica

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Introdução](fc18-m02-introducao.md)

← [Principais recursos](../m02-introducao/fc18-m02-a03-principais-recursos.md) · [Configurando ambiente de desenvolvimento](../m03-primeiros-passos/fc18-m03-a01-configurando-ambiente-de-desenvolvimento.md) →

## Transcrição

**[00:01]** Bom pessoal, então é o seguinte, estamos aqui no site LangChain.com, pelo menos no momento da gravação o site é assim, pode ser que na hora que você estiver vendo esse vídeo ele esteja diferente. Um ponto importante para você saber é que o LangChain basicamente nasceu como um projeto em Python, mas ele tem uma versão em Javascript que está sendo desenvolvida. Obviamente, quando a gente está falando a inteligência artificial, normalmente a gente sempre vai tender para ir para o Python. Acredito que, ao longo dos anos, essas coisas comecem a gerar SDK e bibliotecas para outras linguagens de programação. Hoje a gente já vê, por exemplo, até mesmo bibliotecas, SDKs de, por exemplo, MCPs e coisas desse tipo, desenvolvidos em .NET, em Go e em outras linguagens.

**[00:52]** Mas, de forma geral, o que a gente vai fazer a partir daqui é trabalhar, nesse caso, com o Python. Então, o Python vai ser a nossa linguagem padrão, é onde você vai ter as melhores bibliotecas, as coisas mais completas, o ecossistema de dependências fantástico, porque, por padrão, todas as empresas e todos os projetos open source priorizam fortemente o Python. Então, você tendo o LangChain aqui, você pode ir aqui nas Docs, e nas Docs você pode perceber que tem o LangGraph, LangSmith e LangChain. Nesse caso aqui, a gente vai para o LangChain, tá? Quando a gente tem olhando aqui o LangChain, de forma geral, você vai perceber que ele tem algumas camadas aqui, tá? Então, no final das contas, você vai perceber que Em relação à arquitetura, ele parte ali do LangChain, que é open source, tem o LangRef, que é para parte de agentes, utilizando o LangChain, que também é open source, e a gente tem diversos componentes, muitos componentes mesmo, que eles são de integração com LangChains, inclusive a gente vai utilizar componentes aqui nesse nosso curso.

**[02:07]** Agora, Lengraph Platform para fazer deployment e LengSmith são plataformas comerciais. De forma geral, você pode criar contas, tem planos free tiers e coisas desse tipo, mas é importante você saber o que é open source e o que não é open source. Então, um ponto importante para vocês saberem, em langchain, a parte de semantical versioning deles é um pouco diferente. Normalmente, a gente considera um software que está em uma release estável a partir da versão 1.0, tá? No caso da langchain, eles utilizam o 0 antes, tá? Então, a primeira vez que eu vi o langchain, eu falei, cara, esse projeto aí, ele nem tem versão estável ainda, porque ele começa com o 0, né?

**[02:56]** mas, na real, não é. Então, você vai perceber que, pelo menos no momento em que a gente está gravando esse curso, a gente está na versão 0.3, tá? E houve mudanças consideráveis entre a versão 0.2 e 0.3. Eu acho que o maior problema, na real, hoje em dia, quando a gente está falando em desenvolver com lang chain, é que tem muita coisa que eles chamam de deprecado, vamos dizer assim, né, que está depreciado e que simplesmente você não vai conseguir utilizar. E eles têm também partes, quando você trabalha com o LinkedIn, que é chamado de legacy, ou seja, funciona, mas a sua recomendação é de você mudar para as versões, vamos dizer assim, mais modernas, tá? Então, Toda vez que você vai ver exemplos na internet, buscar tutoriais e coisas desse tipo, é muito, mas é muito comum mesmo você ver tutoriais e coisas desse tipo utilizando bibliotecas ou pedaços ou alguma coisa assim de versões mais antigas da lang chain. Então, sempre verifique qual versão que você está trabalhando, tá? Isso aí tem muitas pegadinhas, eu já caí nisso pra caramba.

**[04:12]** Uma dica também que eu vou dar para você é o seguinte, você desenvolvendo aplicações com o LandChain, utilizando inteligência artificial, ou seja, você está ali no seu GitHub Copilot, no curso Winsurf, Gemini, não interessa, tá? Muitos desses modelos, eles são muito treinados com informações, de versões mais antigas. Então, vai ser muito comum, se você pedir para ele desenvolver algum software, ele vai sempre tender a trazer algumas bibliotecas antigas. Eu fiz diversas experiências para desenvolver aplicações usando o LangChain, eu baixei documentação otimizada, eu baixei um monte de dados de contexto para que, no momento que eu estava desenvolvendo, utilizando o IA, eu garantisse que ele não iria implementar coisas que estivessem depreciadas ou fossem legados. Mas, ainda assim, eu vi o meu agente programando trazendo coisas antigas. Então, tome muito cuidado, sempre verifique se aquele recurso, se aquela importação que você está fazendo, ele vem da versão mais recente. O que eu estou trazendo aqui para vocês, inclusive, é que existem coisas de versões mais antigas que são inclusive mais fáceis de você trabalhar, por exemplo, a parte de memória, de buffer e coisas desse tipo, sliding window, antes era mais fácil, tem coisas agora que são mais verbosas, mas acabou ficando mais flexível. Então, somente essa pegada aqui para vocês conseguirem entender, tá? Então...

**[05:52]** Tomem cuidado, sempre deem um double-check para que vocês consigam trabalhar com as últimas versões, porque muita coisa está ficando depreciada e está sendo chamada de legacy, tá? Então, essa que é a ideia aqui para a gente trabalhar, tá? Existem alguns guias aqui de tutoriais, como começar e etc. e tudo mais, mas a gente não vai seguir esse guia. Eu criei alguns exemplos bem claros aqui para a gente poder iniciar com o LangChain basicamente do zero, fazendo as principais operações que, de forma geral, você faria para desenvolver uma aplicação que se integra com inteligência artificial. Então, é uma forma de você colocar o pé na areia, pé na água, na realidade, e ir sentindo, e aos poucos ir trabalhando. Ou seja, é um bom ponto de partida aí pra você. Fechou? Então vamos nessa, porque no nosso próximo vídeo a gente já vai começar colocando a mão na massa. Fechou? Então vamos nessa.

---

← [Principais recursos](../m02-introducao/fc18-m02-a03-principais-recursos.md) · [Configurando ambiente de desenvolvimento](../m03-primeiros-passos/fc18-m03-a01-configurando-ambiente-de-desenvolvimento.md) →
