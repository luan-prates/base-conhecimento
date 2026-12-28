---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 10
titulo: "Gestão de degradação"
duracao: "04:59"
status: transcrita
conteudo_id: 17894
video_id: "a38db082-ea2f-4c19-ada8-3985cdf6ac95"
temas: []
---

# Gestão de degradação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Observabilidade](../m06-principios-de-harness-engeering/fc09-m06-a09-observabilidade.md) · [Criação da Skill e Entrevista](../m07-projeto-pratico/fc09-m07-a01-criacao-da-skill-e-entrevista.md) →

## Resumo da plataforma

### Degradação de código em sistemas com agentes
Degradação de código é o acúmulo progressivo de resíduos técnicos, como código morto, lógicas desnecessárias, algoritmos piores que o necessário e sobras de mudanças anteriores. Em ambientes com agentes, esse problema cresce porque a velocidade de geração aumenta muito o volume de desvios introduzidos no repositório. O ponto central não é assumir que o modelo vai acertar sempre, mas projetar o processo considerando que ele vai falhar de forma recorrente. Harness Engineering precisa tratar essa degradação como uma condição normal de operação, não como exceção.

### AI slop como efeito operacional
AI slop é a sujeira produzida pela geração automática de código: trechos redundantes, estruturas desnecessárias e resíduos que continuam no sistema mesmo depois de a feature funcionar. Isso importa porque o código pode continuar correto do ponto de vista funcional e, ainda assim, piorar em clareza, desempenho e manutenção. Retomando os guardrails e a avaliação já definidos anteriormente, eles reduzem erro visível, mas não eliminam completamente esse tipo de resíduo. Por isso, a qualidade do harness depende também de mecanismos voltados à limpeza contínua.

### Agentes de limpeza e refatoração contínua
Uma estratégia prática é usar agentes como garbage collectors de código, rodando em background para escanear desvios e abrir PRs de refatoração. O objetivo não é criar novas features, mas remover código morto, simplificar trechos desnecessários e corrigir resíduos deixados por mudanças anteriores. Esse padrão transforma limpeza em fluxo operacional recorrente, em vez de depender de esforço manual esporádico. Quando a limpeza vira rotina, a degradação deixa de se acumular silenciosamente por semanas ou meses.

### Simplificação ao final de cada feature
Uma forma mais proativa de conter degradação é executar um simplificador de código sempre que uma feature termina. Esse passo compara diferenças entre commits e tenta reduzir complexidade acidental antes que ela se estabilize no código-base. A vantagem é agir no momento em que o contexto da mudança ainda está fresco e o resíduo ainda é pequeno. Limpar cedo custa menos do que organizar mutirões posteriores para remover tranqueiras espalhadas pelo sistema.

### Prevenção versus limpeza posterior
Há duas estratégias complementares: limpar depois que a sujeira aparece ou impedir que ela entre com tanta facilidade. Retomando o evaluator já discutido anteriormente, ele pode ser incorporado ao fluxo para verificar a mudança durante o desenvolvimento e minimizar a entrada de resíduos. Esse modelo não substitui a limpeza posterior, mas reduz a taxa de degradação na origem. O harness mais robusto combina prevenção com remoção contínua, em vez de apostar só em uma das abordagens.

### Degradação não é exclusiva de IA
A IA acelera a degradação porque produz muito código em pouco tempo, mas o problema já existia em times humanos. Código morto, sobras de feature e decisões locais que envelhecem mal sempre fizeram parte da engenharia de software; a diferença agora é escala e velocidade. Isso muda a necessidade de processo: não basta revisar pontualmente, é preciso manter um mecanismo ativo de inspeção e correção. Um agente de limpeza aplicado a um sistema sem histórico de IA ainda tende a encontrar problemas e abrir PRs relevantes.

### Intencionalidade no harness
A gestão de degradação precisa ser explícita no desenho do harness. Não basta organizar geração, avaliação e verificação funcional se o processo permite que resíduos se acumulem a cada ciclo de entrega. O harness deve tentar bloquear a entrada de sujeira e, quando ela passar, forçar sua remoção por meio de verificações, simplificação e refatoração assistida. Em sistemas com agentes, qualidade sustentável depende tanto de produzir código quanto de impedir que o código se deteriore com o próprio throughput.

## Transcrição

