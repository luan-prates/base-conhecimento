---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Criação de monolitos modulares"
modulo: "Estruturando um monolito modular"
aula: 6
titulo: "Aprofundando conceitos de comunicação"
duracao: "06:51"
status: transcrita
conteudo_id: 16834
video_id: "23db52aa-6f7e-494a-ba41-71a8c668f919"
temas: []
---

# Aprofundando conceitos de comunicação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Criação de monolitos modulares](../f421-criacao-de-monolitos-modulares.md) › [Estruturando um monolito modular](f421-m02-estruturando-um-monolito-modular.md)

← [Conceitos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a05-conceitos-de-comunicacao.md) · [Tipos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a07-tipos-de-comunicacao.md) →

## Transcrição

**[00:00]** E aí acho que é importante salientar o seguinte, no livro que eu comentei, os autores comentam de várias combinações diferentes. Por exemplo, imagina que você tem O modelo tridimensional de combinações que envolve a variável de comunicação, variável de consistência, variável de coordenação. Uma arquitetura tradicional, você potencialmente vai ter modelo de comunicação síncrona, consistência atômica e modelo de coordenação orquestral. Basicamente, uma arquitetura monolítica, ela busca esse modelo de comunicação. A partir do momento que você começa a estender esse conceito, você pode ir mudando algumas variáveis da sua arquitetura. Por exemplo, você pode ter um modelo de comunicação síncrona, modelo de consistência eventual, ainda com modelo de coordenação orquestrada. Se você não tem necessidade de consistência forte, por exemplo, uma aplicação de logs, aplicação de analytics, por exemplo, streaming de vídeos, por exemplo, que não existe garantia da entrega de pacotes, por exemplo, de vídeo e etc. Se você pode utilizar o modelo de consistência Eventual, você potencialmente vai ter uma arquitetura mais escalável. Você não precisa garantir a tonicidade na consistência. Você também pode mudar, por exemplo, você pode ter um modelo de... Dessa mesma arquitetura, você pode ter um modelo de comunicação assíncrona, consistência eventual, coordenação orquestrada, coordenação coreografada, por exemplo.

**[01:56]** Se a sua arquitetura não exige consistência forte, não exige um modelo de comunicação síncrona, não exige um modelo de coordenação orquestrado, você vai conseguir forte desacoplamento dos seus componentes, um alto nível de desacoplamento, logo a sua arquitetura pode escalar muito mais. O problema é quando você Infelizmente, por uma questão de necessidade, utiliza os componentes de forma ruim. Por exemplo, uma dor de cabeça que você poderia ter seria garantir um modelo de comunicação, melhor, garantir uma consistência atômica no modelo de comunicação assíncrona. E pior ainda, no modelo de coordenação coreografado.

**[02:49]** No livro, os autores chamam esse modelo de história de horror, horror story, porque é insano você garantir um modelo de consistência atômica num modelo de comunicação assíncrona. Você precisa ter retries, checagem, potencialmente o dado ficaria incorreto, precisaria acionar um departamento, uma área de back-office para alterar o dado na mão. Mas, infelizmente, muitas arquiteturas escolhem esse formato de comunicação, e aqui é importantíssimo. Já quero fazer um disclaimer, fazer uma tangente aqui. O motivo de você estar estudando uma arquitetura modulítica é para que você tenha mais uma ferramenta no seu lag de possibilidade. Era comum no passado tomar decisões arquiteturais baseadas ali no hype, por exemplo, com o advento de arquiteturas, com modelos de arquitetura do Netflix, do Spotify, que trouxeram muitas inovações arquiteturais. E tentar colocar esse modelo de arquitetura num ecossistema que você precisa garantir atomicidade.

**[03:56]** É claro que eu não estou falando que é impossível você fazer isso, mas não a tomicidade propriamente dita. Você consegue garantir um nível apropriado de consistência. Com o admento dessas arquiteturas veio, por exemplo, conceitos como Saga Pattern, que não é o escopo agora, por enquanto. Você verá isso mais pra frente. mas que com o Saga Patron você consegue, com mecanismos de desfazimento, por exemplo, ou de retries, você consegue garantir um nível adequado de consistência. Mas de longe, nem de longe, a tomecidade. A consistência, nível de aplicação, por exemplo, O problema é quando você pega essa arquitetura e coloca num contexto que exige um controle transacional muito forte. Exemplo disso, ecossistemas bancários. Imagine você fazer uma movimentação financeira entre contas. Conta A vai transferir para conta B. Então você precisa debitar da conta A, acreditar a conta B. E se falhar no processo de crédito ou débito, você precisa reverter esse processo, debitar da conta B e retornar para a conta A.

**[05:09]** Fazer isso, garantir de forma atômica, com mecanismos de comunicação mais flexíveis, com assincronicidade, modelo de coordenação coreografada, é muito desafiador. E, eventualmente, pode ser que uma conta você pode acabar tendo, por exemplo, por um período de tempo, lembrando, consistência eventual, implica que em algum momento esse dado vai estar certo. Mas pode ser que ele havia alguns milissegundos, microsegundos, milissegundos, segundos, minutos ou até horas. Imagina você debitar da conta B, estornar, mas não acreditar de volta no valor da conta A. E o cliente não ter o valor pra utilizar, etc. Tem que abrir um chamado, entrar em contato com alguma central. Ou pior, você acreditar de volta o valor, estornar o valor na conta A, mas não debitar da conta B. E aí você acabar gerando dinheiro virtual, dinheiro que não tem lastro nenhum.

**[06:13]** seria um problema. Isso poderia gerar impacto de imagem para a sua instituição, para a instituição que você trabalha. Poderia gerar problemas regulatórios. Isso seria muito ruim. E com esse modelo arquitetural modulístico, essas partes que precisam, mesmo que você identifique uma oportunidade de modularizar, esses módulos podem interagir de forma atômica, de forma consistente, no seu ecossistema monolítico. Por exemplo, a existência de um banco de dados forte que permite esse controle transacional, etc.

---

← [Conceitos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a05-conceitos-de-comunicacao.md) · [Tipos de comunicação](../m02-estruturando-um-monolito-modular/f421-m02-a07-tipos-de-comunicacao.md) →
