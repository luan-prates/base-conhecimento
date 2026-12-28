---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Princípios de Harness Engeering"
aula: 2
titulo: "Orquestração de subagentes"
duracao: "08:00"
status: transcrita
conteudo_id: 17886
video_id: "74750634-1abb-4d0f-809b-aec79718ff72"
temas: []
---

# Orquestração de subagentes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Princípios de Harness Engeering](fc09-m06-principios-de-harness-engeering.md)

← [Principios e Ambiente](../m06-principios-de-harness-engeering/fc09-m06-a01-principios-e-ambiente.md) · [Artefatos e estado](../m06-principios-de-harness-engeering/fc09-m06-a03-artefatos-e-estado.md) →

## Resumo da plataforma

### Harness como orquestrador padrão
A orquestração de subagentes não deve começar com a construção de workflows complexos, troca constante de modelos ou encadeamentos artificiais entre agentes. Ferramentas de harness como Cloud Code e Codex já executam boa parte dessa coordenação automaticamente, inclusive decidindo quando lançar subagentes. Forçar uma arquitetura paralela sem necessidade costuma aumentar tempo, custo e complexidade sem produzir ganho proporcional. O ponto de partida correto é assumir que o harness padrão já resolve uma grande parte do problema.

### Otimização prematura em sistemas com agentes
Criar uma engenharia sofisticada de subagentes antes de validar a entrega do software é uma forma de otimização prematura. Em muitos casos, um modelo mais capaz resolveria o problema com menos esforço do que um arranjo elaborado de múltiplos agentes especializados. Esse excesso de orquestração também introduz overhead de contexto, porque um agente precisa repassar informações para outro, que por sua vez depende de mais transferência e coordenação. Se o harness já faz isso internamente, duplicar esse mecanismo só piora o processo.

### Paralelismo exige especificação clara
Executar agentes em paralelo só faz sentido quando as tarefas estão muito bem definidas, com fronteiras, critérios e objetivos claros. Sem especificação clara, o paralelismo deixa de ser aceleração e vira desorganização, porque os agentes não sabem exatamente o que produzir nem como suas saídas se relacionam. Orquestrar subagentes, nesse contexto, significa distribuir responsabilidades específicas, não disparar vários agentes em uma única sessão esperando que o sistema se organize sozinho. Previsibilidade depende mais da qualidade da decomposição do trabalho do que da quantidade de agentes em execução.

### Desenvolvimento de software é verificável por etapas
Em engenharia de software, o trabalho não acontece como um comando único que produz o sistema pronto no final. O processo passa por etapas que precisam ser verificáveis por avaliações automatizadas, pelos próprios agentes e também pelo usuário final. Isso limita o valor de estratégias que tentam “atualizar o mundo” de uma vez só com uma cadeia enorme de subagentes. A orquestração útil é a que acompanha a natureza incremental e verificável do desenvolvimento.

### Fork de contexto em subagentes
Quando um subagente é lançado, ele pode operar a partir de um fork do contexto pai, em vez de começar do zero. Isso significa que ele herda dados já presentes na sessão anterior e continua o trabalho a partir desse estado inicial. Esse mecanismo reduz a necessidade de reconstruir contexto manualmente a cada delegação. Ao mesmo tempo, ele reforça que a ferramenta já oferece estruturas internas de coordenação que não precisam ser reimplementadas externamente.

### Sessões separadas com persistência por arquivos
No recurso teammate do Cloud, agentes podem trabalhar em sessões separadas e se comunicar por meio de arquivos gerados entre eles. Nessa abordagem, a persistência de estado não depende de uma conversa contínua entre agentes, mas de artefatos compartilhados que carregam a informação necessária. Isso torna a comunicação mais controlável e explícita, especialmente quando o processo precisa ser auditável ou retomado depois. A separação de sessões só funciona bem quando o fluxo de troca de arquivos está alinhado com responsabilidades bem definidas.

### Isolamento com WorkTrees
WorkTrees permitem executar subagentes em ambientes isolados, cada um com seu próprio espaço de trabalho. Esse isolamento é útil quando múltiplas frentes precisam evoluir sem interferência direta entre si, mas ele não elimina a necessidade de coordenação conceitual. Se as tarefas forem ambíguas ou muito interdependentes, o isolamento apenas desloca a complexidade para a integração posterior. O benefício aparece quando cada subagente atua sobre uma parte claramente delimitada do trabalho.

