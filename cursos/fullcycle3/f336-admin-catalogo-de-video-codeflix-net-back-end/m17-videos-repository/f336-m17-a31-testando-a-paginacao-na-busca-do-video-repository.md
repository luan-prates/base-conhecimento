---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 31
titulo: "Testando a paginação na busca do Video Repository"
duracao: "05:38"
status: transcrita
conteudo_id: 10394
video_id: "70a7603e-febb-4b5c-84aa-0e4b535099fd"
temas: []
---

# Testando a paginação na busca do Video Repository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Testando a busca vazia](../m17-videos-repository/f336-m17-a30-testando-a-busca-vazia.md) · [Implementando a paginação da busca no Video Repository](../m17-videos-repository/f336-m17-a32-implementando-a-paginacao-da-busca-no-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda a mais uma aula. E, bom, nessa aula aqui a gente vai dar prosseguimento, né, e a gente vai testar agora a questão da paginação, beleza? Vamos lá, então. Eu vou só pegar aqui o nosso repository, né, teste, que é o teste que a gente está fazendo. A gente já fez ali o teste, tanto o teste da búsqueda comum, a gente fez também o teste aqui com a, né, com a búsqueda vazia, e a gente vai fazer agora um teste, né, referente à paginação, ok? E aí, referente à paginação, a gente vai trazer essa galera toda aqui mesmo, novamente, só pensando, né, na verdade a gente não precisa testar se trouxe tudo certinho novamente, né?

**[00:46]** A gente pode testar aqui uns dois itens aqui, aí a gente testa o ID, o Title e a Description, e já está bom, né? O restante a gente testou naquele outro teste ali, está tranquilo. A gente vai fazer um teste com relacionamento, que aí, novamente, a gente vai lá e testa tudo. Mas, por enquanto, está ok aqui. Nesse teste aqui vai ser focado na paginação, a gente não precisa fazer isso, não, né? Search, aí vamos por aqui, Search Pagination, que vai ser o teste da paginação. Search Pagination, belezinha, pega esse cara, vem aqui. Search Pagination, beleza, Integration, Repository, Repositories, ok. Dessa vez aqui, eu vou pegar e vou cadastrar alguns, e aí eu vou buscar, né? Só que a gente, aqui, esse Items, o Count, bom, a gente vai ter que fazer um pouquinho diferente.

**[01:36]** Mas, vamos lá, e aí o Item, eu pego o Result Item, aqui está belezinha, é porque eu vou testar. Mas, bom, eu vou pegar um exemplo lá no nosso General Repository, por exemplo. Se a gente vier aqui no teste da paginação, o que vai estar aqui, né? Search Returns Items, Search Returns Pagination, isso. Esse carinha aqui, é legal a gente pegar, e também, né, os nossos parâmetros. Então, vamos lá, esse carinha aqui agora, na verdade, vai ser um Theory, Theory, ok. E aí, esse Theory, a gente coloca aqui alguns carinhas, e aqui a gente coloca também alguns parâmetros.

**[02:28]** Igual a gente colocou lá no outro, no nosso General. Belezinha até aqui, e bom, beleza, a gente já sabe os parâmetros, né? E aí a quantidade para ser gerada, então aqui, a gente já vai agora ter uma quantidade a ser gerada. Quantity Generate, uma quantidade a gerar. O nosso Page, agora também a gente já vai receber, então aqui a gente passa o que a gente recebeu ali, né? O Per Page, a gente passa também. E o Expected Quantity Items, a gente passa aqui no Items, Should Have Count, esse cara aqui. A quantidade total, ela tem que bater sempre, né, com o Example List Total, isso tem que continuar batendo, né?

**[03:18]** Meu Current Page bater com meu Current Page do Input, Per Page bater com Per Page do Input, Total, continuando sempre sendo Total ali, o Items Not Null, o Items bater com a quantidade esperada, e aí cada item tem que realmente ser um item correspondente ao que a gente passou. O que a gente fez aqui, na verdade, a gente está passando uma quantidade de itens para gerar, aí, por exemplo, eu passo a página 1, passo que eu quero 5 itens por página, então eu espero que ele me retorne 5 no total. Se eu crio 10, passo a página 2 de 5 para ele pegar os 5 itens, eu quero que tenha mais 5. Até aí tudo certo, né? Mas agora, se eu gero 7 e tento pegar a página 2 pegando intervalos de 5, eu espero que ele me traga 2, enquanto que se eu gero 7 e tento pegar a página 3 de um intervalo de 5, espero que ele retorne 0.

**[04:08]** É isso que eu estou dizendo aqui, né? Esses são os testes que eu estou fazendo aqui, e colocando aqui, então, para testar a paginação, se ela está vindo bonitinha e certinha quanto a isso, né? Aqui a gente deixa os valores de full, certo, aí a gente cadastra os vídeos e testa aqui. Bom, acredito eu que o nosso teste da paginação está ok, né? Claro, a gente não implementou ainda, não vai passar, mas eu acho que a implementação a gente quebra, né? Fazer uma aula focada na implementação, porque ela vai demorar um pouquinho mais, vai ser um pouquinho mais complicadinha, né? Bom, já está em 6 minutos de vídeo, então acho que dá para a gente quebrar, vai ficar umas duas aulas, uma de 6 e uma de uns 10 minutinhos. Vamos ver aqui.

**[04:55]** Ok, nada passou, né? Aqui ele está falando que ele esperava 5 itens, né? Porém, veio 10, claro que veio 10, né? A gente não está fazendo nada de paginação, tudo que a gente está querendo a gente está trazendo, né? Então, achou 7, quando a gente criou 7. Então, na próxima aula a gente vai fazer isso, a gente vai fazer de uma maneira que ele trabalha essa paginação, né? Recebeu, poxa, criei 10 itens, mas aí se eu pego a página 1 de 5, né? De 5 itens por página, vai retornar só 5 itens, e assim por diante. E aí, verificando se os itens que estão retornando são itens realmente que foram os itens que a gente criou. Belezinha? Bom, muito obrigado por estar comigo mais uma aula, e na próxima aula a gente parte aí para, de fato, implementar essa feature lá no nosso repositório, beleza? Obrigadão e até a próxima. Valeu!

---

← [Testando a busca vazia](../m17-videos-repository/f336-m17-a30-testando-a-busca-vazia.md) · [Implementando a paginação da busca no Video Repository](../m17-videos-repository/f336-m17-a32-implementando-a-paginacao-da-busca-no-video.md) →
