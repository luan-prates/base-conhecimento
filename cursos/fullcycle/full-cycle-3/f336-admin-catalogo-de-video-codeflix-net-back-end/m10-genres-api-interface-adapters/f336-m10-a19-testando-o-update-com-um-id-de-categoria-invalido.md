---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 19
titulo: "Testando o update com um id de categoria inválido"
duracao: "05:17"
status: transcrita
conteudo_id: 8768
video_id: "5c1788f2-a89a-4722-8c1b-b2e7fc207322"
temas: []
---

# Testando o update com um id de categoria inválido

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Testando os relacionamentos no update](../m10-genres-api-interface-adapters/f336-m10-a18-testando-os-relacionamentos-no-update.md) · [Testando o update omitindo o relacionamento no payload](../m10-genres-api-interface-adapters/f336-m10-a20-testando-o-update-omitindo-o-relacionamento-no.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula, a gente vai dar para o segmento o nosso teste do Update Genre. E a gente testou na última aula os relacionamentos ali, deu tudo certinho. Nesta aula, a gente vai testar a questão... E se eu passar uma categoria... A exílio é uma categoria inválida, não... A exílio é uma categoria que não existe, ele tem que me dar um erro, né? Aquele erro que a gente já conhece, que é o... Aggregate... Related Aggregate, né? Related Aggregate Inveg. Vamos só revisar aqui para a gente pegar certo qualquer erro. Que, inclusive, é o erro que deu no Create, né? Se eu vier aqui no API, Genres... Vamos aqui no Create... É para ele me dar um erro? Exatamente como aconteceu aqui.

**[00:45]** Vamos pegar o... Create Genre Test... With Relation... With Inveg Relation. É, With Inveg Relation. É exatamente esse cara aqui que a gente espera que saia, né? Related Aggregate, né? Related Category ID... ID Not Found. A gente vai trazer esse cara... Vou copiar esses carinhas aqui já. Vou trazer esses caras para cá. Aqui no nosso teste, por enquanto... Opa, esse aqui é o nosso teste, vou abrir aqui o nosso teste. Que é aqui no Update. Ok, Update Test. E a gente vai trazer esses caras aqui. Esse daqui é o teste da relação, né? Então, eu vou pegar um igual a esse até. Na verdade, é impreciso, né? Esse aqui está com um monte de categorias e relacionamentos. Eu posso pegar aquele primeiro.

**[01:30]** Esse daqui. Onde eu não tenho nenhum relacionamento aqui. Não preciso fazer o setup de todos esses relacionamentos. E vai ser a mesma coisa. A mesma coisa que a gente tinha ali no outro. Error... Ran... Inveg... Relation. Ok? Bom, belezinha. Vou pegar esse cara aqui. Colocar aqui também. Show! Ah, bom. Redem por gêneros. Vá. Virei vários gêneros ali. Ok. Aqui eu vou dar um input, né? E aqui... Eu vou criar um cara. Na verdade, eu vou... Até criar aqui antes, né? Var... Random... Guide. Vai ser igual ao nosso... Guide.

**[02:15]** Vá. Guide. Meu Guide. Beleza. Aqui ele vai gerar um Guide Randômico. Eu pego esse cara. Aqui eu... Já passo, né? Que eu vou... Colocar esse cara aqui. Belezinha. Que boa, né? Então, ok. Aqui meu input. Beleza. Vai ter um Guide de uma categoria que não existe. E aqui eu espero, né? Que, na verdade, esse cara vai me retornar um... Um Error Details, né? Problem Details, na verdade. Um Problem Details. Beleza. Então, ele me retorna um Problem Details aqui. Vamos lá. Até aqui tudo certo. E aqui eu coloco justamente o carinha que a gente pegou. Esse cara aqui. Isso, né?

**[03:01]** Espero que o Type seja o nosso RelatedAggregate, né? E aqui seja o nosso RandomGuide. Beleza. Vamos ver se nesse caso ele vai retornar. Vai retornar um Erro com todos esses... Esses carinhas. UpdateGeneral. Nosso cara é esse aqui. Error Invalid Relation. Vamos ver. Ah, na verdade, acho que ele vai dar um erro. Porque eu não rodei o Container do Banco de Dados. Deixa eu pegar aqui o Container do Banco de Dados. Colocar pra rodar. CategoryDB. Opa, na verdade é a End-to-End. Vamos rodar. Agora esse carinha vai dar certo.

**[03:49]** Rodando. Ok. Bom, quebrou, né? Aqui provavelmente ele vai ter retornado um 500. Ah, 422. Approximately. Ah, na verdade é isso mesmo. 422. É o que ele deveria ter retornado mesmo. É porque eu não alterei aqui o quadro do retorno, né? 422. Approximately. Porque, de fato, né? Se eu mandei um ID ali de uma categoria inválida, não dava pra processar aí o que ele recebeu. Então vamos ver de novo. Vamos ver aqui. Rodar. E perfeito. Rodou. Belezinha, então. Passou.

**[04:34]** Error when invalid relation. Passou. Bonitão. Realmente tá dando o que a gente espera quando o relacionamento é inválido. E perfeito. É isso aí que a gente queria fazer nessa aula. E na próxima aula a gente faz um último teste que vai ser, poxa, se eu tiver relacionamento e não passar um novo relacionamento, é para manter o relacionamento que eu tinha antes. Somente fazer esse teste, só pra garantir que tá tudo indo certinho, não tá criando novos relacionamentos. E a gente fecha aí a parte do nosso Update Genre. Beleza? Então na próxima aula a gente faz isso e na próxima a gente faz a parte pra questão de listagem ali do Search. Ok? E já fecha aí também a API do nosso Genres aí. Beleza? Bom, muito obrigado por estar comigo nessa aula. Até a próxima e abração. Valeu.

---

← [Testando os relacionamentos no update](../m10-genres-api-interface-adapters/f336-m10-a18-testando-os-relacionamentos-no-update.md) · [Testando o update omitindo o relacionamento no payload](../m10-genres-api-interface-adapters/f336-m10-a20-testando-o-update-omitindo-o-relacionamento-no.md) →