**[00:01]** E pessoal, por último aqui, a gente tem um ponto que é gestão de degradação. O tempo inteiro eu falei para vocês de como é importante a gente ter um harness. De uma forma com que a gente consiga fazer com que o modelo gere o código, que ele consiga trazer o melhor resultado possível. Mas o que acontece é que, na prática, baseado nos últimos artigos, pelo menos no momento da gravação desse vídeo, tanto... Diversas empresas, inclusive, que eu conheço, mas nesse caso eu estou pegando o exemplo tanto da Anthropic quanto da OpenAI, é até curioso que eles faziam o que no final das contas? Pegavam uma grande parte do tempo, por exemplo, de uma sexta-feira, exatamente para remover AI slop. Ou seja, agentes que simplesmente funcionam como garbage collectors para quê?

**[00:57]** Rodando em background, começam a olhar código morto, coisas que não precisam mais ser utilizadas, ou seja, tudo aquilo de lixo que foi ficando, resquício, desvio que a IA foi gerando. E aí, quando eles escaneiam esses desvios, são abertas PRs para fazer a refatoração. Então, para você ter uma ideia de como que essas coisas são sérias, a IA, invariavelmente, vai falhar. Invariavelmente ela vai desviar, invariavelmente ela vai colocar lógicas desnecessárias, algoritmos que às vezes são mais lentos. Então a gente tem que tomar muito cuidado com isso, porque às vezes algumas coisas inocentes podem gerar dano. Então recomendo também no seu harness, por exemplo, toda vez que você terminar uma feature, roda um code... um simplificador, onde ele tenta olhar as diferenças dos commits e tenta simplificar o código, deixando esse código mais limpo. Ou seja, para que você evite ter que, sei lá, ficar rodando um garbage collection exatamente para remover tranqueiras que a IA foi colocando.

**[02:07]** Ou seja, buscando oportunidades de remoção de coisas erradas que a IA trabalhou. Isso aqui foi... Inicialmente, o Garbage Collector, a OpenAI começa a utilizar. E tem uma abordagem, obviamente, aqui da Anthropic, que basicamente é o fluxo de desenvolvimento, ele tenta prevenir esse processo. Então, na hora que eu estou desenvolvendo o evaluator, ele faz essa verificação para que minimize essa entrada de sujeira dentro do código. E sim, galera, a gente voltou para uma época onde o nosso código pode ter sujeiras. Quem é da época do Dreamweaver, do FrontPage, há muitos anos atrás, e a gente programava usando o HTML puríssimo, todo bonitinho, e a gente usava aqueles editores que sujavam todo o nosso HTML.

**[02:58]** Então, o que dá a impressão que a gente voltou um pouco nesse tempo onde parte do nosso código vira lixo, ou parte do nosso código... ele fica morto, ou parte do nosso código são resquícios de features anteriores que a IA não conseguiu tirar. Então, independente de como está o modelo, independente do momento que você está vendo esse vídeo, o que a gente tem que entender é que a gestão de degradação do código, ela deve existir. Na minha opinião, isso não é um problema necessariamente somente da IA. A IA, ela potencializa isso com certeza, mas todo time de engenharia deve ter um... um processo de ativo de degradação de código, independente se foi IA que foi gerado ou não, porque nós humanos fazemos muito, mas muito isso também.

**[03:48]** É que a IA, como ela faz muito rápido, com uma grande quantidade de código, agora tem agentes limpando sujeira de código. Mas isso não significa, se você rodar esse mesmo agente para limpar o código do seu software atual, que nunca uma IA tocou, isso também vai gerar um monte de PR. Mas o ponto importante é que vocês tenham conhecimento e que vocês tenham em mente que nós possamos ter processos ativos para evitar degradação do código. Hoje em dia, é mais fácil fazer porque a gente tem IA. Antigamente, fazer essa gestão toda era muito mais complexa. Agora, o grande ponto é que, como a IA gera muito código, isso aí tem que ser feito de uma forma mais intencional, mais proativa e tentando sempre ao máximo.

**[04:37]** Evitar, através de todo o harness que você está organizando, com que essa sujeira entre e, quando ela entrar, com alguma mudança, ela tenha que sair. Fechou? É isso aí. Então, galera, falamos um pouco mais sobre os princípios de Harness Engineer e aí a gente vai seguir e tentar colocar mais a mão na massa.

---

← [Observabilidade](../m06-principios-de-harness-engeering/fc09-m06-a09-observabilidade.md) · [Criação da Skill e Entrevista](../m07-projeto-pratico/fc09-m07-a01-criacao-da-skill-e-entrevista.md) →
