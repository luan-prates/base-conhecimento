---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Entidades"
aula: 7
titulo: "Entidade vs ORM"
duracao: "07:53"
status: transcrita
conteudo_id: 7641
video_id: "115ad7d0-50a0-40e8-80ca-b585d346aaac"
temas: []
---

# Entidade vs ORM

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Entidades](f319-m03-entidades.md)

← [Princípio da autovalidação](../m03-entidades/f319-m03-a06-principio-da-autovalidacao.md) · [Introdução aos objetos de valor](../m04-value-objects/f319-m04-a01-introducao-aos-objetos-de-valor.md) →

## Transcrição

**[00:00]** Wisely, seguinte, gostei muito do que você falou, fez sentido pra mim, entendi todas essas paradas, mas o meu URM vai obrigar eu ter getters e setters. Então eu vou deixar de usar o URM? Então vamos lá galera, vamos lá. O que você tem que entender nesse caso é que essa entidade aqui é uma entidade focada em negócio. A entidade que o seu URM cria não é uma entidade focada em negócio, é uma entidade focada em persistência.

**[00:51]** Então no final das contas, quando você for desenvolver o seu programa, pode parecer muito estranho isso, você vai ter uma outra entidade. Resumindo, você vai ter duas entidades, uma entidade é pra te ajudar a persistir dados, mas perceba, essa entidade eu nem gosto de chamar de entidade, normalmente eu chamo isso de model, de modelo de persistência ou qualquer coisa desse tipo, porque simplesmente o objetivo dela é facilitar a minha vida para que eu faça persistência de dados.

**[01:37]** Nada tem a ver ela com o que a gente está criando aqui. O grande ponto é que nós, principalmente pelo fato dela ter o mesmo nome, a gente começa naquele conceito de trabalhar de dois em um. Então já que eles têm os mesmos campos, eu consigo modificar todos, eu crio um arquivo só e me resolvo a vida. Mas não galera, esse cara aqui é negócio. A outra o cara é persistência, então são arquivos independentes, são coisas com nome iguais que representam contextos totalmente diferentes.

**[02:28]** Aqui a gente tem o contexto de atender o negócio, a outra tem o contexto de guardar dados. Então qual é a dica que eu dou para você aí nesse caso? Pare de chamar a entidade que você guarda num banco de dados, que você trabalha lá com o Doctrine, com o Hibernate, com o Entity Framework, não interessa qual é o cara, pare de chamar esse cara de entidade, pelo menos internamente na sua cabeça, para evitar que você confunda esse cara com aquela entidade. Eu costumo, inclusive, fazer uma separação muito evidente para evitar esse tipo de problema.

**[03:16]** Então vamos imaginar que eu tenho aqui uma pasta que eu chamo de entidade, Entity, que nem a gente criou. E aí o que acontece, normalmente eu tenho uma pasta de infraestrutura e dentro dessa pasta de infraestrutura eu posso ter a minha Entity ou uma pasta chamada Model. E aqui eu vou ter o meu Customer.ts e aqui eu vou ter o meu Customer.ts, esse cara aqui tem GetSet, esse cara aqui tem regra de negócio. Então perceba que são coisas muito diferentes, infraestrutura fala com o mundo externo, entidade fala com o negócio.

**[04:05]** Então aqui é algo que é o nosso domínio da aplicação, então eu posso colocar que esse aqui faz parte do meu domínio e esse cara aqui, de baixo, ele faz parte com o mundo externo, com a minha infraestrutura, que é o meu mundo externo. Isso aqui é detalhe, é complexidade acidental. Esse cara aqui é complexidade de negócio. Aqui você está resolvendo o negócio, aqui você está resolvendo como você vai armazenar esses dados.

**[04:52]** Não é negócio, é armazenamento de dados para que você possa recuperar em algum momento e utilizar, obviamente. Mas perceba que esse tipo de complexidade eu posso resolver de N maneiras. Aqui eu posso mudar o banco de dados, eu posso gravar no arquivo texto, eu posso trabalhar com o SAS, eu posso trabalhar com o Firebase, eu posso trabalhar com o Excel, mas perceba que eu estou escolhendo como trabalhar aqui, eu estou jogando a minha complexidade. Agora aqui eu não tenho escolha, isso tem que rodar do jeito que o negócio me obriga, isso tem que rodar do jeito que o cliente está pedindo. Então o que acontece?

**[05:39]** Todo momento que você estiver desenvolvendo, na sua cabeça você tem que ter uma clareza enorme e saber que se o arquivo que você está mexendo naquele momento é um arquivo que está resolvendo o problema de negócio ou se é um arquivo que está resolvendo complexidades no software que você está colocando e que você tem escolha para mudar isso ou não. A partir do momento que a sua mente expandir para esse tipo de olhar, você vai ser um outro dev. Por que eu estou dizendo isso? Porque você vai olhar software de duas maneiras, atender o requisito de negócio, atender os requisitos que eu preciso para trabalhar com esse camarada e que muitas vezes eles podem ser substituídos.

**[06:38]** A linguagem de programação, o framework, o RM, o banco de dados, o tipo de API, o tipo de comunicação, se vai ser gRPC, se vai ser VRS, tudo isso aí é complexidade que eu estou adicionando no software. Essa aqui é a complexidade de negócio. E é essa complexidade, essencialmente, galera, que a gente fala no DDD. E é tão por isso que é complicado a gente, nós desenvolvedores, entendermos essa diferença. O DDD trata disso. O DDD nos orienta com isso. Mas o foco do DDD está nisso aqui. O grande problema é que nós desenvolvedores, a gente costuma tratar isso aqui como uma única coisa.

**[07:25]** E aí a gente começa a usar nomes iguais para coisas completamente diferentes. E aí começa a dar ruim, beleza? Então espero que eu tenha conseguido ser claro para você aqui em tudo que a gente falou sobre entidade. Talvez muita coisa você já poderia saber, talvez coisas não, mas eu espero que pelo menos um mínimo de insight eu tenha gerado para você em relação à forma como você vê software hoje. Maravilha? Um grande abraço para você e até o nosso próximo capítulo.

---

← [Princípio da autovalidação](../m03-entidades/f319-m03-a06-principio-da-autovalidacao.md) · [Introdução aos objetos de valor](../m04-value-objects/f319-m04-a01-introducao-aos-objetos-de-valor.md) →
