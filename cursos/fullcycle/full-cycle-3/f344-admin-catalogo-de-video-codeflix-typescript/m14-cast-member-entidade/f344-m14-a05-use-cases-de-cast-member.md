---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Cast Member - Entidade"
aula: 5
titulo: "Use cases de Cast Member"
duracao: "09:15"
status: transcrita
conteudo_id: 11861
video_id: "c15bc210-53ab-4c78-8b5c-ddd2aec8f43b"
temas: []
---

# Use cases de Cast Member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Cast Member - Entidade](f344-m14-cast-member-entidade.md)

← [Repositório de Cast Member](../m14-cast-member-entidade/f344-m14-a04-repositorio-de-cast-member.md) · [Ativando o strictNullChecks do TypeScript](../m14-cast-member-entidade/f344-m14-a06-ativando-o-strictnullchecks-do-typescript.md) →

## Transcrição

**[00:00]** Continua a nossa saga aqui no nosso CodeFlix, o nosso admin do catálogo. Agora, vamos ver os use cases de Cask Member. Não tem muita diferença em relação à categoria, é somente ali pelo objeto de valor, e é de propósito, justamente para a gente poder ver como que a gente manuseia esses objetos de valores no meio dos use cases. Então, bora aqui para o VSCode. Então, nós temos a nossa implementação aqui. Vamos começar pelo use case de NPM. Use case de criação. Nós vamos receber a instância aqui do repositório de Cask Member. E olha só como que fica interessante o lidar com o objeto de valor, porque com aquele líder lá, eu não tenho a exceção sendo lançada, eu consigo capturar o erro ou o valor que eu recebi aqui do meu input.

**[00:56]** E vamos pensar que nesse caso do Cask Member aqui, como é algo muito simples, a gente quer retornar os erros completos lá para o usuário, que eu poderia muito bem, se eu tenho esse erro Cask Member Type aqui, que depois a gente vai entender mais claramente a questão do líder, mas se eu já tenho alguma coisa nele, eu já poderia estourar aqui um erro? Sim, e nem processar o resto. Mas isso depende do modelo de fluxo que você quer lidar, porque se eu quero validar tudo, então aqui eu já tenho um erro, aí eu passo o type que não vai ter consequências, isso é importante, para esse modelo, eu posso passar aqui um NULL, que não vai ter consequências para a minha entidade, e aí eu pego o Notification da entidade, aí eu vejo se eu tiver um erro, eu jogo no Notification, eu poderia até gerar um Notification novo, tem outra forma também de trabalhar, eu poderia fazer aqui um Notification, doar NULL, e nós temos um método para poder copiar os erros de um outro Notification.

**[02:22]** Eu poderia fazer isso aqui, se eu quisesse, copiar os erros do Notification de Cast Member, e acrescentar aqui o objeto de valor. Então, se eu deixar isso aqui como estava, só para não causar nenhuma mudança aqui no Git, então eu vejo se eu tenho alguma coisa, eu acrescento ali num campo Type, para poder depois ficar fácil de fazer Debug, etc. Eu vejo se tem alguma coisa nesse Notification, estourei o erro. O fluxo aqui fica fácil de entender, se eu tenho outros objetos de valores, eu posso ir agregando aqui, sem causar uma mutação muito grande no meu código, tornar ele feio, tornar difícil de manter.

**[03:14]** Mas fica tranquilo, a gente vai ver essa questão do header aqui com calma, mas no caso do Input, nós vamos ter o nome e o Type, no caso do Type, a gente até poderia colocar uma validação aqui, tenho um If In, com uma faixa de valores, poderia ser assim também, mas eu estou deixando isso justamente porque o objeto de valor já faz essa validação. Então, só aqui que vem a diferença entre a validação de sintaxe de domínio. Eu estou interessado no inteiro, se no inteiro eu não quero nem... Mas eu não quero justamente ficar colocando essa validação aqui, justamente porque se eu acrescentar novos tipos de Cast Member, lá no objeto de valor, eu tenho que acrescentar aqui no meu Input.

