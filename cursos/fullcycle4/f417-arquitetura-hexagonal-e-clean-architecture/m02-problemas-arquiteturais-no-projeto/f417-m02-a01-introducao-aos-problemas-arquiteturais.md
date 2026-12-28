---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Hexagonal e Clean Architecture"
modulo: "Problemas Arquiteturais no Projeto"
aula: 1
titulo: "Introdução aos problemas arquiteturais"
duracao: "03:42"
status: transcrita
conteudo_id: 17331
video_id: "7fc032ad-e799-4959-951d-3e0019b582b8"
temas: []
---

# Introdução aos problemas arquiteturais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Hexagonal e Clean Architecture](../f417-arquitetura-hexagonal-e-clean-architecture.md) › [Problemas Arquiteturais no Projeto](f417-m02-problemas-arquiteturais-no-projeto.md)

← [Preparando ambiente de desenvolvimento](../m01-introducao/f417-m01-a04-preparando-ambiente-de-desenvolvimento.md) · [Acoplamento ao database](../m02-problemas-arquiteturais-no-projeto/f417-m02-a02-acoplamento-ao-database.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos iniciar um novo capítulo dedicado a ver e entender problemas arquiteturais do nosso projeto Problema. Mas antes da gente começar com isso, eu quero falar sobre essa palavra arquitetura, que ela casa justamente com o assunto do curso. Nós estamos falando de Clean Architecture, arquitetura limpa. Mas esse termo entra em briga ou em contraste com o design. Autores divergem sobre a definição dos dois. Muitas pessoas veem design e arquitetura de forma diferente. E o objetivo desse curso não é resolver essa briga, mas eu só quero alertar que eu estou me referindo aqui sobre arquitetura, sobre essas decisões mais de alto nível, essas decisões que como fala o Martin Fowler, arquitetura é tudo aquilo que você gostaria de mudar, mas é muito difícil, então são aquelas decisões que estão enraizadas no projeto.

**[01:05]** design tem a ver mais com decisões que se aproximam muito mais da programação ou de questões técnicas. São definições de forma simplória para que a gente tenha um pouco dessa distinção. Então quando estou falando de ver esses problemas arquiteturais nós vamos entender essas decisões que foram tomadas nesse projeto para entender de fato os problemas e quais são as consequências nós devemos lidar com isso como se fosse um médico nós precisamos saber os sintomas dos sintomas necessitamos saber quais as consequências disso para aí dar o remédio correto e eu fiz a arquitetura do projeto que ela é muito simples e nós vamos discutindo isso ao longo do curso mas nós temos projeto com o express.js que é dividido em midors que é algo presente do próprio framework em controllers e o banco de dados que é o Postgres Numa arquitetura como essa, os midors sempre se comunicam com os controllers, vai passar algumas validações como autenticação e outras coisas assim, então acaba chegando nos controllers para poder fazer o processamento. Veja que todos os dois diretamente acessam o banco de dados. Essa foi uma decisão arquitetural que foi tomada. Quais as consequências disso? Nós vamos ver nas próximas aulas.

**[02:37]** mas é assim nós temos uma arquitetura muito simples mas que trará uma consequência para a sobrevida desse projeto é um projeto que não vai resistir durante muito tempo as mudanças ou Cada vez que nós formos fazendo mudanças vai ser cada vez mais difícil e uma experiência terrível para implementar novas coisas nesse e-commerce que está como uma API REST. Então, o que eu quero mostrar aqui é que além de entender Arquitetura Hexagonal, Clean Architecture e outras coisas combinadas que vão nos ajudar a criar bons sistemas mas nós precisamos olhar para uma situação entender que aquele é um problema você precisa se comportar justamente como ele você já sabe que aquilo ali um sintoma e quais as consequências disso porque é assim que você vai saber de fato a tentar a desenvolver a desenhar boas aplicações então vamos lá

---

← [Preparando ambiente de desenvolvimento](../m01-introducao/f417-m01-a04-preparando-ambiente-de-desenvolvimento.md) · [Acoplamento ao database](../m02-problemas-arquiteturais-no-projeto/f417-m02-a02-acoplamento-ao-database.md) →
