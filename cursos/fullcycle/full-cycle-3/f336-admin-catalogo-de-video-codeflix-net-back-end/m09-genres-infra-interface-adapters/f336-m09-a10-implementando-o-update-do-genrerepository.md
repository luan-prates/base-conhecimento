---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 10
titulo: "Implementando o update do GenreRepository"
duracao: "03:25"
status: transcrita
conteudo_id: 8479
video_id: "6d7e4161-e82d-4625-ada8-60c896955de0"
temas: []
---

# Implementando o update do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste do update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a09-teste-do-update-do-genrerepository.md) · [Implementando o update dos relacionamentos do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a11-implementando-o-update-dos-relacionamentos-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. Nesta aula que a gente vai dar para o segmento aí, vamos implementar então o Update do General Repository. Ok? Então vamos lá. Nos testes aqui a gente tem os testes integrados, né? E a gente tem o teste que a gente acabou de criar ali na última aula, que é o General Repository e General Repository Update, que é o último teste. Beleza. Esse carinha aqui. Vamos implementar, vamos lá no Service, aqui no nosso Data Entity Framework, vamos aqui nos repositórios, General Repository. Ok, o Update vai estar aqui, já. Update, né? Está no nosso Implementer. Então aqui, o que a gente vai fazer? A gente já recebe o Aggregate, né? Eu vou fazer aqui então o Generals, que é os nossos agregados aí e vou dar um Update neles. Update, e aqui eu vou passar um Aggregate. Ok?

**[00:54]** Então só para... porque é um Task aqui, né? Eu vou dar um Task.CompleteTask. Ok. E estou dando o Update. Vamos ver se vai rodar, se já é o suficiente. Vou dar um Run aqui. Ok, rodando. E bom, não foi o suficiente, né? Não passou. Por que não passou? BBGeneral, Name, To Be, Ferramentas, com tamanho de 11 e o que está chegando é Spark. Bom, por quê, né? Vamos aqui no nosso teste. Bom, acredito que seja o commit, né? Isso mesmo. A gente até fez aqui o Update, porém, logo após o Update, a gente precisará do nosso...

**[01:46]** dar o commit aqui. Esse DBContext que a gente vai precisar dele. Vou colocar aqui então. var act DBContext é igual a esse cara aqui. Então vou passar ele no construtor aqui do nosso repositório. Act. Act DBContext porque é o do Act aqui, né? Vamos ver se estou agindo, né? Então, ao final, eu vou dar um Act DBContext. Save Changes Instant. Vou dar um Await nesse cara. Await Save Changes. Ok. Então agora vamos rodar de novo e vamos ver se agora vai dar certo.

**[02:44]** E belezinha, agora passou. Ok? Bom, então já está atualizando aí na persistência o nosso Genre, as alterações do Genre que a gente fez. E na próxima aula a gente vai entrar para a parte das relações. Desde que eu tirar algumas categorias, desde que eu cadastrar outras categorias, na verdade, a gente vai acabar tirando todas e cadastrando apenas uma categoria ali. E vamos ver como que acontece, né? Como que faz isso? Ele continua tendo essa outra categoria ou se não? Enfim, a gente vai implementar para que, de fato, ele atualize de acordo com a categoria ali. Beleza? Bom, espero que você tenha gostado dessa aula e até a próxima. Abração. Valeu!

---

← [Teste do update do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a09-teste-do-update-do-genrerepository.md) · [Implementando o update dos relacionamentos do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a11-implementando-o-update-dos-relacionamentos-do.md) →
