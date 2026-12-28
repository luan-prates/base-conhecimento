---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 25
titulo: "Recapitulando"
duracao: "04:27"
status: transcrita
conteudo_id: 8384
video_id: "ecff4385-c766-4eb9-b8b8-9d2873340599"
temas: []
---

# Recapitulando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Testando o ListGenre com os parâmetros default do input](../m08-use-cases-genre/f336-m08-a24-testando-o-listgenre-com-os-parametros-default-do.md) · [Introdução do capítulo](../m09-genres-infra-interface-adapters/f336-m09-a01-introducao-do-capitulo.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula aqui, é como de costume, a gente vai fazer uma revisão do que a gente viu nesse capítulo. Então, vamos lá! Bom, nesse capítulo aí, conforme a gente viu, a gente trabalhou nos Use Cases, que é o segundo círculo aqui da nossa arquitetura, seguindo de dentro pra fora, é o nosso segundo círculo, os Use Cases, que são, de fato, os casos de uso da nossa aplicação. Criar um gênero, editar um gênero, deletar um gênero, são os casos de uso que os usuários podem fazer aí no nosso sistema. Então, foi isso que a gente trabalhou, foi isso que a gente criou. E no próximo capítulo, a gente vai partir aqui pra parte de infra, ou interface adapters, na parte dos gateways, criando o nosso repositório, a implementação do repositório. Até aqui, nesse capítulo, inclusive, a gente fez o contrato do repositório, colocou ali tanto as operações de create, de delete, de update, como também as operações de search.

**[00:55]** A gente criou ali o searchable repository também, colocou o contrato do searchable repository no nosso general repository também, foi bem legal. E vamos ver aí os Use Cases que a gente fez. A gente está criando o nosso segundo agregado, os Use Cases referentes à nossa segunda agregação, os gêneros. A gente já fez categorias nos capítulos passados, e agora a gente focou nos gêneros. Então, a gente fez o create, o delete, o get e o update, seguindo bem os modos que a gente já vinha fazendo, seguindo o TDD, seguindo as três leis do TDD, eu não escrevo o código de produção, até que eu tenha um teste falhando para escrever, eu não escrevo o teste além do que eu preciso para um teste falhar, e eu não escrevo o código de produção além do que eu preciso para fazer aquele teste passar.

**[01:40]** Então, as três leis do TDD do Albert Marsh, do Clean Code, a gente usou e está usando bastante. Outra coisa legal também que a gente fez, a questão da relação entre duas agregações, a relação entre dois agregados diferentes, usando id, e não usando referência, igual muitos ORMs pregam, às vezes a gente vai seguir na onda do ORM, e a gente coloca a referência, por exemplo, o gênero iria acabar tendo uma lista de categories, não que esteja errado, é um padrão também, dá para aplicar. Mas se a gente for ver o que o Valgar não fala, no livro da capa vermelha, ele é bem categórico no capítulo, ele coloca até como uma regra, de a gente referenciar agregações diferentes, quando elas têm relação, pelo id, usando id.

**[02:28]** Poderia usar um value-over para encapsular esse id? Poderia também, ele inclusive no livro, no exemplo dele, ele usa, mas a gente poderia usar a lista de id, igual a gente fez também. Então, ele indica usar sim, para a gente garantir o desacoplamento entre agregações, e também garantir um limite bem, digamos, bem visual, bem fácil de entender o limite daquele agregado. Porque, às vezes, se eu tenho uma lista de categorias, e eu faço a referência das entidades de categoria ali dentro, às vezes eu não sei se aquilo é um outro agregado, ou aquilo é uma entidade que faz parte da minha agregação. Aí pode acabar ficando um pouco confuso mesmo. Então, dessa maneira, eu acho super legal, acho a melhor maneira também, em relação a gente ser agregado, ser pelo id mesmo, por exemplo, produto e cliente.

**[03:15]** O produto, ou perdão, pedido. Pedido e cliente, né? Bom, o pedido foi feito por um cliente, mas lá na nossa agregação pedido, a gente tem código do cliente, a gente não tem uma referência do cliente diretamente, porque são duas agregações apartes. Então, a gente tem benefícios em deixá-las bem desacopladas, bem separadinhas, deixar os limites bem claros. Então, bom, foi isso aí. Um dos destaques do que a gente fez nesse capítulo é essa questão do relacionamento por id, que é bem legal mesmo, seguindo um pouco da literatura do Valgarno. E foi isso, então, no nosso capítulo. A gente fechou a parte de gêneros, na verdade, fechou a parte do nosso application e os use cases do gênero. Na próxima aula, a gente inicia o próximo capítulo, onde a gente vai estartar a parte de infra, a parte dos gateways, do interface adapters, e criar a nossa implementação do repositório, o contrato do repositório que a gente fez, nesse capítulo, inclusive.

**[04:11]** A gente trouxe ali o searchable repository, o contrato também do generic repository com as operações padrão, com as operações de search. E aí, no próximo capítulo, a gente parte para implementar esse cara, de fato, trazer o entity framework ali, criar o nosso repositório, de fato, e fazer muito teste de integração dessa vez. Beleza? Bom, muito obrigado por estar comigo mais nesta aula, muito obrigado por estar comigo em mais um capítulo, e até a próxima aula e o próximo capítulo. Abração. Valeu!

---

← [Testando o ListGenre com os parâmetros default do input](../m08-use-cases-genre/f336-m08-a24-testando-o-listgenre-com-os-parametros-default-do.md) · [Introdução do capítulo](../m09-genres-infra-interface-adapters/f336-m09-a01-introducao-do-capitulo.md) →
