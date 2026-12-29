---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Trace"
aula: 4
titulo: "Configuração do OpenTelemetry"
duracao: "11:02"
status: transcrita
conteudo_id: 1240
video_id: "76577e8b-e0eb-4e38-a1a0-757a4c7a3ca9"
temas: []
---

# Configuração do OpenTelemetry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Trace](dp19-m03-instrumentando-trace.md)

← [Conceitos básicos de Tracing](../m03-instrumentando-trace/dp19-m03-a03-conceitos-basicos-de-tracing.md) · [Instrumentação Básica](../m03-instrumentando-trace/dp19-m03-a05-instrumentacao-basica.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então pessoal, agora que vocês entenderam os conceitos, vamos começar aqui a instrumentação. Da mesma forma que a gente fez com as métricas, eu tenho também dois conceitos-chave que estão relacionados ao OpenTelemetry aqui para a gente implementar o Tracing, que é o conceito do Exporter e o conceito de Provider. Eu já expliquei isso lá na aula de métricas e o conceito aqui é basicamente o mesmo, mas vamos revisar aqui. Primeira coisa, o que é o provider? O provider é o gerenciador de instrumentação. O provider é utilizado para especificar aqui qual é o pilar da observabilidade, qual é o tipo de informação que eu vou instrumentar aqui na minha aplicação.

**[00:51]** No caso aqui, a gente vai trabalhar com um provider de tracing. Mas eu tenho aqui, deixa eu botar aqui a tela. Então, aqui, o provider, ele vai representar aqui, na verdade, nesse momento, o trace. Mas eu tenho também o provider de métrica e eu tenho também o provider de logs. O conceito de provider é esse. O provider especifica qual é o tipo de dado de observabilidade que eu vou trabalhar nesse momento. Aqui a gente vai trabalhar com três imagens, a gente já trabalhou com métrica e no próximo capítulo a gente vai ver também sobre log. Novamente, como eu falei no capítulo de métrica, para saber como é que está a implementação disso na linguagem que você está utilizando, você vai dar uma olhada aqui em Open telemetry aqui ó Open telemetry.io e para você saber se o provider que você quer utilizar como é que tá o status de implementação dele você vai entrar aqui ó no Open telemet.io, vai entrar aqui na linguagem e você consegue ver como é que está a implementação desse provider.

**[02:09]** Inclusive aqui ele mostra, aqui na verdade ele mostra um quadro geral. Eu vou até colocar esse link aí embaixo na plataforma para você acompanhar. Se você olhar aqui, ó, em C++, está tudo em stable. Tanto o provider de trace, de métrica e de log. Em C Sharp, eu tenho também todos em stable. Erlang tem stable, trace, métrica está em desenvolvimento e log está em desenvolvimento. Em Go, está aqui stable, stable e log está como beta. E por aí vai, tem aqui todas as linguagens. O Python, que é o que a gente vai utilizar, o Trace, ele está como stable. Então, tranquilo, a gente não vai ter problema nenhum aqui na implementação. Ah, Fabrício, mas você vai mostrar aqui em Python e tal, pô, eu trabalho com .NET, trabalho com C-Sharp.

**[02:58]** Não tem problema. Entende aqui o conceito, entende aqui como eu fiz essa instrumentação como é que eu criei o três como é que eu criei ali o spam Qual foi ali o requisito que eu coloquei o qual foi o motivo que eu criei ali o spam a motivação de ter criado ali o spam naquele momento na o momento que eu botei ali um atributo e por aí vai, porque você implementar depois isso em outras linguagens vai ser muito tranquilo, é só seguir aqui a documentação da linguagem que você quiser implementar. Agora, eu recomendo fortemente que você aprenda Python, porque quando a gente trabalha com DevOps, e hoje quando a gente fala também em inteligência artificial, cara, Python acaba sendo a linguagem base. Então, eu recomendo que você aprenda Python independente de qual linguagem que você trabalha, porque você vai inevitavelmente fazer hoje implementações em Python. Inclusive, se você quiser aprender Python, eu, dependendo da hora que você vai estar assistindo aqui esse vídeo, vai estar aí disponível para vocês fora do DevOps Pro o curso de automações com Python e N8n. Então, dependendo do momento, vai estar disponível aí para você para você adquirir e qualquer coisa é só entrar em contato aí com a equipe e tal Dependendo do momento. Vai estar disponível aí para você. Para você adquirir.

**[04:26]** E qualquer coisa. É só entrar em contato aí com a equipe e tal. E a gente dá algumas informações. Mas fica de olho na comunidade. Fica de olho aí no treinamento. Que vem novidade aí. E a gente vai falar depois. Sobre o de Python. Certo? Mas eu recomendo. de Python, certo? Mas eu recomendo, independente se você for Independente se você for fazer ou não. fazer ou não, que você aprenda Python. Se quiser aprender comigo Python também vai ser um prazer ter você comigo, beleza? Legal. Então aqui tem o conceito do provider, certo? Que vai me ajudar justamente na hora de definir qual é o tipo de dado que eu vou coletar naquele momento. Que eu vou instrumentar naquele momento. E eu tenho também o exporter.

**[05:12]** O exporter é utilizado para definir para qual ferramenta eu vou enviar essa informação. Então, por exemplo, aqui a gente vai implementar em Python, a gente vai trabalhar com o Tracing e a gente vai utilizar aqui o Jager para enviar essas informações e também para visualizar. Eu posso utilizar qualquer ferramenta de observabilidade, ou melhor aqui no caso de Tracing, que utiliza ou que dá suporte ao OpenTelemetry. Hoje, como eu já disse antes, nos capítulos anteriores, é praticamente as principais ferramentas de observabilidade, de métrica, de tracing, de log, tem suporte ao OpenTelemetry. Então, você vai verificar qual é o exporter que você deve utilizar e vai utilizar e o export no nosso caso aqui a gente vai utilizar o export do Jager na verdade a gente vai começar com outro e depois a gente vai implementar o do Jager mas é importante você saber ali o que é um provider e o que é um exporter.

**[06:26]** Como eu disse, eu já falei esse conceito lá em métricas, eu estou falando aqui de novo porque eu quero reforçar aqui com você, beleza? Bom, legal. Então, entendido esses conceitos, vamos começar aqui com os primeiros passos. Vamos começar aqui montando a estrutura inicial. A estrutura inicial, para começar aqui montando a estrutura inicial a estrutura inicial para começar aqui a instrumental Trace né eu tenho que começar aqui primeiro é adicionando as bibliotecas do Open telemetry relacionadas aqui ao Open telemetry de uma forma geral Se você já veio do capítulo de métrica, a gente já fez isso lá, mas eu vou fazer aqui de novo, considerando que a gente está fazendo aqui do zero. Então, eu já tenho aqui o nosso projeto, o projeto App Telemetria, e aí eu vou fazer aqui o seguinte, eu vou vir aqui e vou primeiro carregar o meu ambiente virtual para quem não sabe eu já expliquei também no capítulo anterior mas quando a gente trabalha com Python é uma boa prática criar um ambiente aqui virtual onde eu crio um ambiente com todas as dependências do meu projeto é exclusivo para esse projeto então eu tenho um ambiente Python virtualizado aqui onde eu consigo trabalhar com os meus pacotes de forma independente se você tiver utilizando aí container se você tiver utilizando deve container também não precisa fazer isso que o deve container e já vai criar um ambiente isolado você não precisa virtualizar ali dentro do container.

**[08:05]** Como eu não estou utilizando aqui dev container, para mostrar aqui para você da forma mais simples possível, eu vou fazer isso. No meu caso aqui, se eu der um ls-a, eu já tenho aqui o ambiente virtual. Caso você não tenha, é só executar aqui o comando virtualenv, certo? E botar aqui .venv. Se você der um enter aqui, ele vai criar esse ambiente virtual e a gente vai conseguir instalar aqui as dependências. Como eu já tenho esse ambiente, o que eu vou fazer? Eu vou ativar esse ambiente. E aí, para isso, eu vou executar aqui o source.vnv barra bin barra activate.

**[08:54]** Aí, aqui, você vê que ele carregou aqui o ambiente virtual. E aí, o que eu vou fazer? Eu vou baixar as dependências aqui do projeto. Aqui o requirements.txt. E aí, para isso, pip install-r requirements. Deixa eu ver se está aqui. src requirements, certo? E aí, ele vai baixar aqui tudo. Digamos que eu não tenha aqui ainda implementado no meu projeto o OpenTelemetry, eu estou começando aqui do zero, se for esse o caso, eu vou ter que executar aqui, depois que eu carrego as dependências iniciais, eu vou executar aqui o pip install OpenTelemetry traço API para eu instalar aqui a parte de API do OpenTelemetry as especificações de comunicação com o OpenTelemetry para poder fazer a instrumentação todo pacote do OpenTelemetry implementado numa linguagem vai ter essa API e aí eu vou também fazer a instalação do SDK então eu sempre vou fazer a instalação do OpenTelemetry API e aí eu vou também fazer instalação do SDK então eu sempre vou fazer instalação do Open telemetry API e do SDK qualquer linguagem vai ter isso não importa qual que você vai estar trabalhando certo fiz aqui na no meu caso eu já tinha aqui no API. O SDK não está aqui.

**[10:26]** Ah, o SDK está aqui também. E você vê que eu vou sempre trabalhar com API e SDK na mesma versão. Porque a API é a especificação e o SDK tem a implementação. Então, eu vou sempre trabalhar aqui com a mesma versão dos dois. Certo? Então, esses aqui são os passos iniciais. O fundamento, que é a parte fundamental para preparar a minha aplicação para começar a trabalhar com o Trace. Então, agora, no próximo vídeo aqui, a gente vai fazer a implementação.

---

← [Conceitos básicos de Tracing](../m03-instrumentando-trace/dp19-m03-a03-conceitos-basicos-de-tracing.md) · [Instrumentação Básica](../m03-instrumentando-trace/dp19-m03-a05-instrumentacao-basica.md) →