### Quando vale usar muitos subagentes
Retomando a ideia de organizar o processo, um bom caso para lançar vários subagentes é a execução de tarefas extremamente repetitivas, como refatorar trechos equivalentes de um codebase. Nesse cenário, a divisão do trabalho é clara, o risco de conflito é menor e o ganho de throughput tende a compensar a coordenação adicional. Já tarefas muito diferentes dentro do mesmo contexto, como usar um modelo para planejar e outro para executar em uma cadeia complexa, aumentam bastante a chance de confusão operacional. Quanto mais heterogênea a tarefa, maior deve ser o cuidado com a orquestração.

### Critério prático de decisão
A decisão de orquestrar mais ou menos subagentes depende do ponto real de dor do processo: latência, custo, repetição, capacidade do modelo ou forma de cobrança. Se o ambiente cobra por tokens, assinatura ou outro regime operacional, o desenho da execução precisa considerar esse custo. A escolha madura não é reinventar a roda, mas identificar onde o processo falha e aplicar coordenação adicional apenas onde ela produz ganho concreto. Subagentes são uma ferramenta poderosa, mas o tipo de trabalho delegado a eles determina se haverá aceleração ou apenas complexidade extra.

## Transcrição

**[00:00]** Bom, pessoal, agora um outro ponto em relação ao ambiente é como que você consegue orquestrar subagentes, tá? E aqui é um ponto que eu quero que você preste muito, mas muito atenção mesmo. Por que eu estou dizendo isso? Porque eu vejo cada dia mais pessoas tentando fazer um malabarismo gigante, trocando o modelo de tudo quanto é lado, criando todo um sistema, mudando... para tentar forçar subagentes rodarem de formas espetaculares, tentando economizar tokens, tentando fazer um monte de coisa, para que simplesmente se você pegasse um modelo super top, ele resolveria o problema todo. Então eu não quero confundir essa orquestração de subagentes com você querendo fazer um super malabarismo na sua máquina.

**[00:54]** Para fazer com que uma coisa chame a outra, que chame a outra e a coisa mais complexa do mundo. Então, primeiro, antes de você querer, vamos dizer assim, fazer uma otimização prematura na hora de desenvolver um software, pense primeiro em conseguir entregar o software antes de você querer sair fazendo todos os workflows mais malucos e forçando agentes e tudo quanto é lado. Hoje, os mecanismos de harness, por exemplo, um Cloud Code da vida, um Codex, por padrão, eles já conseguem entender quando eles têm que lançar subagentes. Eles já conseguem fazer uma administração muito boa disso. Então, muitas vezes, você querer forçar e fazer coisas completamente diferentes vai fazer, no final das contas, com que você gaste mais tempo e, às vezes, nem tenha um resultado tão melhor em relação a você trabalhar.

**[01:49]** Com todo um setup maluco que você pode criar. Não estou dizendo que você não deve tentar melhorar, fazer os seus testes. O que eu quero dizer para você é que tome muito cuidado na hora de você querer ficar chamando um agente, chamar outro agente, que chama um outro, fazendo todo o maior malabarismo do mundo, porque às vezes você tem até um overhead, ou seja, você tem um agente que tem que mandar contexto para o outro, que recebe do outro, e daí simplesmente... Você está fazendo uma coisa que simplesmente o seu harness padrão já faz. Por outro lado, o que acontece? A gente tem que partir do princípio que o harness que a gente utiliza por padrão já vai resolver grande parte dos nossos problemas.

**[02:37]** O grande ponto é que muitas vezes nós precisamos organizar a forma de como a gente trabalha para que... o seu processo consiga funcionar de uma forma um pouco mais previsível. Por que eu estou dizendo isso? Quando você não tem uma especificação clara, quando você não tem necessariamente o que o agente vai ter que fazer, simplesmente você não vai conseguir fazer as coisas rodarem em paralelo. E rodar em paralelo não significa você dar um enter em uma única sessão e ele sair disparando um milhão de agentes e fazendo todo o malabarismo do mundo. Mas o que eu estou querendo dizer é que quando você consegue orquestrar agentes e subagentes é você conseguir fazer com que você crie agentes que façam coisas específicas, mas não necessariamente esses agentes eles precisam Estar rodando em paralelo um conversando com o outro o tempo todo fazendo todo o maior malabarismo. E eu digo isso por quê?

