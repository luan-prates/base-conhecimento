---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases CastMembers"
aula: 17
titulo: "Implementando o ListCastMembers"
duracao: "15:56"
status: parcial
conteudo_id: 8898
video_id: "4da30911-47dc-48e3-bb03-5358f6517fd5"
temas: []
---

# Implementando o ListCastMembers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases CastMembers](f336-m12-use-cases-castmembers.md)

← [Testando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a16-testando-o-listcastmembers.md) · [Testando o retorno vazio do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a18-testando-o-retorno-vazio-do-listcastmembers.md) →

## Transcrição

> A legenda da plataforma termina em 06:56 de 15:56. O restante está pendente.

**[00:00]** Opa! Fala pessoal! Seja muito bem-vindo e muito bem-vinda a mais uma aula. Nesta aula a gente vai dar para o segmento, implementar o nosso ListCachedMembers. A gente só fez o teste até aqui. Então, eu vou lá na nossa application. Bom, aqui mesmo, o UseCase, CachedMembers. A gente já tem o Update, o Get, o Delete, o Create. E vamos criar agora o nosso List. ListCachedMembers. Ok. A gente vai começar pelo Output nesse carinha. Nos outros a gente começava pelo Input, porque o Output sempre a gente usava o nosso modelo padrão de saída. Mas aqui a gente vai começar pelo Output, porque o nosso Output vai ser um pouquinho diferente. Então vamos aqui. List, na verdade... ListCachedMembers.output.

**[00:48]** Beleza. Esse cara vai ser Pug. Vamos ver esses carinhas aqui. E esse cara vai implementar, na verdade, herdar a nossa classe abstrata, que é a... na verdade eu me esqueci o nome dela. Vou pegar aqui a PaginatedListOutput. Esse carinha aqui. Onde eu passo, qual que é o item que ele vai soltar no Output. Então vamos lá. PaginatedListOutput. E aqui a gente vai colocar o CachedMemberModelOutput. Output. Que é a nossa saída padrão que a gente tem nos outros dados. E o que é isso? Que é o nosso DTO que carrega todos os dados ali do nosso CachedMember.

**[01:34]** Ok. Aqui ele está reclamando, mas é só para a gente criar o construtor. Vamos lá. Vamos criar então. Bom. Está aí. Construtor criado. Para ser sincero aqui, a gente não precisa nem alterar muito, porque a gente vai acabar passando a lista aqui. Então aqui está ok. Até então. E agora vamos lá criar o nosso Input. Que também vai seguir o mesmo do nosso Output. Vai implementar esse cara. PaginatedListOutput. Mas vamos lá criar ele então. Esse aqui. Add. Então... Uma nova classe. Que vai ser o ListCachedMember. ListCachedMemberInput.

**[02:22]** Nosso ListCachedMemberInput. Ele vai implementar a nossa classe abstrata PaginatedListInput. Belezinha. Aqui é só o mesmo construtor também. Vamos lá o construtor. Só para ele chamar o Base. Belezinha então. Aqui também a gente não precisa implementar. Vamos lá para o nosso próximo cara. Ah, na verdade esse cara aqui também. Ele é um Request. Que o retorno vai ser o ListCachedMembersOutput. Vou copiar aqui para facilitar. ListCachedMembersOutput. Ok. Vamos fazer o mediator aqui. Pronto.

**[03:07]** Beleza. Vou passar aqui para baixo só para ficar mais visível. E bom, aí temos o Input e o Output. E agora vamos lá para o nosso... Nossa interface de UseCage. Vamos adicionar uma nova classe. Que vai ser a nossa... List... ListCachedMembers. Na verdade, e ListCachedMembers. Porque vai ser uma interface. Ok. Vamos colocar aqui como Summit. Vamos ver esses carinhas daqui. E ok. Bom, esse carinha aqui vai ser um Handle. Um UseCage, na verdade. Que é um Handle do Request. Então, eu vou colocar aqui o I.

**[03:55]** RequestHandler. Passando o nosso Input. Que vai ser o ListCachedMembersInput. E o Output. ListCachedMembersOutput. Output. E bom, acredito que é isso. Vamos trazer esses carinhas. Trazer tudo o que eles precisam aqui. Aqui eles estão reclamando. Por quê? Inconsistente acessibilidade. Ah, verdade. Esse carinha tem que ser public. Os dois, public. Public. Vamos ver agora. Ah, o outro já é. Então, perfeito. Eu vou somente quebrar aqui para dar para a gente ver certinho. E ok. Então, vamos partir para a implementação do nosso UseCage fácil.

**[04:43]** Vamos lá. Vai ser uma nova classe. ListCachedMembers. Ok, ListCachedMembers. Esse carinha vai ser public. Public. Esse carinha aqui a gente pode tirar daqui. Perfeito. Aqui, então, a gente vai falar que ele vai implementar o nosso I. ListCachedMembers. Que a gente acabou de criar de interface. Opa, na verdade, acho que eu criei aqui uma interface a mais. I. ListCachedMembers. Ah, verdade. A que eu tinha criado era I. ListCachedMembers. Deixa eu corrigir o nome dela. I. ListCachedMembers. Perfeito. Então, agora aqui no ListCachedMembers, é só...

**[05:28]** Na verdade, é para ele ter encontrado já. I. ListCachedMembers. Vou apagar aqui, só para ver se ele vai trazer. Ah, está reclamando só por causa da interface. Beleza. Então, pronto. Implementamos a interface, né? E está aqui. Vou só quebrar aqui para ficar um pouquinho melhor. Beleza. Aqui a gente já sabe que a gente vai ter o repositório, né? Como dependência. Que vai ser injetado aqui na... Injetado por dependência... Por injeção de dependência, na verdade. Então, private repository. E a gente chama ele de... Repositório. Ok. Beleza. E aí a gente injeta ele, né? Por injeção de dependência aqui.

**[06:15]** Então, aqui a gente vai ter o repositório. Repositório. Por injeção de dependência aqui. Então, eu vou vir aqui, gerar o construtor. E ok. Injetamos ele. Posso passar para a expression. E belezinha. A gente tem o repositório, né? Ele já está sendo injetado aqui no construtor. E aqui, então, o que a gente faz? A gente vai pegar o que veio, que é um ListCacheMembersInput, e vamos criar um input para o repositório aqui, né? Poderia até, também, já fazer repository. Repository.

---

← [Testando o ListCastMembers](../m12-use-cases-castmembers/f336-m12-a16-testando-o-listcastmembers.md) · [Testando o retorno vazio do ListCastMembers](../m12-use-cases-castmembers/f336-m12-a18-testando-o-retorno-vazio-do-listcastmembers.md) →
