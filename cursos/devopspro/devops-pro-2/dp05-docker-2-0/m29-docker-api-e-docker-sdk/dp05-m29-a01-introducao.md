---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker API e Docker SDK"
aula: 1
titulo: "Introdução"
duracao: "06:16"
status: transcrita
conteudo_id: 611
video_id: "6f0ef751-818d-498e-ab9d-637c05f34d6d"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker API e Docker SDK](dp05-m29-docker-api-e-docker-sdk.md)

← [Quiz 12](../m28-quiz-12/dp05-m28-a01-quiz-12.md) · [Acessando a API do Docker](../m29-docker-api-e-docker-sdk/dp05-m29-a02-acessando-a-api-do-docker.md) →

## Conteúdo

Documentação da API do Docker:
 https://docs.docker.com/engine/api/

## Transcrição

**[00:00]** Fala aí, beleza? Bom, nesse capítulo aqui nós vamos falar sobre como nos comunicar com o Docker de maneiras diferentes. Porque você já é capaz de trabalhar com os principais recursos do Docker, construção de imagem, criação de containers, gerenciamento de múltiplos containers utilizando o Docker Stack, mas tudo que você fez até agora foi utilizando linha de comando utilizando o docker cli e nesse capítulo nós vamos aprender como interagir com o docker só que sem utilizar linha de comando nós vamos utilizar api que o docker possui para nos comunicar com ele nós vamos utilizar aqui api rest e junto com o uso de api rest eu vou te ensinar também como utilizar o docker sdk que é o software development kit ou seja você vai utilizar linguagem de programação para interagir com o docker e aí você deve estar pensando assim por favor isso porque eu vou fazer isso se eu já tenho docker sli eu posso utilizar script, enfim, para que eu vou utilizar isso?

**[01:06]** Hoje, quando a gente fala em executar aplicações com o Docker, beleza, você consegue utilizar o Docker CLI para criar container, executar o container dentro do Docker e funciona numa boa, provavelmente para isso você não vai utilizar linguagem de programação. Mas, e se a gente quiser utilizar o Docker como parte do nosso software? Utilizar aqui o Docker como uma ferramenta dentro do nosso software? E quando a gente fala em soluções de engenharia de plataforma, faz muito sentido, porque eu vou ter ali a minha plataforma de desenvolvimento para facilitar a vida do Dev junto ali do Ops para encapsular certos recursos de desenvolvimento para o Dev e aí entra o uso de SDK, de API REST no Docker porque provavelmente você vai precisar utilizar a software que você vai criar para encapsular certos recursos e a comunicação com o docker pode ser necessária.

**[02:08]** Então, se você quer criar softwares que interagem com o docker, você vai utilizar esse caminho. E eu vou te contar uma coisa, poucos profissionais sabem fazer isso. Então, você dominar esses recursos do docker, do uso de API REST, de SDK, dominar esses recursos do Docker, do uso de API REST, de SDK, vai fazer você se diferenciar no mercado como um profissional de DevOps e de containers e é isso que eu quero para você. Então, para entender melhor, antes da gente meter a mão na massa e trabalhar com API REST, eu quero explicar para você como isso acontece com o Docker. Então, para isso, eu vou compartilhar aqui a tela e a gente vai revisar um pouquinho a arquitetura do Docker. Você já sabe, já viu aqui no curso, que o Docker tem três elementos básicos na sua arquitetura.

**[02:58]** Ele tem o Docker Demo, que é responsável por gerenciar os objetos do Docker. que é responsável por gerenciar os objetos do Docker, ele que cria e gerencia os containers, os volumes, as networks, as imagens, tudo é feito nele. Você sabe que o Docker Demon, por debaixo dos panos, tem outros elementos na arquitetura, mas aqui, esse entendimento, essa revisão já basta. E a máquina que executa o docker-demo é o docker-host, é a nossa máquina que vai estar executando o daemon. Eu tenho também o docker-client, que é a ferramenta CLI que vai fazer a comunicação com o docker-demo. Então, quando eu executo lá docker-container-run, eu estou me comunicando com o docker-demo solicitando para ele executar um container.

**[03:45]** Isso você já sabe, a gente já fez aqui bastante no curso. E eu tenho um docker registry que vai ser ali o repositório de imagens docker, certo? Mas, isso tudo você já sabe. Só que, a comunicação aqui do docker client com o docker daemon, ela é feita via API ou seja o docker-demon ele tem aqui o seu conjunto de API Thresh onde eu consigo fazer chamadas get chamadas post put delete para executar as operações no meu docker-demon dentro do Docker. Então, eu consigo criar containers, eu consigo criar imagens, eu consigo criar networks, eu consigo me comunicar com os containers, tudo isso utilizando simplesmente a API, fazendo uma chamada HTTP direto lá no Docker.

**[04:40]** E, é claro, eu posso utilizar também linguagens de programação, que hoje em dia eu tenho diversas bibliotecas para cada linguagem, onde eu faço um encapsulamento dessas chamadas de API. Então, eu posso me comunicar com o Docker de três formas diferentes. Eu posso me comunicar utilizando o Docker CLI, e aí você pode criar scripts também para isso se comunicar fazendo ali é vários várias instruções vários comandos eu posso fazer chamadas via api as chamadas http e aí você pode utilizar o postman você pode utilizar o call você pode utilizar qualquer ferramenta que faça chamada via http e eu tenho também o sdk de cada linguagem de programação que na verdade vai encapsular as chamadas http fazendo ali é com que eu consiga fazer o software desenvolver é instruções no doc de uma forma muito mais simples e não precisando me preocupar com chamada http executando cão e por aí vai então dessas três formas você consegue se comunicar.

**[05:47]** Poucos profissionais sabem utilizar a comunicação com API e o SDK. Então, galera, vamos lá. Vamos aprofundar mais aqui no uso da API e do SDK para que você conheça esse recurso fantástico e você vai ver no final aqui como criar uma mini ferramenta utilizando o docker e aí cara, sua cabeça tem certeza que vai explodir, certo? Então vamos lá entender mais sobre o docker API e o docker SDK.

---

← [Quiz 12](../m28-quiz-12/dp05-m28-a01-quiz-12.md) · [Acessando a API do Docker](../m29-docker-api-e-docker-sdk/dp05-m29-a02-acessando-a-api-do-docker.md) →
