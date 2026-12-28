---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "CastMembers API - Interface Adapters"
aula: 2
titulo: "Estrutura inicial para os testes"
duracao: "07:01"
status: transcrita
conteudo_id: 9034
video_id: "83a9316a-d9ca-45d9-a70b-d125719bc346"
temas: []
---

# Estrutura inicial para os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [CastMembers API - Interface Adapters](f336-m14-castmembers-api-interface-adapters.md)

← [Introdução ao capítulo](../m14-castmembers-api-interface-adapters/f336-m14-a01-introducao-ao-capitulo.md) · [Testando o endpoint de detalhes](../m14-castmembers-api-interface-adapters/f336-m14-a03-testando-o-endpoint-de-detalhes.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai estartar, então, a parte das APIs do nosso Cache Members, ok? Então, vamos lá. Eu vou criar nessa aula a estrutura base aqui. A gente vem aqui nos testes, a gente já tem os testes dentro de range. Vamos ver como a gente já vinha fazendo, né? API, Category, a gente já criou, Genre. E vamos criar agora o nosso Cache Member. Vamos lá. Edge, folder, Cache Member, ok. E aí aqui, conforme a gente já tinha, né? Temos o Column, aí depois a gente tem também os nossos Use Cases. A gente acabou quebrando aqui pelos Use Cases também.

**[00:45]** Então, vamos criar primeiro o Column, né? Vou vir aqui, criar nossa partinha Column. Column. E essa Column, ela tem o Persistence e o nosso Genre Base, né? Na verdade, o nosso Cache Member Base, a Fixture Base. Então, vamos criar aqui. Add, a new class. Então, esse é o nosso Cache Member Base Fixture. Ok. E também, vamos criar aqui, Add, o nosso Cache Member Persistence.

**[01:31]** Cache Member Persistence. Ok. Criamos ambos aqui, então, né? O nosso Cache Member Base Fixture, a gente segue igual a gente fez aqui o nosso Genre Base Fixture, né? Ele é um cara que tem todos aqueles métodos que a gente vai precisar. E a gente arda do Base Fixture, ok? Então, vamos lá. Cache Member Persistence e Cache Member Base Fixture. É a diferença que eu vou ardar aqui do nosso Base Fixture. Base Fixture. Ok. Import missing files. Aqui eu posso arrancar isso que eu não estou usando. Esse carinha vai ser public. Public. Beleza.

**[02:16]** E aí, contrapartida aqui também, eu vou vir aqui nos nossos... Na verdade, eu posso tirar lá o nosso Integration Test. Application, Use Cases, Cache Member, e no Column vai ser exatamente igual. Posso puxar esse carinha inteiro aqui. A gente vai precisar praticamente desses mesmos métodos aqui. Sabe que os Use Cases que a gente vai seguir são os mesmos que a gente seguiu ali. Ok. Então, trago pra cá. Vamos importar todos os que ele está faltando. Ok. Não é somente os Domains que ele aparentemente não encontrou. Vamos ver se o Link aqui faltou também. Na verdade, não. Vamos pegar aqui os Domains, então. Using Domain Entity vai ser igual ao nosso Cycle, CodeFlix, Entities.

**[03:06]** Só muda aqui em vez de Entity. É Entity e Cache Member. Ok. Agora ele já vai conseguir encontrar. Cache Member. Na verdade, eu acho que aqui poderia ser só Entity. Ok. Então, agora ele já encontrou. Aparentemente, está tudo certinho com esse cara. Beleza. Então, o nosso Cache Member Based Flux está ok. E também temos o Persistence. Vamos pegar ali também uma relembrada aqui no nosso Java Persistence. E a gente tem alguns métodos, né? Temos o GetJavaCategoriesRelations. A gente não vai precisar. O GetById. Também temos o InsertJavaCategoryRelationsList e o InsertList.

**[03:51]** Ok. Bom, na verdade, aqui a gente já pode pegar alguns carinhas desse aqui. Vamos até fazer isso aqui. A gente já pode até trazer alguns carinhas daqui para o nosso Cache Member Based Flux. Aqui. Deixa eu só colocar que esse carinha vai ser um public. Opa. Public. Beleza. E aqui, então, a gente já importa todos os arquivos que faltam. Na verdade, a gente remove também os arquivos que estão sobrando. Beleza. E aí, Cache Member Persistence, né? Opa. Deixa eu ativar aqui. Ok. Aqui, na verdade, é Cache Member Persistence. Então, o nosso construtor vai ser também Cache Member Persistence.

**[04:37]** O domínio que a gente chegou, a gente fez no último ali. Vamos trazer ele para cá e importar também. Using Domain Entity, que é igual ao nosso Cycle Code Flux. Opa. Domain. E Entity. Opa. Entity. Beleza. Então, agora a gente vai encontrar. Só que aqui não é Gembra, né? É o Cache Member também. Então, a gente vem aqui. Cache. Opa. Cache Member. Beleza. E aqui é o nosso Cache Member. Cache Member. A gente coloca ele aqui também. Cache Member. Beleza. Então, aqui. Opa. Na verdade. Cache Member. Belezinha.

**[05:23]** Aqui, nos nossos List Gems Categories. Insert Gems Categories Relations. Bom, aqui a gente não tem categorias. Então, não vai ter nenhum análogo escritado, né? A gente tem aqui um Get By ID do Gembra. Mas agora vai ser o Cache Member. Cache Member. Beleza. Aqui pega o ID. Aqui a gente busca Cache Members. As on Tracking. Ok. Furture the Tool. Beleza. E aqui. Cache Member. Belezinha. Ok. Get Gems Categories Relations. Bom, esse aqui a gente também não precisa. Vamos tirar. Beleza. Então, é isso aqui que a gente precisa, né?

**[06:08]** Aqui que ele está reclamando. É um Typo, né? Mas... Vou só, então, colocar o M maiúsculo aqui. Cache Member. Next. Ok. E, bom. Vamos só ver se está tudo rodando aqui. Se está tudo buildando, na verdade. E, por essa aula, acho que é isso, né? A gente fez o Setup aqui, né? Do nosso... Da nossa Fixer Base. A gente também fez o Setup aqui. Do nosso... Do nosso Persistence, né? Que é o que a gente vai trabalhar. Pra inserir, pra trazer, etc. Então, acho que aqui está... Está mais ok. Vamos lá. Bom, buildou. Bonitinho. Então, perfeito. Aí, na próxima aula, a gente parte pra escrever, então, o teste de fato. E, depois, a implementação ali do nosso Controller.

**[06:55]** Beleza? Bom, muito obrigado por estar comigo em mais uma aula. E até a próxima. Abração. Valeu.

---

← [Introdução ao capítulo](../m14-castmembers-api-interface-adapters/f336-m14-a01-introducao-ao-capitulo.md) · [Testando o endpoint de detalhes](../m14-castmembers-api-interface-adapters/f336-m14-a03-testando-o-endpoint-de-detalhes.md) →
