---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 22
titulo: "Testes de desserialização da classe createcategoryrequest"
duracao: "04:34"
status: transcrita
conteudo_id: 8588
video_id: "ddf19ffb-2bf0-4d80-a381-3850e4b9cc40"
temas: []
---

# Testes de desserialização da classe createcategoryrequest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes de desserialização da classe categorylistresponse](../m08-api-de-categoria/f330-m08-a21-testes-de-desserializacao-da-classe.md) · [Boas-vindas ao módulo](../m09-testes-e2e-de-categoria/f330-m09-a01-boas-vindas-ao-modulo.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai testar o último modelzinho que temos até agora, que é o do createCategoryRequest. Então, bora por a mão na massa. Eu vou fazer o mesmo esquema da última vez, então vim aqui no createCategoryRequest, option, enter, createTest. Eu vou dar só enter, vou tirar esse cara aqui. E ele é muito parecido com o update aqui. Então, eu vou copiar o nosso unmarshal, vou copiar isso aqui também. Vou colocar aqui o nosso jacksonTest. O update agora ele é createCategoryRequest. E show de bola. Vamos executar aqui o testezinho.

**[00:51]** Bacana, o teste tá passando. E acredito que é isso. Deixa eu só ver na API, que agora fica uma pulga atrás da orelha. Porque na API a gente não devolve ele. Então, createCategoryCreated. Ah não, devolvemos sim. Devolvemos o output. Então, vamos ter que fazer um testezinho de marshal também. É não só o unmarshal, mas vamos fazer o marshal também. Então, vamos lá. Testezinho marshal, aqui a gente tem os caras, beleza. A diferença aqui é que a gente vai criar new createCategoryRequest, expectedName, expectedDescription, expectedIsActive, finalVarRequest.

**[01:46]** Beleza, aqui a gente vai usar o write. Beleza, e aqui a gente vai usar jsonPathValue, e aqui é isActive. Perfeito, vamos testar, vamos executar. E passou também. Então, show de bola, a gente tem um marshal do unmarshal do createCategoryRequest. Deixa eu só fazer um, na verdade não é ele que a gente retorna, é o output. É o createCategoryOutput, que é o próprio output do caso de uso, que retorna aqui uma string. Mas não tem problema, vamos deixar esse testezinho aí mesmo, mesmo que ele seja inefetivo, ineficiente. É interessante, é um teste a mais.

**[02:43]** Vamos executar todos os testes agora, tá, da aplicação, vamos ver como é que tá, se tem algum que eventualmente quebrou ou não. Garantir que tá tudo passando bonito. Beleza, já foram 41, já estamos rodando a aba de infrastructure, integrado, 92 e puta que lindo, ó. Estamos chegando nos nossos primeiros 100 testes, aí tudo executando em 3 segundos, excelente. Tem uns que estão executando muito rápido, uns mais devagar. Esse aqui é bem lento mesmo, né, porque ele é um teste de subir a aplicação. A gente até pode remover esse teste, depois a gente pode remover ele, ele é um teste meio inútil, não faz muito sentido. Vamos lá remover esse cara.

**[03:29]** Aqui main. Ah, ele sobe com o profile de development. Ah não, aqui main test, ele sobe com o profile de teste. Ele é meio inútil, né, porque em vários momentos da aplicação a gente já sobe a aplicação com o profile de teste, ele é um teste muito lento, a gente não precisa ter. Vou deletar esse cara aqui. E eu vou aproveitar já para renomear, inclusive, esse cleanup extension para cleanup mysql cleanup extension, né, porque ele faz mais sentido. Limpa o mysql. E é isso, né, então vamos executar todos os testes novamente só para garantir que está tudo passando. Agora provavelmente vai executar bem mais rápido, né, não vai ter aquele teste que demorou um segundo e meio, então deve demorar agora uns dois segundos todos os testes. E, papapá, dois segundos, dois segundos, perfeito. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes de desserialização da classe categorylistresponse](../m08-api-de-categoria/f330-m08-a21-testes-de-desserializacao-da-classe.md) · [Boas-vindas ao módulo](../m09-testes-e2e-de-categoria/f330-m09-a01-boas-vindas-ao-modulo.md) →
