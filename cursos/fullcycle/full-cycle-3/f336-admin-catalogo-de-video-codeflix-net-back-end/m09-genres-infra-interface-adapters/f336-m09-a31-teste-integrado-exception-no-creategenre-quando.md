---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 31
titulo: "Teste integrado exception no CreateGenre quando CategoryId for invalido"
duracao: "05:02"
status: transcrita
conteudo_id: 8602
video_id: "9e09eaf4-6764-4a08-86e4-61b282aa047e"
temas: []
---

# Teste integrado exception no CreateGenre quando CategoryId for invalido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado CreateGenre com relacionamentos](../m09-genres-infra-interface-adapters/f336-m09-a30-teste-integrado-creategenre-com-relacionamentos.md) · [Teste integrado UpdateGenre](../m09-genres-infra-interface-adapters/f336-m09-a32-teste-integrado-updategenre.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo ou muito bem-vinda a mais uma aula. Nessa aula aqui a gente vai dar para segmentar o nosso teste, na última aula a gente fez o teste com relacionamento. E agora a gente vai partir para o teste de falha, né? Quando a gente tenta relacionar com uma categoria que não existe. Vamos lá, vou duplicar esse carinha aqui. Vai ser bem parecido. E aqui, create genre, choose when category doesn't exist. Então, quando a categoria não existir, é para dar um accept. Então, ok, beleza. Aqui eu fiz o arrange, cadastrou as categorias, até aí tudo bem.

**[00:49]** A gente mantém as categorias cadastradas. E aí a gente vai criar um novo carinha. Aqui é o categories.ids, fiz um show list aqui, peguei todos. Porém, agora também eu vou fazer o input. Categories.ids, opa, show não, né? Add. E esse add aqui, eu vou colocar um guide. Guide, randomGuide, igual a guide.newGuide. Ok, então randomGuide. Beleza. Adicione aqui no meu category.ids, randomGuide, que com certeza não vai existir em uma categoria como essa aí. Com essa id aqui, na hora que eu der o handle aqui, é para ele me dar um exception.

**[01:36]** Então tudo isso aqui sai. E, na verdade, eu não preciso do meu, cadê o meu act? Na verdade, eu preciso do script. Eu ia falar do dbContext do assert, mas o dbContext do assert estava aqui para baixo, então eu já apaguei. Beleza. Bom, aqui o que eu preciso verificar, vai ser transformar esse cara aqui numa task, numa action, na verdade. Que vai ser a nossa var action igual a esse carinha aqui. Vou dar um async. Belezinha, né? Nosso action aqui, ele fica sendo um func na task. Esse cara aqui, eu posso catifar ou não. É, vamos catifar.

**[02:21]** Vai ser um func task. E aqui o retorno dele mesmo é um, vai ser o output desse cara, que vai ser o generalModuleOutput. generalModuleOutput, ok? generalModuleOutput. Beleza, então é o nosso action, né? E aí, eu vou falar que o nosso action.should, ele tem que dar uma exception, né? should through exception, through async. Qual a exception que ele vai dar? Vamos verificar. E .withMessage. .withMessage, também ainda não sei bem qual que é a mensagem que ele vai dar, né? Vamos lá no nosso useCase, só pra gente confirmar. Vai ser aqui a nossa application, useCase, general, createGeneral, createGeneral aqui.

**[03:17]** Ok, então eu tenho aqui o validateCursor, né? E ele fala isso aqui. Ok, isso aqui. Beleza, e aqui o tipo de exception é um relatedAggregateException. Então vamos voltar aqui, ele tem que dar um relatedAggregateException, né? Exceção de agregado relacionado. Vamos ver, ok, esse cara mesmo. E a mensagem seria essa aqui. RelatedCategory, id or id is not found. E aqui o id, que é o nosso randomGid, ok? Vamos ver se isso aqui vai realmente acontecer. Que é, bom, se essa categoria não existe, a gente espera que ele dê uma exception, né?

**[04:08]** E está a mensagem falando qual que é o id que não existe. E eu não quero que ele cadastre, eu quero que ele realmente dê exception. Porque se alguém colocou ali um id que não existe, tem que dar exception, né? Nem cadastrar o restante, porque algo deu errado, né? Vou soltar esse carinha. E é isso aí, então. Está aqui, passando no teste, belezinha. Então pelo menos aí o nosso createGeneral, né? Vamos até voltar lá no nosso useCase. CreateGeneral, é isso aqui, né? A gente verificou ali os, quando o id for nulo, a gente passou alguns ids. Foi sem passar ids. Verificando aqui se ele está dando exception. Bom, é tudo aí que a gente precisava. A gente testou no nosso useCase do createGeneral também, ok? Então nas próximas aulas a gente parte para o updateGeneral, beleza?

**[04:54]** Então, muito obrigado por estar comigo mais uma aula. Foi muito bom, espero que pra você também tenha sido legal. E até a próxima, hein? Abração, valeu!

---

← [Teste integrado CreateGenre com relacionamentos](../m09-genres-infra-interface-adapters/f336-m09-a30-teste-integrado-creategenre-com-relacionamentos.md) · [Teste integrado UpdateGenre](../m09-genres-infra-interface-adapters/f336-m09-a32-teste-integrado-updategenre.md) →
