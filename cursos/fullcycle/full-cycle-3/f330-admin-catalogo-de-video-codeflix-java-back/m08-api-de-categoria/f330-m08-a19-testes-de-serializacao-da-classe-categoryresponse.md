---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 19
titulo: "Testes de serialização da classe categoryresponse"
duracao: "08:34"
status: transcrita
conteudo_id: 8585
video_id: "11ef6c1d-8ed7-4737-b3ee-f9d478045fa9"
temas: []
---

# Testes de serialização da classe categoryresponse

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Criando a estrategia para testes integrados de serialização](../m08-api-de-categoria/f330-m08-a18-criando-a-estrategia-para-testes-integrados-de.md) · [Testes de serialização da classe updatecategoryrequest](../m08-api-de-categoria/f330-m08-a20-testes-de-serializacao-da-classe.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar, de fato, aqui os testes, que são os testes de Marshall, que é converter o objeto para um JSON, para uma String, seja JSON, HTML, etc. E os testes de unMarshall, que é converter da String para o objeto. Então vamos lá, vamos criar aqui o primeiro teste, o void testeMarshall, que é converter na String. Então vamos colocar como teste. E aí a gente vai fazer aquele básico lá. Mais uma assistida. E aí não é nem expect, não é expected.

**[01:08]** Beleza. E aí agora final var expectedCreatedAt. Então instant.now. Beleza. Final var expectedIsActive, que faltou, true. E aí aqui tem os últimos dois, que é o updatedJet, deletedJet. Vou até por falso aqui, para ter um deletedJet aqui. Beleza. Então o que a gente vai gerar aqui agora? Um novo response. Então categoryResponse, passando esses caras. Então o id, name, description, isActive, createdJet, updatedJet e o deletedJet.

**[02:05]** Beleza. Final var input ou response. Beleza. Ponto e vírgula. Agora a gente vai utilizar o disjson.write. Então a gente vai escrever essa response numa String, ele lança aqui uma exceção, então a gente pode colocar no método mesmo. Põe aqui como exception mesmo, não tem problema. E agora a gente vai final var actualJson. Então vou colocar isso aqui para uma variável. E a gente vai comparar esse disjson.content com as propriedades que a gente tem lá. Então vamos começar. assertions.assertDat, actualJson.hasJsonPathValue, vou quebrar uma linha aqui. E aí a gente passou o path, então $.id, e aí expectedId aqui.

**[03:04]** E o que que ele vai ter aqui né. Então esse cara, beleza. A gente pode continuar aqui né, então colocar tudo junto, expectedName, colocar aqui expectedDescription, beleza. Colocar aqui, esse aqui é o isActiveCreatedDeletedUpdated, e aí é isso. Show de bola. Vamos testar, vamos executar. Beleza, executando, e ele passou, bonitão. Show de bola.

**[04:20]** Então agora como a gente vai utilizar essa mesma classe para fazer Unmarshal também, a gente pode criar um testezinho bacana aqui. Eu já aproveito e já mostro para vocês como é que vai ser os testes de Unmarshal. Então o Unmarshal vai ser diferente. A gente não vai ter esse cara aqui, a gente vai ter o finalVarJson, e aí a gente vai criar ele aqui. E a gente vai criar na mão mesmo o Json, então $id, string, e aí a gente vai fazer interpolação com %s, e aqui usar o formattedExpectedId.

**[05:09]** Name agora, %s, e a vírgula, e aí expectedName. Vamos duplicar aqui por description, expectedDescription. Duplicar aqui agora por o isActive, e aí tira as strings do valor, expectedIsActive. Agora a gente vai gerar mais um, que é o createdJet, ele já vem com o string também. UpdatedDeleted, e no último, que no meu caso é o updated, ele não tem a vírgula. Então, expectedId, name, description. Vamos quebrar a linha aqui para não ficar muito extenso.

**[06:07]** CreatedJet, aqui é a toString. DeletedJet, toString. ExpectedUpdatedJet, toString. Legal, então temos aqui o nosso Json, a gente vai chamar o parse agora. E aí aqui a gente não vai usar o hasJsonValue, a gente vai utilizar o hasField ou property. Então, hasField ou property withValue. E aí a gente não precisa do dólar, a gente pode passar direto aqui. Então, expectedId, e ele retorna, vamos trocar todos aqui.

**[06:56]** Então, a gente também tira esses caras. E aí aqui a gente não precisa mais do toString, porque aqui é o inverso, eu quero que ele seja o objeto mesmo. Então, vamos ver. Unmarshal. E, opa, ele quebrou. Ah tá, o isActive né, claro. Deixa eu só ver como é que ele tá aqui. Active, CreatedJet, beleza. Então, é só Active. Esses caras aqui são o QML Case. E agora é a propriedade. Então, vamos executar novamente o teste.

**[07:46]** Excelente. Passou. Então, fizemos o primeiro teste de Marshal e Unmarshal, de serializar, deserializar, converter para Json, converter para objeto. Com a nossa CategoryResponse, agora a gente vai fazer para os últimos três models, para vocês fixarem na cabeça de vocês o teste aqui com o Json. Esse cara, vou ser sincero com vocês, ele é visto pouco nos microserviços, mas ele é bastante útil, principalmente para a gente garantir que a gente está retornando, faz sentido para o cliente conseguir testar se de repente alguém mudar uma propriedade ou não mudar indevidamente. Então, é bastante útil sim, mas a gente vê pouco nos microserviços. Mas é isso, espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando a estrategia para testes integrados de serialização](../m08-api-de-categoria/f330-m08-a18-criando-a-estrategia-para-testes-integrados-de.md) · [Testes de serialização da classe updatecategoryrequest](../m08-api-de-categoria/f330-m08-a20-testes-de-serializacao-da-classe.md) →
