---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 23
titulo: "ListGenre deve retornar uma lista vazia quando o repositório retorna vazio"
duracao: "05:00"
status: transcrita
conteudo_id: 8382
video_id: "c2bbf981-a821-46be-acbc-b649d8688791"
temas: []
---

# ListGenre deve retornar uma lista vazia quando o repositório retorna vazio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Refactoring do ListGenres para melhor legibilidade](../m08-use-cases-genre/f336-m08-a22-refactoring-do-listgenres-para-melhor-legibilidade.md) · [Testando o ListGenre com os parâmetros default do input](../m08-use-cases-genre/f336-m08-a24-testando-o-listgenre-com-os-parametros-default-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na taula que a gente vai dar prosseguimento aos nossos testes do ListGeneral, o próximo teste que a gente vai fazer vai ser o teste referente ao retorno vazio. Se o nosso repositório der um retorno vazio para o nosso ListGeneral, é esperado que o ListGeneral retorne também vazio para o nosso client que chamou o ListGeneral, o cliente do UseCase, que vai ser o Controller e etc. Mas é esperado que ele retorne vazio, não é esperado que ele dê um accept, não é esperado que ele faça nada de diferente. É esperado que ele retorne vazio também. A gente vai fazer esse teste só para garantir que no evoluir da nossa aplicação isso continue sendo uma verdade, sempre que retornar vazio, acaba retornando vazio para o cliente que chamou, que utilizou a nossa classe, o nosso UseCase, na verdade, nesse caso.

**[00:50]** Beleza? Então vamos lá. Se a gente for lá nos nossos testes, aqui no ListGeneral, Testes, Uintestes, Application, General, ListGeneral, né? A gente já tem um teste aqui, que ele é o teste que, bom, se eu mando aqui ele traz exatamente o que veio. E eu vou fazer um segundo teste que vai ser o Empty. Que vai ser o ListEmpty. Empty. Só isso mesmo, o ListEmpty. Ok. Então vamos lá. GeneralRepository. Vou alterar ele, não vou precisar dele mesmo. O nosso GeneralList aqui eu posso tirar. Eu posso até já fazer aqui ele retornar um carinha vazio.

**[01:37]** Vai retornar um new. Eu acho que vou precisar passar aqui um newList, né? List. General. Deixa eu só pegar aqui. NewListGeneral, só criar vazio mesmo. Ok. Beleza, o List é vazio, né? Input Page. Esse cara aqui gerou um input. Ah, ok. Eu posso deixar ele gerando um input aleatório mesmo. Ok. Bom, vai retornar vazio. E o total vai ser zero. Porque veio vazio e não tinha nada. É, não necessariamente vai ser zero, né?

**[02:22]** Eu posso deixar. Porque vai que a pessoa tentou pegar um item. Digamos, tem 10 itens. Mas ela tentou pegar o item da página 20. Sendo que tem só 10 itens. Então a página 20 vai estar vazia. Eu deixei ela no vazio. E o restante aqui eu vou deixar ele igual mesmo. Ele vai acabar trazendo esse total. Vai trazer essa galerinha aqui também. Beleza. Então o Search aqui eu dou um return nesse cara. Que vai retornar de tamanho vazia. Ok. Use Case Missed Output. Aí eu pego o Output. O Page tem que bater com o que veio do Output Search. Também esse cara. Total. E o Item tem que ser vazio igual era vazio ali também. É só isso mesmo que eu quero garantir. Aqui eu estou fazendo um For Each. Não vai ter nada. Então não precisa mais desse For Each. Quero verificar se de fato ele chamou o nosso repositório certinho.

**[03:08]** E é isso. Esse teste aqui eu acho que vai ser bem, bem tranquilo. Vamos lá. Vamos rodar ele. E em tese é para ele retornar vazio aqui já. Vamos sem precisar implementar nada. Bom, retornou. É legal fazer esse teste porque às vezes quando evolui vai ter muita regra ali. Ou alguma coisa assim. E pode ser que isso em algum momento acabe dando ruim. Acabe que alguém faz algo ali que vai esperar que tenha item. E aí não tem e vai quebrar. Ou seja, o teste que a gente está escrevendo aqui. Nessa situação aqui é bem, bem tranquilo. Porque ele realmente vai passar. Até bem rápido ele vai escrever. Mas é pensando na evolução mesmo. É pensando aí nos testes de agressão. Eu quero garantir esse comportamento. Mesmo que evolua bastante. Beleza? Então por isso que a gente fez.

**[03:53]** E bom, nessa aula aqui vai ser isso. Vai ser esse teste aí. Ele é bem tranquilo. Mas é bem legal fazer. É importante a gente ter ele. E na próxima aula a gente parte para o nosso teste ali também. Referente aos valores defaults, digamos. Se eu não passar nada para o meu input. E só criar um input e mandar. Ele tem que me retornar alguns valores defaults. No Gist Categories a gente fez algo parecido ali. A gente testou os valores defaults. Testou passando um parâmetro. Testou passando dois. Passando três parâmetros. Depois a gente vai falar. Na próxima aula a gente vai falar um pouco sobre isso. Eu vou fazer de uma outra maneira nesse teste aqui. Apenas para mostrar uma outra maneira. Onde eu não vou fazer todos os testes. Eu só vou mandar um input vazio. Não vou criar nada. Vou só dar um input ali e mandar. E aí depois eu testo os valores defaults.

**[04:39]** Que foram chamados internamente no nosso repositório. É o search. Eu só faço esse teste aqui para ver se bateu os valores defaults que eu queria. Beleza? E bom, nessa aula foi isso. Na próxima aula a gente parte para essa questão do teste com os valores defaults. E aí a gente finaliza o nosso Gist Generals. Beleza? Até a próxima aula. Muito obrigado por estar comigo mais uma aula. E até lá. Abração. Valeu.

---

← [Refactoring do ListGenres para melhor legibilidade](../m08-use-cases-genre/f336-m08-a22-refactoring-do-listgenres-para-melhor-legibilidade.md) · [Testando o ListGenre com os parâmetros default do input](../m08-use-cases-genre/f336-m08-a24-testando-o-listgenre-com-os-parametros-default-do.md) →
