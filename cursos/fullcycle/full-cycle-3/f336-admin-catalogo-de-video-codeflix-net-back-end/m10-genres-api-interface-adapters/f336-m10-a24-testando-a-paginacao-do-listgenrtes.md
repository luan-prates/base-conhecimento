---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 24
titulo: "Testando a paginação do ListGenrtes"
duracao: "07:31"
status: transcrita
conteudo_id: 8814
video_id: "ba2ca33f-5d89-4eed-8488-2eebe4889256"
temas: []
---

# Testando a paginação do ListGenrtes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando endpoint ListGenres vazio](../m10-genres-api-interface-adapters/f336-m10-a23-testando-endpoint-listgenres-vazio.md) · [Testando a busca textual do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a25-testando-a-busca-textual-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, então, a gente vai testar a questão da paginação, né? Bom, a gente pode pegar aqui um exemplo, uma base, que a gente fez ali nos testes de integração. Se eu vier aqui, Integration Tests, né? Applications, Use Cases, Genre, List Genres. E vou pegar aqui uma base do que a gente fez. Primeiramente, a gente fez o nosso teste... Na verdade, vamos já direto no nosso List Genres Paginated, né? Então, aqui eu pego alguns Inline Commands e executo, né? Pra receber os Outputs que eu espero. Aqui eu posso copiar esses caras, exatamente iguais, até aqui, né?

**[00:45]** Trace a gente deixa. Esse carinha aqui também eu vou pegar, vai ser exatamente igual. Vou gerar aqui um Exemplos, né? Exemplo Categories. Na verdade, Categories a gente nem precisa, porque, como eu falei, a gente não vai testar os relacionamentos ainda. Vai deixar os relacionamentos para o final. Então, por enquanto, a gente vai fazer com esses carinhas que a gente pegou aqui. Vou, primeiramente, copiar esse cara. Na verdade, eu vou copiar o de cima, né? Porque esse daqui já está sem os Asserts aqui debaixo. Peguei esse cara. Vou colocar aqui. Ok. Então, o nome desse cara vai ser Paginated, né? List Paginated. Ok. List Paginated.

**[01:31]** Vou pegar esse cara e colocar aqui. List Paginated. Ok, Gema, List Gemas, Endpoints, Ok, tudo certo aqui. List Paginated. Certo, eu vou gerar alguns itens, mas, primeiro, eu vou trazer, então, aqueles carinhas pra cá. Esses Inline Datas aqui. E, bom, pra dar certo, isso tem que ser Theory, né? Theory. Ok. Então, certo, está reclamando porque ainda não tem os parâmetros. Vamos trazer os parâmetros também. Ok, agora estamos com os parâmetros também. Bom. Certinho, então, vamos lá. Vou deixar quebrado aqui mesmo. Esses carinhas vão vir daqui, que ele está reclamando.

**[02:17]** Theory Method List Paginated on Test Flats does not use parameters or quenches. Ah, ok. Vamos lá. Quenches to Generate. A gente vem aqui e coloca nesse cara a quantidade a ser gerada. Perfeito. A página que eu quero pegar na listagem, né? Então, aqui no Page, eu passo a página que eu quero. A quantidade por página eu pego aqui embaixo. Na verdade, eu coloco aqui embaixo, né? E Expected Quenched Items eu venho aqui e coloco a quantidade que eu espero. Espero que o total seja esse. E eu espero também que, na verdade, o total tem que ser o Quenched Generated, né? Quenched to Generate.

**[03:06]** Quenched to Generate. Ok. E esse total aqui é o total que veio, né? É o Data Count, que é isso que eu espero que seja aquele total. Expected Quenched Items. E, bom, em tese, é isso aqui, então. Vamos ver se está funcionando, belezinha? Run. Porque, bom, ali eu passo os valores, né? Esses números... Bom, por exemplo, né? Talvez, se você não se lembra, a gente coloca aqui. Poxa, eu quero gerar 10 itens. E aí eu quero pegar a primeira página, né? Quero pegar 5 por página, então eu espero que retorne 5 itens. Ou, se eu gerar 7 itens e pegar a segunda página, então...

**[03:52]** E pegar 5 por página, eu espero que venha somente 2 itens, né? Essa é a lógica que a gente fez, que está sendo testada aqui. Vamos ver? E que quebrou? Vamos ver o que que quebrou aqui. Uma passou, as outras quebraram. Então, vamos lá. Expected Output Meta Total to be 10, but found 34. Acho que alguma coisa ali a gente... Encontrou 34. Vamos verificar, né? Encontrou 24, encontrou 17. Bom, sinal de que ele não está... Não está zerando. Então, o que eu acho que a gente vai precisar fazer aqui, vai ser somente zerar. O nosso...

**[04:40]** O nosso banco de dados, né? Então, eu vou ter que adicionar aqui um dispose nesse cara. Só para zerar o banco de dados todas as vezes no final. Ok? Então, vamos lá. Vamos pegar aqui um carinha. Nosso ListGenera API aqui, ele também vai ser disposable. Disposable. Parar de ir disposable, né? Using System, beleza. E aí eu implemento o nosso dispose. Eu acho que ele vai ter implementado aqui para baixo. Vou ver aqui o dispose, ok. E nesse dispose eu posso usar a nossa fixture. .CleanPersistence Ok, então, então a gente vai ter que...

**[05:30]** Ok, então em tese é para agora, né? Ele limpar sempre ao final de cada teste. Vamos rodar aqui. Rodar esse carinha novamente. E bom, agora então é para ele limpar e é para os totais baterem ali. Vamos ver. Os outros a gente não tinha pego esse problema. Porque nos outros a gente... Ah, apesar disso aqui eu também estou salvando esse cara, né? Deixa eu só ver aqui. FixerPersistence.InsertListGenerals Esse InsertListGenerals aqui... Vamos ver como que ele está procedendo internamente. InsertListGenerals, ok. AddRange e SaveAsync É, realmente eu não tenho...

**[06:17]** Eu não fiz nada aqui que limpasse o banco. Então realmente eu vou precisar do dispose ele limpando. Vamos ver aqui. Agora passou. Agora passou por quê? Porque está limpando sempre o banco de dados, né? Ele roda o teste, limpa. Esse dispose é chamado a cada final de cada teste, né? A final de cada método de teste. Ele chama o dispose para fazer essa limpeza. Então, perfeito. Está limpando aí. Tudo belezinha. E na verdade depois eu vou passar, né? Não vou passar na aula, mas vou passar colocando esse dispose nos demais testes também. Para garantir que não vá dar problema no futuro. Mas lá não estava dando problema. Porque muitas vezes a gente chamava, né? O próprio... A própria ferramenta, né? Do banco ali passando o true ou o false, né? O próprio contexto.

**[07:02]** Mas o ideal seria que colocasse esse carinha em todos os outros testes de end-to-end, né? Não todos os testes, todos os testes. Mas aqui nos end-to-end a gente coloca esse carinha só para a gente não ter esses problemas. Beleza? Mas, bom. A listagem está dando certo. A paginação deu certinho. Na próxima aula a gente parte aí para a questão de ordenação, ok? Na verdade a próxima aula a gente parte para a questão de busca textual. Depois a gente... A ordenação ficou pelo final. Beleza? Bom, obrigado por estar comigo. Até a próxima aula e valeu, hein? Abração.

---

← [Testando endpoint ListGenres vazio](../m10-genres-api-interface-adapters/f336-m10-a23-testando-endpoint-listgenres-vazio.md) · [Testando a busca textual do ListGenres](../m10-genres-api-interface-adapters/f336-m10-a25-testando-a-busca-textual-do-listgenres.md) →
