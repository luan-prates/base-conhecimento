---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 10
titulo: "Validar o retorno do tipo dos items do array"
duracao: "07:14"
status: transcrita
conteudo_id: 13095
video_id: "3d2d6a38-17e5-448d-b277-c6e76ca57d16"
temas: []
---

# Validar o retorno do tipo dos items do array

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testando o find all retornando vários registros](../m09-camada-de-infra-de-planos/f340-m09-a09-testando-o-find-all-retornando-varios-registros.md) · [Testar o delete](../m09-camada-de-infra-de-planos/f340-m09-a11-testar-o-delete.md) →

## Transcrição

**[00:00]** antes de fazer os demais testes aqui que que eu vou fazer? que que é interessante? a gente validar esses retornos ou seja, eu vou verificar se cada entidade aqui realmente é um objeto de plano então o que eu posso fazer aqui ó, vou fazer um ArrayMap podia fazer um ForEach? Poderia, mas um ArrayMap fica mais legal então aqui eu passo... ele já completou pra mim, então ficou até difícil explicar deixa eu fazer do zero ArrayMap, no primeiro parâmetro a gente passa justamente a nossa variable ou seja, a nossa função de callback e o segundo parâmetro, o Array então no segundo parâmetro a gente passa nossas entidades, as entidades retornadas aqui então a gente vai usar o nosso Expect, então o Expect vai ser basicamente eu vou pegar cada item, ou seja, cada entidade do loop e aqui eu vou verificar se ela é igual ao beInstanceOf beInstanceOf de o nosso módulo do nosso módulo não, da nossa entidade de plano aqui só está dando um erro porque eu já estou usando o Expect, a gente tem que passar uma função de callback então eu faço um afn, vou chamar aqui de tipo plano plano, e agora sim, não sei se chama de Entity, mas pode chamar de plano

**[01:40]** e agora sim, beleza? Acho que deu pra entender bem aqui a ideia ele vai pegar cada item retornado e verificar o tipo dele se bate com o plano bem simples, isso aqui passou, maravilha, porque se eventualmente ele retorna um tipo que não seja uma entidade de plano, o nosso teste já cerca isso então continuando a brincadeira, agora o que eu vou fazer? eu vou testar com o filtro e como a gente vai testar com filtro? eu vou criar 10 entidades ou seja, 10 planos aleatórios e vou criar outros 10, porém nesse caso aqui eu vou criar com o nome, como o nome não é único, o nome é igual se eu não fosse um, eu criaria apenas um, já daria pra testar o nome é plantest plantestfilter, beleza então a gente já tem aqui agora o nosso filtro eu criei 10 com um nome específico e agora aqui, no parâmetro filter como que eu passo o filter?

**[02:48]** no parâmetro filter, eu vou testar com o valor plantestfilter eu quero retornar apenas esse caso aqui tem que retornar um total de 10, mesmo tendo 20 no banco vai ter 10 desse, 10 deste, então vai ter 20 no banco de dados aqui eu vou continuar validando o tipo embora eu não precisaria, mas vou manter essa ideia e o expectativo é que tenha 10 perfeito maravilha, esse aqui vai falhar vai falhar mesmo sempre bom ver um teste falhando, porque aí você garante a viabilidade dele o próprio Martin Fowler fala bastante sobre isso no seu livro de refactoring, muito bom livro, afinal de contas beleza, então agora, por que não passou?

**[03:37]** porque a gente não aplicou o nosso filtro vamos aplicar o filtro aqui esse filtro, eu vou passar aqui uma função var eu poderia sempre usar por e mas eventualmente eu quero filtrar por várias colunas então particularmente eu gosto desse jeito eu pego nossa carry filter carry use filter, e eu passo nosso filtro aqui agora eu verifico se informou o filtro, se informou eu vou filtrar pelo nome e pela description e fazendo um like se não me engano o Larav já tem um like beleza vamos ver se vai dar certo vamos informar o filtro ou seja, se o valor foi diferente de vazio vou deixar bem explícito aqui, diferente de vazio porque o valor é de full ele vai aplicar o nosso filtro ordenar isso aqui agora eu rodo aqui os testes de novo e vamos ver se vai filtrar passou de primeiro, ele não passou porque retornou um zero e um total de 10 e se você quiser debugar por exemplo você pode fazer isso aqui troca por TrueSql e a gente pega nosso response

**[05:18]** só para ver qual foi a carry e qual rodou tem um telescópio outras ferramentas também do próprio Larav para ajudar a validar isso chegou o nosso plano eu tenho que especificar que eu quero rodar apenas esse teste aqui se não cai nos primeiros lá e não chega aqui quando não tem filtro ele não filtrou por nada olha só Like, Like saiu errado quando eu fiz o ErrorLike se eu fizer o ErrorName ErrorName passaria o valor deixa eu ver isso aqui o que vira tem agora o ErrorName vou fazer do jeito tradicional mesmo Error esse não me ajuda a completar aqui nem igual o filtro beleza eu faço o Error aqui Error Description, Like, Filter perfeito vai dar certo também agora sim vai vir o nosso Like o nome seja igual ao valor informado ou a Description contém a correspondência daquilo troco pelo Get novamente e acredito que vai passar

**[06:58]** se passar por esse teste, testo todos os outros passou bonitinho vou abrir o nosso On e deixo ele testar todos vamos ver perfeito, funcionou com sucesso vai ser o que a gente precisa e bora continuar

---

← [Testando o find all retornando vários registros](../m09-camada-de-infra-de-planos/f340-m09-a09-testando-o-find-all-retornando-varios-registros.md) · [Testar o delete](../m09-camada-de-infra-de-planos/f340-m09-a11-testar-o-delete.md) →
