---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Apresentação"
aula: 8
titulo: "Apresentação das features"
duracao: "02:46"
status: transcrita
conteudo_id: 7505
video_id: "341d1237-6472-49b4-a52d-f7bfabd32635"
temas: []
---

# Apresentação das features

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Apresentação](f338-m01-apresentacao.md)

← [Instalar e configurar o PHPUnit](../m01-apresentacao/f338-m01-a07-instalar-e-configurar-o-phpunit.md) · [A pirâmide de testes](../m01-apresentacao/f338-m01-a09-a-piramide-de-testes.md) →

## Transcrição

**[00:00]** O objetivo desse vídeo é justamente te mostrar quais são as features do nosso microserviço de back-end de catálogo de vídeos. Vamos lá. Nós teremos aqui alguns agregados, um agregado de categoria, de gênero, cast member e vídeo. A categoria seria, por exemplo, documentários, séries, desenhos e por aí vai. Temos também os gêneros, que é o nosso genre, que seria o gênero ação, aventura, comédia, o gênero do nosso vídeo em si. A categoria e gênero, ele vai ter uma relação de muitos para muitos, é importante a gente entender essa distíbria de relação dos nossos agregados aqui. Teremos também os nossos membros dos elencos, que é justamente o nosso cast member e teremos o vídeo.

**[00:45]** Esse é o mais complexo, esse é o mais importante do nosso projeto, ele vai ter uma relação com todos os outros, com categoria, com gênero, com cast member, etc. Esse vídeo aqui, mostrando um pouco agora a visão mais geral, ele vai ter alguns conceitos mais complexos, como por exemplo, a gente vai armazenar o vídeo lá no Google Cloud Storage, não que isso seja complexo, mas tem uma relação complexa, que por exemplo, quando a gente armazena esse vídeo lá, a gente vai pegar ele, mandar ele para um outro micro de encoder, um micro serviço de encoder, que é justamente um micro serviço feito em Google English, a gente vai mandar isso através de uma mensageiria, que é o WebGMQ, e a gente vai ter dois pontos aqui, a gente vai criar um producer para enviar isso para a nossa mensageiria, a gente vai ter um consumer para receber esse vídeo processado, então a gente vai trabalhar toda essa relação aqui relacionada à parte de vídeo.

**[01:33]** E dentro do contexto do nosso projeto, nós vamos utilizar aqui na nossa API REST o Largo, o Largo praticamente vai receber essas requests, vai mandar essa request através do nosso controller, então ele recebe lá na API, joga para o controller, ele joga para o UseCase, como a gente trabalha com arquitetura limpa, então a gente vai trabalhar com o UseCase sendo o nosso application, e o UseCase por sua vez, então, ele vai usar o nosso agregado. Talvez agora, neste momento, fique um pouco confuso entender como vai funcionar toda essa dinâmica, mas relaxa que conforme a gente for trabalhando aqui, for entendendo esses conceitos na prática, tudo isso daqui vai ficando mais claro, tudo vai fazendo mais sentido, mas é basicamente importante entender que a gente vai ter estes agregados aqui, agora, GEN, Cache Members e Vídeo, a gente vai utilizar na nossa camada de infra dentro da arquitetura limpa, o Largo, vamos ter a nossa camada de aplication UseCase, que vai rotear e fazer as ações necessárias para trabalhar com os nossos agregados, que são as nossas entidades, e a gente vai utilizar estes serviços, como por exemplo, o Reptium EQ, onde nós vamos ter aqui um producer e um consumer, e vamos armazenar estes vídeos no Google Cloud Storage, então isso é bem importante ficar bem claro.

**[02:43]** Então é isso aí, e bora para a prática ver como isso vai funcionar.

---

← [Instalar e configurar o PHPUnit](../m01-apresentacao/f338-m01-a07-instalar-e-configurar-o-phpunit.md) · [A pirâmide de testes](../m01-apresentacao/f338-m01-a09-a-piramide-de-testes.md) →
