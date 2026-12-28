---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de cast member"
aula: 4
titulo: "Testes de regressão manual via graphql"
duracao: "03:59"
status: transcrita
conteudo_id: 12429
video_id: "58276d0f-6ed9-446c-a637-a3011b8eb877"
temas: []
---

# Testes de regressão manual via graphql

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de cast member](f334-m12-api-graphql-de-cast-member.md)

← [TDD e implementação da mutation de cast member](../m12-api-graphql-de-cast-member/f334-m12-a03-tdd-e-implementacao-da-mutation-de-cast-member.md) · [Criando o document de cast member](../m13-gateway-de-cast-member/f334-m13-a01-criando-o-document-de-cast-member.md) →

## Transcrição

**[00:00]** Bom, agora o que nos resta mesmo é subir a aplicação, já que agora a gente já tem a nossa API GraphQL, beleza, a aplicação subiu, eu vou trazer esse cara pra cá, cadê? Trazer esse cara pra cá, e vou dar um refresh e vamos fazer um teste de regressão manual. Ou seja, agora a gente tem aqui o Cast Member e Categories. Olha que bacana, hein? Tem até o Explorer aqui, o Builder. Hum, interessante. Vamos tirar esses caras aqui, Cast Member. Vamos trazer... Ah, tá, ele fez... Olha que interessante, não conhecia isso aqui vamos trazer id, name type, update e create vamos trazer tudo, retornou vazio retornou vazio, claro porque não tem se a gente chamar mutation uma nova mutation do save cast member e a gente vai passar aqui como updated at, vamos pegar um valor aqui só pra facilitar, vamos pegar na verdade ó, vamos fazer o seguinte, vamos registrar a categoria, vamos tirar a mutation, a categoria não tem esses caras, então vai ter que ser assim mesmo, vamos lá, save, cast member, input, vamos colocar um valor aqui, eu fiz aqui alguma coisa eu não estou manjando como diz o Fácil

**[01:48]** remove the variable tá não tem problema, vai, vamos colocar aqui vamos colocar tudo aí, tudo variável e daí a gente vem aqui embaixo dentro de variáveis e coloca aqui então, created as, como uma string updated as, como uma string id, como uma string type e name então vai, name gabriel type actor id 123 updated dash, deixa eu pegar realmente aqui um updated dash, vamos executar um testezinho aqui authentication category graph que é o cast member aqui ó vamos executar esse teste aqui e a gente pega aqui no bate e pronto beleza ó, copiar isso aqui vamos aqui ó, colei, colei, vou deixar o teste acabar show de bola então, se a gente mandar aqui um save cast member must have ah ta e ai eu quero que retorne tudo executar mutation long anonymous operation my mutation is following anonymous operation hum será que é isso aqui o problema ae beleza salvou o Gabriel.

**[03:25]** Vamos colocar aqui agora o Wesley. Wesley. Salvou. Então, tá bom. Vou apagar as mutations aqui. Vamos para as queries. Eu quero o castNumber. Quero tudo. E ele trouxe só o... Ah, ele trouxe só o Wesley porque eu usei o mesmo ID, né? E a gente está usando em memória e ele fez a sobrescrita. Mas já vimos que está funcionando perfeitamente. Então é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [TDD e implementação da mutation de cast member](../m12-api-graphql-de-cast-member/f334-m12-a03-tdd-e-implementacao-da-mutation-de-cast-member.md) · [Criando o document de cast member](../m13-gateway-de-cast-member/f334-m13-a01-criando-o-document-de-cast-member.md) →
