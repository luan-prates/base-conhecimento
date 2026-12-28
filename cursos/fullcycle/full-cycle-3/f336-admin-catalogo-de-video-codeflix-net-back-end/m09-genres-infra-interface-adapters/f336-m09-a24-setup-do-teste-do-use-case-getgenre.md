---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 24
titulo: "Setup do teste do use case GetGenre"
duracao: "06:02"
status: transcrita
conteudo_id: 8512
video_id: "bbf43ec0-fc0c-4ccb-a0e3-c1aaa6ac80fc"
temas: []
---

# Setup do teste do use case GetGenre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Implementando a busca ordenada do Search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a23-implementando-a-busca-ordenada-do-search-no.md) · [Teste integrado do use case GetGenre quando há o item](../m09-genres-infra-interface-adapters/f336-m09-a25-teste-integrado-do-use-case-getgenre-quando-ha-o.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. E nessa aula aqui a gente vai dar para o segmento aí, né, a gente vai partir para os testes dos use cases, testes de integração dessa vez, dos use cases relacionados à nossa entidade de rede de agregação Jammer, ok? Então, bora lá! Vou fechar esses aqui que a gente estava utilizando na última aula. Vou fechar, na verdade, minimizar tudo aqui. E vamos lá, então, os nossos testes estarão aqui nos testes, né, Integration Tests, agora a gente vai testar os use cases aqui na application, use cases, e a gente tem Category, a gente vai criar um Genre aqui, ok, Genre, beleza. A gente vai criar aqui também o nosso Common, Common, ok.

**[00:45]** E aqui no Common a gente cria a nossa Fixture, né, a nossa Fixture Common, a gente chamou ali a categoria de Category, Use Cases, Base Fixture, aqui a gente vai chamar de Genre, Use Cases, Base Fixture, vamos já criar ela, então. Genre, Use Cases, opa, Genre, Use Cases, Base Fixture. Beleza, deixa eu só ver aqui, na verdade eu escrevi o Common aqui, bonitinho, né, Common, ok. Bom, perfeito, então. Aqui a gente vai trazer o... a gente vai guardar, na verdade, né, a nossa Base Fixture, Base Fixture, deixa eu só puxar aqui, Using, ok, Base Fixture, até aqui tudo certo, também vou remover aqui essas carinhas, ok, essa carinha vai ser public, ah, é isso.

**[01:47]** E, na verdade, não sei se no automático, né, que eu alterei aqui, mas me parece que o Visual Studio corrigiu aquele probleminha, que sempre aparecia tudo junto aqui, mas show. Ok, essa vai ser a nossa Base Fixture, conforme os testes forem evoluindo a gente vai incrementando ela, beleza. Aqui ainda a gente vai criar, então, o nosso teste do Get, né, a gente vai fazer, signo na mesma ordem aqui, na verdade, a mesma ordem não, né, signo a mesma dinâmica, né, Get Category, então a gente vai ter um Get Genre. Add, Get Genre, ok. E esse Get Genre a gente vai ter as duas classes, né, vamos lá, Class, que vai ser o nosso Get Genre Test, ok, e o nosso Get Genre Test Fixture, vamos voltar lá, vou até copiar o nome aqui para ficar mais fácil, Add, New Class, Get Genre Test Fixture, ok.

**[02:53]** Deixa eu só remover esse status, beleza, vai ser Public também. Bom, já vou criar aqui a Collection, né, Public, ok, vamos lá. Vai ser uma, não é uma, Public, Class, Get Genre Test Fixture Collection, Get Genre Test Fixture Collection, e esse cara vai herdar da E-Fixture Collection, na verdade, E-Collection Fixture, né, E-Collection Fixture, vamos ver, E-Collection Fixture, ok, e aqui a gente deixa, ah, na verdade aqui a gente passa a nossa fixture, né, beleza, e aqui a gente coloca o nosso Collection Definition, e o nome, né, Name of, e aí eu passo esse carinha aqui, ok.

**[03:57]** Bom, por enquanto é isso, a gente não precisa ainda fazer nada aqui da fixture, a gente não sabe bem o que a gente vai precisar, a gente está por cima, mas vamos esperar a gente precisar para a gente voltar aqui, e agora a gente vai lá no nosso Get Genre Test, e aqui esse carinha vai ser Public também, ok. Ah, na verdade a nossa fixture, aqui no nosso Get Genre Test Fixture, ela herda do nosso Genre Use Cases Base Fixture, ok, que a gente criou agora há pouco, né, e aí o que for geral para todas as fixtures aí dos nossos Use Cases de Genre, a gente coloca ali, o que for específico de cada Use Case, a gente vai colocando nos Use Cases, Belezinha, bom, então vamos lá, vamos seguir para o nosso teste, né, Get Genre Test, aqui a gente coloca a Collection que ele vai usar, tá vendo aqui, vou só remover aqui o que ele não está usando, ok, Collection, e aqui a gente importa o Alex Unit, e a Collection vai ser Name of, Get Genre Test Fixture, aqui a gente já coloca, então, Private, Red Only, e vai ser o nosso Get, na verdade a nossa fixture mesmo, né, fixer, opa, na verdade o tipo dela, fixer, beleza, e aí a gente gera um construtor aqui já, Generate Constructor, a gente mantém ele, e beleza, eu posso até trocar para ser um construtor de Free Expression.

**[05:39]** Ok, bom, aqui a gente fez aí pelo menos o setup, né, para o nosso teste, e acho que para a aula não ficar muito grande, a gente vai fechar aqui no setup, do nosso teste aí do Get Genre, e na próxima aula a gente parte para descrever o primeiro teste, e partir para implementar também, beleza? Bom, até a próxima aula, muito obrigado por estar comigo, e valeu, hein, abração.

---

← [Implementando a busca ordenada do Search no GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a23-implementando-a-busca-ordenada-do-search-no.md) · [Teste integrado do use case GetGenre quando há o item](../m09-genres-infra-interface-adapters/f336-m09-a25-teste-integrado-do-use-case-getgenre-quando-ha-o.md) →
