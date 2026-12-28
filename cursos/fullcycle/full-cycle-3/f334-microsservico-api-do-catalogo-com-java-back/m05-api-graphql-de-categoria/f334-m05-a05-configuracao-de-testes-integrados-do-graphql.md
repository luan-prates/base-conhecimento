---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 5
titulo: "Configuração de testes integrados do graphql"
duracao: "01:49"
status: transcrita
conteudo_id: 11057
video_id: "09a33fc8-24e5-459f-9e2a-246674cd262f"
temas: []
---

# Configuração de testes integrados do graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Criando o schema do graphql e o category gateway em memória](../m05-api-graphql-de-categoria/f334-m05-a04-criando-o-schema-do-graphql-e-o-category-gateway.md) · [Testes integrados da query de categoria](../m05-api-graphql-de-categoria/f334-m05-a06-testes-integrados-da-query-de-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai fazer o... a gente vai preparar a caminha, né, pra começar a fazer os testes, TDD, do nosso... do resolver que a gente vai criar, né, o resolver de category pra poder responder as queries que a gente configurou lá no nosso schema, né, então bora lá. A gente já fez isso várias vezes no admin, né, a gente até já tem uns prontos aqui. O que eu vou fazer? Eu vou copiar esse controller test, vou colocar aqui, e vou chamá-lo de GraphQLControllerTest. O target type continua, retation continua, continua, continua, esse cara aqui eu vou mudar para GraphQLTest, né, então esse GraphQLTest ele já faz a auto-configuração de algumas coisas aqui pra gente, ó, como por exemplo de tudo que tem em ArrobaController, que é o caso do GraphQL, RuntimeWiringConfigure, JsonComponent, pá pá pá, já faz a configuração de muita coisa pra gente.

**[01:07]** Ele só não faz de ArrobaComponentService e Repository e alguns outros bins, é... legal. A gente vai continuar importando o BridgeMapper e vai usar como integration, show de bola. Deixa eu só ver aqui, que a gente ele as para-controllers, então continua aqui a mesma coisa, né, só deixa eu mudar, não é desse cara, é esse aqui, e a gente tira o atributo, show de bola. Com isso a gente já tá pronto a caminha pra começar a fazer os nossos testes. É isso, espero que vocês tenham curtido, vejo vocês na próxima aula.

---

← [Criando o schema do graphql e o category gateway em memória](../m05-api-graphql-de-categoria/f334-m05-a04-criando-o-schema-do-graphql-e-o-category-gateway.md) · [Testes integrados da query de categoria](../m05-api-graphql-de-categoria/f334-m05-a06-testes-integrados-da-query-de-categoria.md) →