**[04:06]** Entende as consequências das decisões aqui no desenho do código? Então, nós temos o nosso Input aqui. Beleza. Aqui eu fiz alguma mudança, deixe-me descartar ela, porque senão depois vai gerar um novo comite aí. Então, tenho a exclusão. A exclusão não tem diferença nenhuma em relação ao que a gente já viu, recebe ali o ID e faz a exclusão. O Get Cast Member Use Case também não tem nenhuma diferença. A gente vai ter a diferença no mapeador aqui do Output, que tem a questão do objeto de valor. Na verdade, aqui até não tem diferença, porque a gente está fazendo a captura ali do inteiro logo aqui no ToJSON.

**[04:58]** Então, já ajuda demais nesse ponto. Temos também, antes de a gente ir aqui pelo estágio, vamos no Update. Aqui é interessante o Update. Eu gero o ID personalizado. O ID do UID, isso aqui é muito melhor. Tento consultar para ver se existe. Aí, se eu tiver o Name, mudo o Name. Se eu tiver o Type, aí nós tentamos criar a instância aqui do Cast Member. Aí eu passo o Type, certo? Aqui a gente teria um NULL se não for válido. O valor vai ser justamente esse.

**[05:46]** Mas, como eu vou ter aqui o erro, então, se eu tiver o erro, eu jogo ele lá no field Type para poder ficar fácil de debugar depois, e a gente verifica ali com a Notification se tem um erro estoura o Anti-Validation Error. Então, o ID nos ajuda demais a fazer a organização aqui do nosso código. Também, se eu quisesse, no momento de criar aqui o objeto de valor, já estourar o erro poderia também, mas a gente está querendo aproveitar para poder retornar os erros mais completos, justamente por conta que a aplicação... Vale a pena a gente fazer isso. Às vezes, pode ser que não valha. No caso da listagem, lembra que a gente não está fazendo um NULL no search params?

**[06:35]** Estou passando o input. O input... tem uma separação. Isso aqui é muito legal, porque eu consigo criar subclasses com o Class Validator e fazer a validação. Então, eu tenho o meu input com page, parent page, sort, sort din. A gente não tem que validar, porque o search params lá consegue fazer todas as transformações. Mas no caso do filter, o name, eu não quero fazer a validação, aceito qualquer coisa. Mas no caso do type, eu já posso ver logo de cara a questão do inteiro também. Ele tem que ser inteiro, então, se eu passar qualquer coisa diferente aqui, ele já vai dar um erro.

**[07:20]** Para poder fazer a validação nas últimas versões, a gente coloca aqui o tipo, o subtipo, e o validate nested, que aí ele vai fazer a validação. Então, na hora de fazer a hidratação ali com o recebido do controller, já tem que estar isso aqui tudo pronto, mas a gente vai ver lá no controller como que ficou isso aqui. Então, se eu tiver um filter bem complexo, a gente consegue fazer essa subvalidação. O bom é que a classe aqui não vai crescendo muito, só o filter que vai crescendo. Então, aqui na hora de fazer a busca, o restante é igual. A gente tem um repositório, fez ali as transformações, é a mesma coisa de categoria.

**[08:06]** Então, estão aí todos os use cases também disponíveis no commit, que vocês já podem acessar no repositório. O output também a gente já tinha mostrado. Lembrando, para você que está fazendo, não seria nem bom você estar vendo essas aulas para você poder fazer essa fase de projeto. Aqui você vai ter o desafio, se você quer, se você não está trabalhando com either, você quer retornar os erros mais completos, o seu objeto de valor estouraria um erro. Então, aqui estaria um desafio de a gente organizar isso no código sem fazer com que fique muito complicado pegar o erro desse objeto de valor e concatenar com os outros e também fazendo com que daqui a pouco, se tiver outro objeto de valores, não fique muito difícil de lidar com isso.

**[09:04]** Esse código tem que crescer de forma sustentável. Então, são vários desafios, por isso que o Ider está aqui para poder nos ajudar. Show de bola, pessoal. Então, vamos ter valor em nossa saga. É isso aí e até a próxima.

---

← [Repositório de Cast Member](../m14-cast-member-entidade/f344-m14-a04-repositorio-de-cast-member.md) · [Ativando o strictNullChecks do TypeScript](../m14-cast-member-entidade/f344-m14-a06-ativando-o-strictnullchecks-do-typescript.md) →
