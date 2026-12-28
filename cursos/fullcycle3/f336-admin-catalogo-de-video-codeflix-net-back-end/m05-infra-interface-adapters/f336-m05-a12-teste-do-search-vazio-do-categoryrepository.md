---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra - Interface Adapters"
aula: 12
titulo: "Teste do search vazio do CategoryRepository"
duracao: "03:01"
status: transcrita
conteudo_id: 7915
video_id: "f65723e1-bd59-4f07-8d91-0974ee0dea2d"
temas: []
---

# Teste do search vazio do CategoryRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra - Interface Adapters](f336-m05-infra-interface-adapters.md)

← [Implementando Search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a11-implementando-search-do-categoryrepository.md) · [Implementando a paginação do search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a13-implementando-a-paginacao-do-search-do.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, na última aula a gente fez o nosso teste e também a implementação, né, do nosso search aí, que ele retorna a lista. E, na verdade, antes de a gente partir para as funcionalidades mais elaboradas aí da nossa search, vamos fazer um teste também que eu quero que, quando não tiver nenhum dado, né, quando não tiver nada cadastrado ali no meu contexto, eu quero que ele me retorne vazio, uma lista vazia. E isso é bom a gente testar, né, para garantir que ele não solte exception, garantir que o resultado está vindo uma lista vazia mesmo, garantir que o resultado também está vindo um... Enfim, né, está vindo ali o zero, né, o total item zero, está vindo tudo certinho, não está dando exception, não está vindo dado inválido. Então a gente vai fazer esse teste aí agora.

**[00:45]** É um teste bem rápido, vai ser algo bem rapidinho de se fazer. Ok, beleza, na verdade... Nossa, quebrei muitas linhas aqui. Ok, né, vai ser search return empty when empty, né, quando estiver vazio de fato. When persistence is empty. Bom, o search vai retornar vazio quando a persistência estiver vazia. Ok. Então aqui, bom, para a persistência estar vazia, o que a gente precisa aqui, então, eu não vou gerar um exemplo categórico, eu não vou adicionar, não vou salvar isso aqui, ok, eu vou gerar um contexto só para jogar esse contexto aqui dentro, né, e conforme a gente fez da última vez, a nossa alteração, com ele dever conta, a gente vai criar e vai zerar tudo que já estiver cadastrado ali. Beleza, tudo que já estiver cadastrado em memória, ele vai zerar.

**[01:42]** Search input a gente deixa como está, e aqui a gente dá um search, belezinha, e aqui a gente verifica, não tem que ser nulo, realmente o items também não tem que ver nulo, né, a nossa current page, ela vai ver um, per page vai ver o que a gente mandou mesmo, o total, aí, como a gente não cadastrou nada, o total, de fato, tem que ser zero. O nosso items, né, ele tem que ter o half count zero. E aqui não vai ter nada que a gente teste item a item. Beleza? Então vamos lá, teste explorer, e vamos rodar esse carinha para ver se a gente, se ele já está passando, né, ou se a gente vai precisar implementar ali, algo. Bom, perfeito, passou, vou rodar todo mundo agora. Tudo passando, belezinha, perfeito, está bonitinho o nosso teste. Então, bom, o search vai retornar vazio, né, ele acaba retornando no output, ele não retorna nulo, retorna no output, de fato, esse output está vazio.

**[02:40]** Então, é isso, está certinho, está rodando aí. Essa aula aqui era apenas esse teste aí, que talvez não poderia ter feito na última aula, mas na última aula acabou se estendendo um pouquinho, então, eu deixei para fazer uma aula à parte com ele. Principalmente, é bom sempre a gente testar o cenário de estar vazio também, beleza? Então, brigadão e até a próxima aula, hein. Abraço.

---

← [Implementando Search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a11-implementando-search-do-categoryrepository.md) · [Implementando a paginação do search do CategoryRepository](../m05-infra-interface-adapters/f336-m05-a13-implementando-a-paginacao-do-search-do.md) →
