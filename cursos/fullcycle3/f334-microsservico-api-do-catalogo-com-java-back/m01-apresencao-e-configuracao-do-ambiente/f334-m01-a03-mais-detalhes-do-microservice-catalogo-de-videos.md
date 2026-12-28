---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Apresenção e configuração do ambiente"
aula: 3
titulo: "Mais detalhes do microservice catalogo de videos"
duracao: "03:40"
status: transcrita
conteudo_id: 10785
video_id: "bb995d48-6b32-4f7e-b593-9a998f27c012"
temas: []
---

# Mais detalhes do microservice catalogo de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Apresenção e configuração do ambiente](f334-m01-apresencao-e-configuracao-do-ambiente.md)

← [Diagrama c4 do projeto](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a02-diagrama-c4-do-projeto.md) · [O ambiente de desenvolvimento](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a04-o-ambiente-de-desenvolvimento.md) →

## Transcrição

**[00:00]** Olá! Seja bem-vindo a mais uma aula. E na aula de hoje a gente vai pincelar rapidamente o que eu já vim comentando e um pouco mais baixo nível o detalhe de como será o projeto, né. No projeto, agora o catálogo de vídeo, a gente não vai usar tanto o DDD, né, vai ser mais flexível porque o objetivo do catálogo é ser basicamente uma query model, né, uma query view do que está sendo persistido via DDD lá no administrador de catálogo. Então a gente vai fazer um ambiente aqui bem rápido para fornecer todos os dados para o front-end de maneira mais fácil de ser consumido e mais ágil, já consolidada, já pré-compilada.

**[00:48]** A gente vai desenvolver esse projeto com Java, né, por enquanto a RTS mais recente é a 17, vamos seguir usando a Java 17. A gente vai utilizar Spring Boot, né, vamos, se eu não me engano agora estamos na versão 3.0.6. A gente vai utilizar Spring WebMVC ainda, tá, não vai ser dessa vez WebFlux e a gente não vai usar WebFlux porque está para sair o projeto Loon no Java, né, em umas próximas versões, então não faz tanto sentido a gente dedicar tanto esforço agora para aprender e ensinar para vocês o WebFlux neste projeto prático, né, por conta disso. Porque quando o Loon vier, tá, muito do que o pessoal utilizava do WebFlux não vai precisar mais fazer, né, porque o próprio Java já vai conseguir fazer coroutines a nível de usuário, né, threads a nível de usuário de uma maneira muito mais fácil, que era a dor que a gente tentava resolver com programação reativa, né, de não ficar criando muitas threads e lidar com o I.O. não-blocante.

**[01:58]** Então, por isso a gente não vai usar o WebFlux aqui agora, mas eu vou fazer um módulo gravado para ensinar para vocês o WebFlux, que eu sei que vocês gostam, vocês pedem bastante. Voltando aqui então para o catálogo, a gente vai disponibilizar uma API com GraphQL, né, para facilitar a cada cliente obter o dado que precisa, na hora que precisa. Esse GraphQL vai ter como data source um Elasticsearch, né, então um banco NoSQL orientado a fulltext search poderosíssimo, né, que já se provou com o tempo. Usamos muito, inclusive, aqui no MercadoLibre, também para a mesma finalidade. A gente vai utilizar Kafka Connect, né, então o Kafka Connect, como eu falei, eu escutando o banco MySQL refletindo os dados, as mudanças no Kafka, e a nossa aplicação com Spring Boot, utilizando o starter do Kafka, Spring Kafka, consumindo essas notificações desses tópicos que a gente vai lá configurar também.

**[03:02]** Vai ter integração com Keycloak, né, para validar o usuário logado, que mais? A gente vai utilizar CleanArc, e como eu falei, a gente não vai puxar tanto para o DDD dessa vez, mas vamos ainda usar CleanArc, para tentar deixar bem separadinho o núcleo ali das nossas entidades, dos nossos casos de uso, do que é framework e biblioteca, lá nas pontas. Bom, acho que é isso, né, tudo bem testadinho, seguindo a pirâmide de teste. Temos bastante coisa para fazer, então vejo vocês na próxima aula.

---

← [Diagrama c4 do projeto](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a02-diagrama-c4-do-projeto.md) · [O ambiente de desenvolvimento](../m01-apresencao-e-configuracao-do-ambiente/f334-m01-a04-o-ambiente-de-desenvolvimento.md) →
