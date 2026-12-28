---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 41
titulo: "Teste integrado ListGenres quando não há gêneros cadastrados"
duracao: "03:21"
status: transcrita
conteudo_id: 8611
video_id: "ebbab69d-25bc-48f7-8c2c-7dfe647fcadb"
temas: []
---

# Teste integrado ListGenres quando não há gêneros cadastrados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a40-teste-integrado-listgenres.md) · [Teste integrado ListGenres com relacionamentos](../m09-genres-infra-interface-adapters/f336-m09-a42-teste-integrado-listgenres-com-relacionamentos.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar prosseguimento ao nosso ListGenerals. A gente já fez o primeiro teste, né? Belezinha. Opa! Na verdade aqui eu estava no cara errado. ListGenerals, tem esse cara aqui, né? A gente já fez o primeiro teste, cadastrou ali alguns Generals e fez um List, deu certinho. Apesar de que aqui no Output eu também precisava fazer um pequeno teste. Output.total.choose e o tamanho ali da nossa lista que a gente cadastrou na persistência. Então, .count, tem que bater total aqui também. Beleza, vamos rodar novamente só para ver se está tudo certinho.

**[00:46]** ListGenerals. Vamos lá. E ok. ListGenerals está ok também. Beleza, então. Agora eu vou duplicar esse carinha. Esse teste aqui vai ser bem rápido, né? Mas o negócio que é legal da gente testar sempre também é verificar se o nosso ListGenerals, né? Quando não tiver nenhum item cadastrado, ele vai retornar vazio de fato, né? Não vai dar nenhum erro. Então eu vou fazer aqui, ListGenerals, né? Retorna vazio quando a persistência está vazia.

**[01:32]** Só para garantir, né? Esse é um teste assim meio bobinho, mas é bom fazer sempre para garantir que realmente ele vai retornar vazio quando não tiver nada. E não que ele vai dar, enfim, para que ele não dê nenhum erro, alguma coisa, alguém ali em algum momento fez alguma alteração e aí quando está vazio quebra. Então é muito bom ter um teste assim também. Ok? Então aqui eu não preciso gerar o ListGenerals. Não preciso nem entrever contas para cadastrar. Também não preciso adicionar, não preciso adicionar. Nem salvar aqui, né? Vou somente gerar o UseCase. Esse carinha aqui eu já não preciso ser true, porque eu quero realmente que ele zere o que tiver ali na persistência, né? Em memória. UseCase, o input. Beleza, de 1 a 20 mesmo. ListGenerals.output. Aqui no meu output eu dou o handle, belezinha. E aí eu espero que meu output, né?

**[02:17]** Ele não seja nulo, porque eu espero que seja alguma coisa. A página, eu espero que seja realmente a primeira página, né? Per page. Também é o que vem no input. Só o total aqui que eu espero que realmente seja zero. O total eu espero que realmente seja zero. E os itens aqui eu espero que também não venha nada. Vamos apagar esses caras aqui para baixo. E bom, é um teste bem pequeno aí. Essa aula vai ser bem rapidinha. Mas só para a gente confirmar se é isso que está acontecendo mesmo. Vamos rodar esse cara. E belezinha, passou. Realmente é isso, né? Está vazio, está retornando uma lista vazia. Realmente é o que a gente precisa. Não é para ele quebrar, não é para fazer nada diferente. É para retornar uma lista vazia que é o que a gente espera. Beleza, então esse teste era mais para isso mesmo.

**[03:03]** Na próxima aula a gente parte para o teste referente aos relacionamentos também. Eu quero que o nosso list traga também os relacionamentos. E é isso que a gente espera que já esteja acontecendo. Na próxima aula a gente faz um teste só para garantir isso também. Beleza? E bom, nessa aula era isso. Muito obrigado e até a próxima. Abração. Valeu.

---

← [Teste integrado ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a40-teste-integrado-listgenres.md) · [Teste integrado ListGenres com relacionamentos](../m09-genres-infra-interface-adapters/f336-m09-a42-teste-integrado-listgenres-com-relacionamentos.md) →
