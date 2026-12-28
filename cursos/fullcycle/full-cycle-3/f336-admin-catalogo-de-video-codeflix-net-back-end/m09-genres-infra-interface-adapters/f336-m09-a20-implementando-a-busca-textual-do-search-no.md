---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 20
titulo: "Implementando a busca textual do search no GenreRepository"
duracao: "05:19"
status: transcrita
conteudo_id: 8489
video_id: "cb634119-4b26-4cd0-9d7b-e7e1b4f44ff0"
temas: []
---

# Implementando a busca textual do search no GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste da busca textual no search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a19-teste-da-busca-textual-no-search-do.md) · [Corrigindo idioma do fluent validation](../m09-genres-infra-interface-adapters/f336-m09-a21-corrigindo-idioma-do-fluent-validation.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar para segmento a nossa busca textual. Na última aula a gente fez aí o nosso, enfim, a nossa busca textual, o nosso teste aí testando essa busca textual, onde a gente colocou alguns nomes aqui nos gêneros e está dizendo que estão algumas buscas que deveriam retornar alguns valores que não são os valores que estão retornando. Na verdade está retornando tudo, porque não está fazendo a busca. Então vamos lá para o nosso repositório para, de fato, implementar a nossa busca. Vai ser nesse carinha aqui, no gêneros, que é onde eu faço toda a carry, digamos assim. Porém, então agora a gente realmente vai precisar gerar um carryable aqui. Eu já vou gerar esse carryable, gêneros, vou gerar carry, né? Carry. E eu vou gerar com gêneros ponto, opa, na verdade é underline, underline gêneros ponto.

**[00:51]** Eu poderia colocar um as carryable, né? E aí já é um carryable. Mas aí eu continuo com o tracking. Eu já vou usar o as no tracking para eu remover o tracking do EF e o as no tracking já vai me retornar um carryable aqui também, um if carryable. Então eu posso utilizar ele. Ok? Então eu já começo com as no tracking para não ter tracking nos nossos retornos. Ok? Aqui no gêneros, né, eu faço toda essa questão. Então aqui, na verdade, o que eu faria agora é carry, né? E executar carry. Porém, eu ainda preciso fazer uma verificação aqui, né? Se eu receber um search aqui, if string.isNullOrWhitespace. Ok. E aqui eu passo o input ponto.

**[01:36]** Nosso search, né? Se não for null, nem espaços em branco, né, e não estiver vazio, aí eu entro nesse cara. E na verdade eu nem preciso, eu posso fazer assim. Então eu vou fazer carry igual a carry.contains. Na verdade, perdão, né? Carry.where. E eu vou procurar aqui os meus gêneros. Gênero.name.contains. E aí contains o que? Contains a nossa busca, né? Se tiver parte da busca, retorna esse cara. Ok. Aí eu já coloquei aqui na carry, né?

**[02:22]** E aí eu posso continuar fazendo outras coisas na carry. Depois eu dou um skip aqui, né? Ela faz todo o restante do trabalho. Vamos ver se isso aqui vai resolver. Vamos lá, vamos rodar. Acredito que sim, mas vamos ver. Puxa, não. Vamos ver aqui. Ah, a questão do total novamente, né? O total, onde eu peguei o total? Aqui. GenerousCountAsync. Na verdade não é o GenerousCountAsync. É agora. O total vai ser o total da minha carry. Antes de eu fazer a paginação, né? Que vai ser o meu total. Então esse total aqui, eu vou pegar ele logo aqui. AwaitCarry.CountAsync.

**[03:11]** E depois eu executo o restante. Ok? Esse cara. Na verdade eu nem precisaria fazer assim, né? É, só pra ficar na ordem, né? Porque eu faço primeiro o filtro textual. Aí eu conto quantos itens tem, pra depois eu trabalhar na paginação. Vamos ver então. Vamos rodar. Perfeito. Agora ele realmente deu certo. Poderia também continuar fazendo aqui embaixo? Poderia também, né? Continua mantendo a carry. Porque aqui eu não estou alterando a carry, né? Então poderia fazer assim também. E ele se manteria. Vamos ver. Ok, se manteve.

**[03:57]** Vamos testar todo mundo agora no nosso repositório. Pra ver se continua tudo passando belezinha. Opa! O SearchReturnsEmptyWhenPersistenceEmpty deu um erro. ExpectedSearchTotalToBeZeroButFound 1. É, ele tem encontrado um 1 aqui. Não é um bom sinal. Vamos rodar novamente esse cara. Bom, ok. Então esse cara deu um erro, né? Vamos lá só checar o que está acontecendo aqui. É esse carinha aqui. E bom, na hora que a gente criou o contexto a gente passou o true. Quando eu passo o true aqui é pra manter o histórico. Se eu não passar ele vai zerar. Ele deveria ter zerado mesmo. Então vamos rodar novamente todos.

**[04:45]** Vamos ver se agora passa tudo. E beleza, tudo passando. Realmente era só esse pequeno ponto aqui que ficou pegando o histórico, né? Na verdade cada teste tem que vir com o banco zerado. Agora está perfeito. Beleza. E bom, então estamos quase finalizando o nosso Search do General Repository. A gente já fez a busca pessoal. Na próxima aula a gente aborda o teste e a implementação referente à ordenação. E aí a gente fecha o General Repository e essa parte do Search também. Beleza? Bom, então até a próxima aula. Espero que vocês tenham curtido. Muito obrigado por estar comigo mais uma aula e até a próxima. Valeu, abração.

---

← [Teste da busca textual no search do genreRepository](../m09-genres-infra-interface-adapters/f336-m09-a19-teste-da-busca-textual-no-search-do.md) · [Corrigindo idioma do fluent validation](../m09-genres-infra-interface-adapters/f336-m09-a21-corrigindo-idioma-do-fluent-validation.md) →
