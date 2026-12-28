---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 5
titulo: "Implementando o Insert do CategoryRepository"
duracao: "08:48"
status: transcrita
conteudo_id: 7839
video_id: "88f5005e-f7fa-4f15-9f61-ac8f1a1d7c26"
temas: []
---

# Implementando o Insert do CategoryRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Criando o contexto e mapeamentos](../m05-infra-interface-adapters/f336-m05-a04-criando-o-contexto-e-mapeamentos.md) · [Implementando o Get do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a06-implementando-o-get-do-categoryrepository.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, na última aula a gente fez a base, né, pra gente estar fazendo aí o nosso repositório. A gente já fez também o nosso teste, do Category Repository Test aqui, né, que é o teste de um insert simples. Aí a gente criou a base, criamos o DirectContext, criamos também as configurações aqui, né. Então, o que falta aí pra gente é criar, de fato, o nosso repositório, né, e criar o método de insert nele, ok? Então, é o que a gente vai fazer agora. Vamos lá? Bom, aqui no nosso Entity Framework, né, na verdade no nosso projeto Data Entity Framework, vamos criar o nosso repositório. Nova classe, vai ser o Category Repository.

**[00:46]** Category Repository, ok. Category Repository, belezinha. E, bom, criado, né, ele vai ser public. Public, porque a gente vai ter que injetar ele lá em outras camadas. Bom, ok, até então a gente vai falar que ele implementa o nosso eCategoryRepository. Repository. Ok, então vamos falar pra ele implementar de fato, né, trazer as interfaces. Bom, por enquanto a gente vai ignorar essas interfaces aqui que não estão, né, que a gente ainda não fez teste para elas.

**[01:35]** Vamos pegar somente o nosso insert aí, que é o nosso primeiro carinha. Vamos trazer ele pra cá. E, bom, ok aqui, né? Aqui no nosso eCategory a gente vai precisar do nosso dbContent, né? Então vamos colocar aqui, private, readonly. Na verdade vai ser o nosso codeflix.catalog.dbContent. Aqui vai ser o nosso content mesmo. Ok. Bom, algo também que fica legal a gente fazer, né, pra ficar um pouco ali mais fácil a gente trabalhar, vai ser o private.

**[02:25]** Private.dbSet.category. Que vai ser o nosso, vamos chamar de categories. Categories. Ok. Deixa eu só trazer aqui o useEvent. A categoria tá aqui. Ok. Então o que a gente pode fazer aqui é isso aqui, né? Vamos criar o nosso constructor. UseEvent.constructor. Na verdade o constructor vai receber somente o contexto, né, porque vai vir por injeção de dependência também. Então ele vai receber o contexto e vai colocar ali. E esse carinha que a gente criou aqui, na verdade, ele vai ser um atalho para o nosso context.set.category.

**[03:17]** Ok. Porque aí sempre que a gente fizer o underline.category, eu já vou bater lá no context.set.category. Então aqui o que eu preciso é fazer categories.addAsync. Aí eu vou passar, né, o meu aggregate, aqui ele implementou como aggregate, que é na verdade a minha categoria. E aqui no próximo método eu vou passar o TranslationTool pra frente. TranslationTool. E, bom, em tese o nosso insert vai ser bem tranquilinho. Vamos só ver o que ele está retornando aqui. Ah, tá. Vai ter que ser async e aqui vai ter que ser um await. Ok, né, porque é assíncrono então.

**[04:02]** Belezinha, a gente recebe o nosso aggregate e o nosso TranslationTool e chamamos o category.addAsync passando o agregado e o TranslationTool. Ok. Deixa eu só voltar lá. Perfeito. Bom, em tese esse é o nosso insert, né. Vamos falar os testes pra ver se está tudo funcionando. TestExplorer. Belezinha, teste de integração. Ah, na verdade vamos ver se está rodando. Eu nem voltei lá pra ver se os nomes que a gente colocou aqui, eu acho que a gente não fez os usings lá, então provavelmente vai quebrar. Vamos lá só fazer os usings. Porque aí a gente já consegue pegar.

**[04:47]** Ok. Vamos dar o using nesse cara, né. Vou referenciar o nosso infra. Ok, então a gente já achou. CategoryRepository também é pra ele já encontrar. CategoryRepository é o namespace. Ah, verdade, novamente é o namespace. CategoryRepository, vamos colocar aqui então. ef.repositories Repository Igual. Ok, e aqui eu posso usar esse alias. Perfeito. E aqui ele está economizando desse desse await aqui. Vamos ver.

**[05:32]** Category does not contain definition for get await and not categorize, find find async aqui, né. Acabei deixando só find. Aqui o dbCategory está reclamando que pode ser null, mas como a gente fez um not be null aqui, já não precisa mais esse cara, acho que esse aqui vai reclamar também. Não, só o primeiro reclamou, engraçado. Bom, perfeito. Deve ser porque eu falando que esse aqui existe, ele já entende que os próximos também existirão. Vamos testar. E ver se agora está rolando. Opa.

**[06:22]** ContextCategory dbContextCode not be found. Vou colocar aqui. Ah, verdade. Deveria ter dado using aqui também. Ok. Agora sim. Bom, vamos ver. Category repository-fixed to create dbContextCode not output pass returns. E vai lá. Também precisa de retornar, mas vamos lá. Return dbContext. Agora sim. Na verdade aqui, né, é porque eu estava, quando eu fiz, eu estava pensando em fazer isso aqui. Que aí já vai ser até melhor, né, já. Fica um pouco menos verboso.

**[07:09]** Beleza. Ele já retorna esse carinha. Certo, aqui nem precisa a gente colocar ele, pode deixar assim. Perfeito. E bom, ok. Passando o nosso teste. Vamos lá nele. Só para a gente... Insert aqui. Passou. Bonitinho. Bom, só para a gente fazer um teste, né, vamos dizer aqui que... Ah. Eu vou procurar um... Um nome ser diferente, né. Só para a gente... Ver aí que realmente... Se fosse algo diferente que viesse, iria dar problema. Vou aqui no teste explorer. Vou rodar esse carinha novamente.

**[08:00]** E beleza. Quebrou. Então, o insert. Bom, fizemos o teste. Fizemos a implementação. De fato, o insert é relativamente tranquilo, né. Eu insiro, né. Fiz todo aqui o arrange. Inserir um dado e verificar se esse dado estava realmente salvo na nossa base e salvo da maneira como a gente realmente mandou, né, com os dados que a gente mandou. Então, o insert não tem um caso de problema aí para a gente fazer um teste. O insert é bem simples, né. Bom, o próximo carinha que a gente vai testar vai ser o get, né. Fazer um teste aqui com o get. E aí o get, sim, ele vai ter seu cenário, né, de problema, entre aspas, que é quando ele não encontra. Beleza? Mas aí na próxima aula a gente inicia o teste, segue o ciclo do TDD e já fecha esse carinha também. Beleza? Bom, obrigadão aí por estar comigo mais uma aula e até a próxima aula.

**[08:45]** Abração, hein!

---

← [Criando o contexto e mapeamentos](../m05-infra-interface-adapters/f336-m05-a04-criando-o-contexto-e-mapeamentos.md) · [Implementando o Get do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a06-implementando-o-get-do-categoryrepository.md) →
