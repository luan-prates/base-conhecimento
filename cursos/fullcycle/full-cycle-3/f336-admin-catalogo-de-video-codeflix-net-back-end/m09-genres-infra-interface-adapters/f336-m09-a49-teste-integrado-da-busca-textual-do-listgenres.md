---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 49
titulo: "Teste integrado da busca textual do ListGenres"
duracao: "06:16"
status: transcrita
conteudo_id: 8673
video_id: "8f1293ea-f072-4417-9124-f58b10560edb"
temas: []
---

# Teste integrado da busca textual do ListGenres

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste integrado da paginação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a48-teste-integrado-da-paginacao-do-listgenres.md) · [Teste da ordenação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a50-teste-da-ordenacao-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nessa aula a gente vai dar sequência. Na última aula a gente fez ali a busca, o teste da paginação. Nessa aula a gente vai fazer o teste da nossa busca textual, beleza? E, no fim, vai ser, mesmo que a gente fez ali na última aula, vai ser bem rápido até, a gente vai testar pegando uma base lá no nosso repositório, né? Então, vamos fazer aqui, search by text, search by text, opa, search by text. Vou remover aqui, apesar de que a gente vai utilizar também, né? Mas eu vou remover aqui e a gente vai lá no nosso repositorio, né? General Repository Test. E aqui, o search por texto foi exatamente isso aqui, né?

**[00:45]** Aqui eu até tenho algumas aqui que eu acabo gerando, né? Catch Example List by Names, e aí ele já gera com esses nomes. Vamos ver se a gente já tem esse carinha lá também. Eu vou pegar esse carinha aqui, vou pegar esses parâmetros aqui, e vou pegar esses Inline Datas aqui. Vamos voltar aqui no nosso teste. Vamos colocar aqui, né, esses Inline Datas primeiro, beleza. Bom, parâmetros aqui também a gente vai seguir com os mesmos parâmetros. Ok, então agora pelo menos já vai parar de dar esses erros aqui. Opa, ficou errado o nome ali, né? Search by Text, aqui também é Search by Text. Ok, ele só está reclamando aqui porque a gente não utilizou, né? E vamos então colocar para gerar os gêneros daquela maneira que a gente fez lá.

**[01:33]** Esse cara aqui. Ok, então belezinha. A gente pôs aqui Catch Example List by Names. Vamos remover esse cara daqui. Esse cara aqui eu não tenho? É, ainda não tenho. Então o que eu farei vai ser vir aqui no nosso teste. Cadê o nosso teste? Esse de cima aqui? Não. General Repository Test. Vamos só pegar aqui o Search by Text. Search Return Relations by Names. Search by Text. Esse cara aqui. E aqui vamos fazer um método igual a este. Lá no nosso... Na nossa fixture, né? Também lá do nosso use case. Então aqui no List General Text.

**[02:18]** A gente vai lá na nossa fixture. Nossa fixture eu acredito que ela não tenha, né? List Gen... Na verdade aqui, aqui na fixture. Nossa fixture não tem nada. Ela está nesse cara aqui. Get Example List Generals. É, a gente ainda não tem nada que gera ali com os nomes. Então eu vou vir aqui, Get Example List Generals. A segunda versão dela. Vai ser esse cara aqui. Ele dá um Get Example List Generals by Name. Aí eu passo os nomes. Então ele, pra cada nome, ele dá um Get Example Generals passando o name. E aí se eu pego aqui. Eu tenho tudo aqui opcional, né? Ele passa somente o name. O restante é opcional. Então ele vai acabar gerando ali o restante, né? Randômico. Beleza? Então agora eu já tenho esse cara.

**[03:03]** Vou voltar lá no nosso teste do List General Test. Ok. Cadê o Search by Text? Aqui esse cara. Beleza, agora ele já encontrou. Agora eu já tenho, né? Então ele vai criar esses filmes aqui. Perdão, né? Esses gêneros aqui. Beleza? E ok. E aí ele vai gerar umas categorias também. Aqui no Example Generals. Eu vou botar Example Generals aqui, né? Ele vai fazer a mesma coisa. Ele vai inserindo relações ali, randômicas. Ok. Aí ele vai vir aqui, gerar as categorias, né? Criar as classes de relacionamento. E ele vai inserir esses caras. Na verdade ele vai criar, né? E aqui ele insere todos, belezinha? Igual a gente já fez.

**[03:49]** E lá no nosso teste, esse cara aqui, a gente espera que ele seja. A gente tem que expect quantity total items. Esse cara aqui vai mudar também. Então aqui no total, eu vou mudar pra esse cara. Eu tenho outro carinha também, que é esse cara aqui, que é o expect quantity items returned. Que é o tanto que vai retornar, então é o do count. Should have count. Então a contagem tem que bater com esse, porém o total tem que bater com esse. Ok? E bom, o page, o per page eu já passei. São esses carinhas. Só que aí o search eu não passei, né? Então aqui no meu no meu input. Cadê o input? List. Use case. E aqui o input. Aqui eu só tava passando page e per page agora eu passo também aqui a busca. É o próximo cara, já é o meu search.

**[04:36]** Então eu já passo aqui o search. Então agora é pra ele retornar esses carinhas aqui. Realmente é pra bater com o que eu passei. E é pra ele retornar os carinhas que tem o nome parecido ali, né? E aí aqui ele faz um for it pra ver se tá batendo. Mas só de bater o número de itens ali, eu já sei que ele conseguiu filtrar certinho, né? Que é o melhor jeito. Eu não preciso nem verificar o nome. Mas eu poderia também fazer aqui o search, né? E vir aqui, talvez poderia ser algo legal de se fazer também. Vamos lá. Vai ser o nosso output item. Name. É que aqui vai depender muito do que eu... Ah, eu tô filtrando pelo name mesmo, né? Choose.

**[05:22]** Contain. Contain. E aí eu passo o search aqui. Bom, ele também tem que trazer somente o que bate ali com o search. Ok? Então vamos olhar esse cara pra ver se tá tudo funcionando. Tá tudo belezinha. É esse cara aqui, né? É o nosso search by text. Vamos abrir ele aqui e vamos rodar. Vamos ver se ele vai realmente filtrar aí pela busca textual. E beleza. Tá realmente filtrando tudo certinho pela busca textual, que é o que a gente esperava, né? Já tá ali utilizando o repositório, já um teste de integração completo, tá filtrando bonitinho. E bom, essa aula é isso então. A busca textual também tá ok. Na próxima aula a gente parte pros próximos casos de teste aí e a gente já tá finalizando o nosso use case do ListGenera. Beleza?

**[06:11]** Bom, muito obrigado por estar comigo em mais uma aula e até a próxima, hein? Abração. Valeu!

---

← [Teste integrado da paginação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a48-teste-integrado-da-paginacao-do-listgenres.md) · [Teste da ordenação do ListGenres](../m09-genres-infra-interface-adapters/f336-m09-a50-teste-da-ordenacao-do-listgenres.md) →
