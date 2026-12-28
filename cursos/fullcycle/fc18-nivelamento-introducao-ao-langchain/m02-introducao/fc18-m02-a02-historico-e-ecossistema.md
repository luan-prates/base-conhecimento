---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Nivelamento: Introdução ao LangChain"
modulo: "Introdução"
aula: 2
titulo: "Histórico e ecossistema"
duracao: "06:33"
status: transcrita
conteudo_id: 16521
video_id: "08c80f97-9e80-4e67-a29e-726b362f9bb5"
temas: []
---

# Histórico e ecossistema

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Nivelamento: Introdução ao LangChain](../fc18-nivelamento-introducao-ao-langchain.md) › [Introdução](fc18-m02-introducao.md)

← [Introdução ao LangChain](../m02-introducao/fc18-m02-a01-introducao-ao-langchain.md) · [Principais recursos](../m02-introducao/fc18-m02-a03-principais-recursos.md) →

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente alinhou um pouco as nossas expectativas aqui, eu queria falar aqui rapidamente para você, porque isso aqui que a gente vai fazer, de forma geral, no nosso curso vai ser bem prático, mas eu quero que você entenda, pelo menos, de onde essa história de lang chain vem, para você ter uma visão geral. Então, o que a gente tem que entender, eu fiz uma timeline bem rápida, bem simples, para que você consiga entender. A lang chain começou a nascer Outubro de 2022, ela foi criada por Harrison Chase. Inclusive, você vai ter acesso a repositórios do próprio Harrison, de prompts e coisas desse tipo. Quando você usa o Hub, a gente já vai falar sobre isso. Em abril de 2023, foi tudo muito rápido. Pensa, em outubro de 2022, lançou. Em abril de 2023, gerou uma startup chamada LangChain. Ele teve um investimento de série A, tá?

**[00:56]** Somando esses investimentos, um atrás do outro, deu em torno de 35 milhões de dólares pra empresa. Em 2025, foi feito um investimento em série B de 100 milhões de dólares. O valor estimado hoje da Leng Chen é 1.1 bi, tá? Então, o que eu digo normalmente é, se você tem alguma dúvida se vale investir em lang chain para desenvolver aplicações, eu acredito que já dá para perceber que tem muita estrutura por trás do projeto, apesar de as bibliotecas e etc. serem open sources. Ou seja, de forma geral, é algo realmente confiável. Isso não significa que você vai querer sair utilizando o LengChain para tudo, porque não existe bala de prata, a gente já está cansado de saber. Em fevereiro de 2024, eles lançaram o LengSmith. O LengSmith, somente para você saber, é uma plataforma da LengChain focada muito em observabilidade, etc. A gente vai falar sobre o LengSmith daqui a pouco.

**[01:56]** E, em maio de 2025, eles lançaram o LengGraph Platform. Somente para você saber, existe um projeto para a criação e orquestração de agentes de uma forma bem determinista, que é chamada LengGraph. Faz parte do ecossistema da LengChain. E a LengChain, a empresa, lançou o LengGraph Platform. Legal? Então, é mais ou menos isso a timeline pra gente falar rapidamente da lang chain. Agora, o grande ponto de tudo isso é que o lang chain tem vários serviços. Alguns desses serviços são pagos, alguns desses serviços são open source que você pode ter acesso, tá? Então, somente pra você entender. O LangChain, ele tem um ecossistema bem grande e poucas pessoas conhecem todos esses recursos, tá? Mas, basicamente, ele tem o LangSmith, que é uma plataforma online, né? Então, você vai... É uma plataforma paga, você pode utilizar gratuito até alguns limites e tudo mais, mas é uma plataforma privada, né?

**[02:54]** onde ele foca muito em observabilidade e debugging de aplicações, ele vai te ajudar a monitorar suas aplicações em produção, ele vai conseguir avaliar a performance dos modelos que você está trabalhando, ele vai fazer também gerenciamento de custos, latência e tudo mais. Ou seja, é uma plataforma que você consegue ter as informações do que está acontecendo na sua aplicação. Então, Uma das formas de você trabalhar legal com observabilidade, entender o que está acontecendo com os seus agentes e tudo mais, é realmente trabalhar com a LangSmith. Novamente, é um serviço proprietário, mas você pode utilizar. Uma outra coisa que é importante você saber é que existe uma biblioteca chamada LangServe. Essa LangServe consegue fazer algo bem interessante no final das contas.

**[03:42]** que é você conseguir disponibilizar APIs padronizadas para os seus agentes. Então, isso ajuda demais dependendo do caso de uso que você tiver. Agora, o ponto é que existem também serviços hosted do LengthServe para você poder fazer deploy da aplicação com infra gerenciada, com escalabilidade e tudo mais. Outra coisa que existe, e é muito famoso, e muitas pessoas... É bem padrão do mercado, de forma geral, utilizar o framework chamado de Languagraph. O Languagraph é um framework para gerenciamento e orquestração de agentes de A. Ou seja, quando você consegue realmente criar agentes autônomos que conseguem tomar decisões, que conseguem seguir determinados fluxos através de grafos e tudo.

**[04:36]** e tudo mais. O grande ponto é que a Lengchen lançou o Lengraph Platform, ou seja, que dá uma infraestrutura para os seus agentes, você consegue trabalhar muito com estado, ou seja, Stateful Agents, ou seja, agentes que vão rodar em longa duração, com memória, inclusive gerenciar os workflows completos dos seus agentes. Então, o Lengraph Platform é uma plataforma da Lengchen também, dos serviços dele. Existe o Lengraph Studio, que é como se fosse uma IDE. Eu não gosto de chamar de IDE, mas ele trabalha como uma interface web, vamos dizer, para a gente fazer o gerenciamento de projetos com o Lengraph. Você pode rodar isso local. e você pode trabalhar online com isso, utilizando os serviços da LengChain ali de forma paga também. Se eu não me engano, quando você utiliza o LengGraph Platform, você também consegue plugar o LengGraph Studio e também utilizar o LengSmith. Eles têm algumas correlações, mas eu acho que não é o ponto aqui agora.

**[05:42]** E uma outra coisa que é super interessante para você saber, inclusive nesse projeto, a gente vai dar uma rápida demonstração, que é o LangChain Hub. Basicamente, ele é um catálogo, como se fosse um repositório, onde você consegue publicar, versionar, testar e baixar prompts e outros artefatos, porque progressivamente eles estão dando a possibilidade de você subir outras coisas. Então, é algo bem interessante, porque você consegue trabalhar ele integrado com o LangSmith, Ok? E você tem um playground para utilizar esse cara. E uma coisa interessante é que você consegue trabalhar com SDKs para dar um push ou um pull ali em determinado ponto. Então, o LangChain Hub é um outro serviço que você pode acessar e ter acesso a esse repositório.

---

← [Introdução ao LangChain](../m02-introducao/fc18-m02-a01-introducao-ao-langchain.md) · [Principais recursos](../m02-introducao/fc18-m02-a03-principais-recursos.md) →
