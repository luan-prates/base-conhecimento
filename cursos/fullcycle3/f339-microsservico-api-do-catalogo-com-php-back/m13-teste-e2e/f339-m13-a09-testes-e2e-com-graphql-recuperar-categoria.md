---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 9
titulo: "Testes e2e com graphql recuperar categoria"
duracao: "05:29"
status: transcrita
conteudo_id: 11410
video_id: "78d1f910-6631-4182-bfc5-a411155c4308"
temas: []
---

# Testes e2e com graphql recuperar categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Testes e2e com graphql usando datasets](../m13-teste-e2e/f339-m13-a08-testes-e2e-com-graphql-usando-datasets.md) · [Boas-vindas ao módulo de integração contínua](../m14-ci/f339-m14-a01-boas-vindas-ao-modulo-de-integracao-continua.md) →

## Transcrição

**[00:00]** Então agora a gente fez um segundo teste de cenário onde a gente vai testar a recuperação de única categoria. A gente tem o scene de point no próprio GraphQL, a gente criou isso, tudo certinho, essa carry, eu posso copiar daqui ou posso fazer de novo do zero, sem problema. Eu poderia até mesmo compartilhar os mesmos datasets, a gente já fez isso em módulos anteriores onde a gente compartilhou os datasets, de forma que fica mais fácil reutilizar o mesmo dataset para vários testes, seria um alternativo caso você queira. Enfim, vamos criar aqui um teste novo, vou só copiar aqui no meu encladrador de novo para a gente seguir o mesmo padrãozinho, teste antigo no GraphQL, agora isso é um list single categória. Nem é list, é um get, retrieve.

**[00:48]** Então aqui a gente faz um list post, a url é barra GraphQL, e aqui a gente passa os dados que a gente precisa. Então, primeira coisa, a gente passa um carry nesse body parâmetro e aqui nós podemos passar o nosso array que eu preciso, então vou passar com o apóstolo mesmo, o que eu quero agora? A gente tem lá o nosso categor, nesse categor eu preciso passar o id, vou pegar aqui o id, vou pegar do nosso dataset, podia pegar do outro teste, a gente já tem aqui também, o nosso dataset, o nosso dumps aqui, vou pegar um id qualquer, vou pegar esse primeiro.

**[01:49]** Passo aqui, estou falando qualquer da nossa carry de categoria, e nela que eu passo as informações que ela retorna, retorna para mim. Id, sem vírgula, name e description. Se quiser, eu vou utilizar a mesma dinâmica que a gente fez aqui, para passar os values que a gente quer requisitar e os values que foram retornados, pode também. Beleza? Vamos lá, vamos fazer um response, acho que nossa carry aqui está certa, se não tiver a gente já debuga agora. Fazer aqui um response dump, para ficar mais fácil a gente pegar o nosso teste.

**[02:35]** Olha aqui, só tem um warning, mas está aí, retorno bonitinho. E agora a gente pode validar então. Inclusive, nesse caso, a gente pode validar o valor, verificar se retornou realmente a categoria correta. É uma alternativa. Vamos lá. O que a gente verificou aqui em cima? A gente verificou o status, vou verificar o status de novo. O status está ok, pode ser diferente. Beleza? Aqui eu vou verificar a estrutura, a inteira categoria id, name e description. Perfeito. Vamos aqui. A estrutura é deira, dentro de deira a gente tem a categoria, e dentro de categoria a gente tem as informações que eu pedi, id, name e description.

**[03:39]** Vamos verificar aqui em line, id, name e description. Perfeito? Vamos rodar isso aqui. Está passando bonitinho, está retornando exatamente como a gente precisa. E a gente ainda pode verificar as funções, para verificar se os valores estão ok. Então, eu pego aqui o nosso response, dentro de deira, dentro de deira a gente tem o nosso categoria, dentro de categoria a gente tem o id, eu vou verificar qual é o id. Deixa eu ver. Esse id tem que ser igual a expect. Tem que ser igual a este id aqui, para verificar se a categoria é correta.

**[04:32]** Roda aqui, está passando. Agora vou verificar o name, vou pegar aqui o nosso dump, para ver se o name está certinho. O name é este aqui, tablePanner. E por último, a nossa description. A description é essa aqui. Roda aqui, passou tudo bonitinho, removo o nosso dump. E está aí. Então veja que a gente validou também o retorno das nossas single categoria. Verificando se está retornando certinho, se está tudo ok e funcionou com sucesso.

**[05:20]** É isso aí e bora continuar.

---

← [Testes e2e com graphql usando datasets](../m13-teste-e2e/f339-m13-a08-testes-e2e-com-graphql-usando-datasets.md) · [Boas-vindas ao módulo de integração contínua](../m14-ci/f339-m14-a01-boas-vindas-ao-modulo-de-integracao-continua.md) →
