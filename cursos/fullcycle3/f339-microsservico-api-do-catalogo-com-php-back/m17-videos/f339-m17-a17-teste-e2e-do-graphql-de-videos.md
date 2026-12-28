---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 17
titulo: "Teste e2e do graphql de videos"
duracao: "05:01"
status: transcrita
conteudo_id: 11698
video_id: "0903903d-af9a-4ade-b172-0001965ad146"
temas: []
---

# Teste e2e do graphql de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando api rest de videos](../m17-videos/f339-m17-a16-criando-api-rest-de-videos.md) · [Criando api graphql de videos](../m17-videos/f339-m17-a18-criando-api-graphql-de-videos.md) →

## Transcrição

**[00:00]** Então agora a gente vai falar sobre GraphQL. Então agora é o momento de criar nossos testes e implementação para o nosso GraphQL. Novamente repito, é simples esse nosso projeto, porque ele é apenas leitura, então ele é extremamente simples e essas camadas, especialmente o application, o infra, não muda muita coisa. Novamente repito, também reforça essa ideia. Ah, então por que eu não crio uma classe base para me estender ela e realmente aproveitar itens? Lembra daquele Congo Bob, deixa bem claro no teu livro. Quando você reutiliza itens, essas coisas, essas classes, esses recursos, podem mudar por motivos diferentes. Isso é algo bem importante. Embora a gente está tendo um processo bem massivo aqui de copiar, colar, aproveitar, de forma anual, recriando, esse processo realmente é necessário, porque lembra, as coisas podem mudar por motivos diferentes.

**[01:01]** Então, muito cuidado com isso. Feito isso adentro, então vamos aqui, nós já temos o nosso GraphQL, lembra que todos os nossos testes de GraphQL a gente está fazendo manual, acho importante continuar dessa forma, lembrando que tem ferramentas para fazer esses testes que dão um pouquinho mais de poder, mas aqui no Fujitsu que a gente fez, teve uma aprovação dinâmica bem legal e funcionou ok. Beleza? Então eu vou pegar aqui o nosso de genre, de categoria, castmember, tanto faz, whatever, vou criar aqui um de vídeo, vídeo GraphQL. E vamos lá. Onde tiver genre, eu vou colocar vídeos. Onde tiver genre, eu vou colocar vídeo. Deixa eu ver se tem genre maiúsculo, não tem, perfeito. Então vamos começar aqui. Então nós temos o nosso teste de Endpoint GraphQL para listar todos os vídeos, então a gente basta o nosso Endpoint GraphQL, recuperando aqui, fazendo carry por vídeos, e aqui a gente tem esse nosso dataset, com os dados, que é justamente para a gente testar vários cenários diferentes dentro do mesmo teste. Aqui não muda muito, fica tudo ok, simplesmente fazendo as versões dos dados que ele retornou em si, e o que importa para a gente é esses datasets aqui, a gente tem que trabalhar neles e dar um trabalhinho.

**[02:28]** Então vamos começar nesse aqui. No primeiro caso aqui, eu estou falando assim, traz para mim, é o primeiro item que a gente faz aqui, os valores que eu quero recuperar. Vou falar para o Endpoint GraphQL, traz para mim o ID e o Title. E no segundo parâmetro, o Value Expected, a gente espera que retorne exatamente o ID e o Title. No segundo aqui, eu vou pegar o ID, o Title, e eu quero retornar o ID, o Title e o Description. No segundo caso, nesse terceiro caso, eu quero apenas o ID. Nesse aqui eu quero o ID e, por exemplo, a Description.

**[03:16]** Nesse outro aqui, eu quero o ID, o Title, a gente não tem Executives, vamos pegar por exemplo o Published e o Created. Vamos esperar que retorne esses dados aqui. Maravilha. Esse Created pode dar um probleminha, porque o nosso User Quiz retorna um Created dessa forma. Vamos ver se isso aqui vai dar um erro. No segundo caso aqui, eu estou recuperando um vídeo específico. Então vamos pegar aqui o nosso Clump de vídeos. Vamos pegar aqui esse segundo, porque a gente não trabalhou com ele. Se eu for trabalhar com vários, você vai ver que diferença. Vou pegar esse segundo vídeo, compasso um ID real, e vai retornar para mim o ID e o Title. Então aqui eu espero que ele retorne o ID e o Title.

**[04:14]** E aqui no Title, o Title do vídeo é este aqui. Maravilha. Pronto. Então o nosso teste de Indie 20, ProGraphQL, está pronto. É um teste manual, mas veja que ele realmente valida o que eu estou pedindo e verifica se ele realmente retorna o que eu pedi, verifica se ele retornou os dados do jeito que eu espero. Enfim, se eu rodar, obviamente vai falhar. Dentro do ciclo de TDD, a gente retorna o SetupAlready. Então os testes estão criados e na próxima aula a gente vai fazer a implementação do ProGraphQL para atender esses testes aqui.

**[04:59]** É isso aí e bora continuar.

---

← [Criando api rest de videos](../m17-videos/f339-m17-a16-criando-api-rest-de-videos.md) · [Criando api graphql de videos](../m17-videos/f339-m17-a18-criando-api-graphql-de-videos.md) →