**[03:47]** Porque na prática, principalmente quando a gente está falando em engenharia de software, ninguém trabalha simplesmente rodando um Enter e o software sai pronto do outro lado. O desenvolvimento do software passa por diversas etapas, que elas têm que ser verificáveis não somente pelos agentes, pelas avaliações que a gente vai fazer e etc., mas pelo próprio usuário final. Então, na prática, não adianta a gente querer atualizar o mundo. Por outro lado, o que acontece? Quando a gente entende por trás o que o Harness está fazendo, por exemplo, tem um subagente que é lançado, ele gera um fork, ou seja, ele pega um contexto anterior, do contexto pai, e começa a partir dali, ele já não começa do zero, porque ele já tem os dados de uma sessão. O teammate, que é um recurso, por exemplo, do Cloud, onde ele cria sessões separadas e, através de arquivos que um agente vai gerando para o outro, eles conseguem se comunicar.

**[04:42]** Mas perceba que eles têm persistência ali de estado através de arquivos. Ou quando a gente roda em WorkTrees, ou seja, eu consigo trabalhar com diversos subagentes, porém esses caras estão em WorkTrees totalmente isolados. Agora, o ponto que é importante que você tem que se ligar é, você só vai começar e trabalhar dessas formas, principalmente em paralelo, se você tem... realmente, mecanismos, especificações e pontos extremamente claros do que isso tem que ser feito, porque se não, simplesmente, na maioria das vezes eu acredito que não vai valer a pena, principalmente porque grande parte dos modelos, hoje em dia, os modelos de fronteira, vamos dizer assim, eles já conseguem resolver grandes partes do problema e você pode estar limitando ele. Então, o que eu digo hoje sobre orquestração de agentes e subagentes?

**[05:34]** Grande parte disso vai ser feito pelo seu Harness. Grande parte disso vai ser feito pela ferramenta que você vai estar utilizando. Agora, como as sessões vão ser organizadas? Como elas vão ser chamadas? Isso aí, as coisas podem ser feitas por você. A única coisa que eu não quero é que você faça uma engenharia totalmente prematura para simplesmente querer fazer algo que... Às vezes, um simples agente que você iria rodar iria resolver o problema, tá? Agora, se você tem ferramentas ou se você tem problemas como, ah, eu preciso, por exemplo, refatorar esse codebase onde toda aquela parte é exatamente igual.

**[06:20]** Poxa, aí eu posso soltar um monte de agentes porque eles vão fazer trabalhos extremamente repetitivos, tá? Agora tome muito cuidado com agentes e subagentes fazendo tarefas muito diferentes dentro ali do mesmo contexto. Tentando mudar um modelo para planejar, outro modelo para executar. Aí as coisas começam a ficar muito complexas. Então tome muito cuidado. Grande parte dessas orquestrações já vão sendo feitas pelo harness que você tem. O que você vai ter que saber é, principalmente, é organizar o processo de execução desses caras. A dica que eu dou é... Não tente ficar reinventando a roda com workflows malucos. Não estou dizendo que você não tem que testar, mas o que eu estou querendo dizer é que grande parte de todas essas orquestrações hoje em dia já estão sendo feitas por baixo do pano.

**[07:12]** Você tem que ser sábio e conseguir entender onde está a dor, onde está fazendo com que o seu processo fale, ou onde você consegue fazer para que o seu processo consiga rodar um pouco mais rápido, mantendo o custo ali dentro do que você está esperando. Então, isso vai depender, inclusive, muito de como você vai estar rodando. Se você vai estar pagando por tokens, se você está no modelo de assinatura, como que a sua empresa trabalha. Agora, de forma geral, evite criar processos de orquestrações malucas de subagentes. Por outro lado, é interessante você saber que, sim, você pode jogar um esquadrão de subagentes fazendo um monte de trabalho. Mas tome muito cuidado para qual é o tipo de trabalho que você vai pedir para esses casos.

---

← [Principios e Ambiente](../m06-principios-de-harness-engeering/fc09-m06-a01-principios-e-ambiente.md) · [Artefatos e estado](../m06-principios-de-harness-engeering/fc09-m06-a03-artefatos-e-estado.md) →
