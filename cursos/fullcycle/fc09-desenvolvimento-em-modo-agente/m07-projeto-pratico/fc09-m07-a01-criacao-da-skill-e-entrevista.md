---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 1
titulo: "Criação da Skill e Entrevista"
duracao: "04:45"
status: transcrita
conteudo_id: 17966
video_id: "148acc18-f258-4108-9974-103bd51e0947"
temas: []
---

# Criação da Skill e Entrevista

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Gestão de degradação](../m06-principios-de-harness-engeering/fc09-m06-a10-gestao-de-degradacao.md) · [SKILL.md e Referencias](../m07-projeto-pratico/fc09-m07-a02-skill-md-e-referencias.md) →

## Resumo da plataforma

### Entrevista guiada para criar a skill
Criar uma skill do zero fica mais eficiente quando o agente conduz uma entrevista a partir do contexto real do projeto. Em vez de começar escrevendo regras manualmente sem referência, você fornece uma instrução inicial curta e deixa o agente investigar o codebase, levantar perguntas e estruturar um primeiro rascunho. Esse processo reduz ambiguidade porque as convenções passam a surgir do projeto existente, e não apenas de intenções genéricas.

### Uso de uma skill pronta ou do Plan Mode
Uma forma prática de iniciar esse processo é usar uma skill pronta, como um entrevistador especializado, ou recorrer ao Plan Mode do agente. O objetivo não é delegar a definição arquitetural ao acaso, mas provocar perguntas úteis sobre stack, separação de camadas, convenções e restrições. Quando o agente assume esse papel, ele transforma uma solicitação ampla em uma coleta estruturada de decisões técnicas.

### Prompt inicial curto e específico
O ponto de partida pode ser uma instrução simples, desde que ela delimite tecnologia, arquitetura e tipo de ajuda esperada. Um pedido como “preciso criar uma skill para um projeto em TypeScript com Next.js, com back-end separado usando Clean Architecture e DDD, e preciso definir regras, convenções, anti-patterns e camadas” já fornece sinal suficiente para o agente começar a investigar. A qualidade da entrevista depende menos de um prompt longo e mais da presença de restrições concretas.

### Codebase como fonte de contexto
O agente melhora muito quando consegue inspecionar a árvore de arquivos e identificar padrões reais do projeto. Retomando a ideia de skill como conhecimento operacional do projeto, o codebase funciona aqui como evidência: nomes de pastas, organização de módulos, convenções de implementação e artefatos existentes orientam as perguntas seguintes. Isso evita que a skill nasça desconectada da base que ela deveria governar.

### Projetos de exemplo e scaffolding como aceleradores
Partir de um projeto de referência ou de um scaffolding já usado pela equipe reduz o custo de definição inicial. Em vez de inventar padrões durante a entrevista, você expõe ao agente uma implementação que já materializa decisões arquiteturais e convenções de código. Esse apoio é especialmente útil para gerar uma primeira versão da skill sem depender de memória ou descrição manual excessiva.

### Viés quando o projeto já contém uma skill madura
Se o repositório já possui uma skill completa, o agente tende a responder de forma enviesada porque parte de um contexto previamente estruturado. Isso não invalida o processo, mas altera seu papel: em vez de descobrir padrões, ele passa a confirmar e expandir o que já está explícito. Para avaliar a capacidade de entrevista de forma mais fiel, o ideal é usar um projeto que represente o domínio e a arquitetura, mas que ainda não tenha uma skill consolidada.

### Geração do primeiro draft
Depois da sequência de perguntas, o agente chega a um ponto de fechamento e propõe gerar a skill. Esse primeiro draft não é a versão final; ele é uma base editável que organiza regras, convenções e restrições coletadas durante a entrevista. O valor está em transformar uma conversa longa em um artefato inicial coerente, pronto para refinamento manual.

### Hello world como ponto de partida
Ter um hello world ou uma base mínima do projeto ajuda a evitar o vazio inicial. Mesmo uma estrutura simples já oferece ao agente sinais sobre stack, organização e estilo, o que melhora a qualidade das perguntas e do draft gerado. Começar com algum código é melhor do que esperar que a skill surja sem nenhum contexto observável.

### Refinamento iterativo da skill
A skill não fica pronta em uma única interação. O processo envolve experimentar, editar, testar formulações e ajustar o conteúdo até que ele represente com precisão a forma como o projeto deve ser desenvolvido. Esse caráter iterativo é esperado, porque a skill precisa capturar decisões operacionais reais, não apenas intenções abstratas.

### Pré-requisito arquitetural
A entrevista com o agente ajuda a explicitar padrões, mas não substitui completamente a capacidade de decidir arquitetura. Se você já possui uma visão de como organiza camadas, responsabilidades e convenções, o agente acelera a formalização disso em uma skill. Sem esse repertório mínimo, ele ainda pode apoiar o aprendizado, mas o resultado dependerá mais da qualidade das decisões arquiteturais construídas ao longo do processo.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, eu estou com um projeto aberto aqui e a única coisa que esse projeto tem, de forma geral, é a skill que eu criei. Mas antes de eu sair mostrando a skill, dando um monte de exemplos e etc., eu queria dar algumas dicas para quando você for criar realmente a sua skill. Porque daí vai começar a valer bastante a pena para você gerar mais esse nível de independência. Então, o negócio é o seguinte. Uma dica que eu dou é procurar alguma skill pronta ou utilizar o Plan Mode do seu agente. Eu estou aqui com o Cloud Code, mas poderia ser com qualquer outro para ele conseguir te entrevistar. Então, esse aí é o grande ponto. Hoje, eu estou utilizando...

**[00:48]** Esse camarada que chama Grill Me, tá? Então, se você for no skills.sh e buscar, é um camarada, ele cria várias skills bacanas, vale a pena você dar uma olhada. Mas, basicamente, essa skill, ela é muito simples, tá? É muito simples. É uma skill com três linhas, basicamente. E ela faz com que você, o agente, ele comece a te explorar, a perguntar um monte de coisa ali no seu caso, tá? Então, nesse caso... Normalmente, como é que eu começo? Eu dou aqui um Grill Me e eu coloco o seguinte, eu posso escrever da forma mais simples possível. Preciso criar uma skill para meu projeto em TypeScript usando Next.js.

**[01:41]** Porém, a parte do back-end será separada usando Clean Architecture e DDD. Preciso de ajuda para criar regras, convenções, anti-patterns, camadas arquiteturais e etc. Quando você dá um Enter, ele vai analisar o seu codebase e, baseado no seu codebase, ele vai... começar a ajudar a tirar as suas dúvidas, as suas perguntas e coisas desse tipo.

**[02:29]** Então, o que normalmente eu recomendo que você faça? Pegue um projeto que você já tem de exemplo, pegue o scaffolding que você já usa de exemplo no seu projeto e coloque isso aí... na sua árvore, aqui dentro dos seus arquivos. Pode ver que ele está explorando a minha própria skill. Então, isso aqui que eu estou fazendo, ele vai sair extremamente enviesado, porque ele já sabe o que eu estou querendo. Mas a ideia é que, quando você tem o seu projeto, ele vai entender a ideia daquele seu projeto e ele vai começar. A fazer as perguntas. E aqui ele vai entender, ó, eu já encontrei uma skill aqui, bem completa. Você quer o quê? Então, se você perceber, ele vai começar a fazer um monte de perguntas. E, às vezes, você pode ficar horas nesse monte de perguntas.

**[03:17]** O fato é que, quando ele terminar a entrevista e etc., ele vai chegar, então, vamos desenvolver a skill? Sim. Aí ele vai gerar aquele primeiro draft. Então, essa que é a ideia. Então, tenha um hello world. Vamos dizer ali, pra facilitar a sua vida na hora de você fazer a criação da sua skill, porque daí isso vai fazer muita, mas muita diferença mesmo na hora pra você não partir ali do zero. A própria IA vai ajudar, você vai ter que ir editando junto, ou seja, não é um trabalho que você faz em uma hora, tá? Eu quando fiz essa skill aqui pra... Pra dar o exemplo pra esse nosso projeto, eu gastei aí, sei lá, dois dias brincando, mexendo, fazendo bastante experiência, mas também pra ficar um pouco mais didático aí pra todo mundo, tá?

**[04:03]** Então essa aqui é a primeira dica pra vocês na hora de vocês criarem a skill pra conseguir trabalhar, fechou? Então comece por aí, desde que você já tenha a ideia da arquitetura do software na sua cabeça. Isso aí não vai brotar do nada. Se você não entender nada sobre isso, aí você pode pedir pra ele ajudar. a te ensinar a criar uma arquitetura decente. Assim, é muito complexo porque vai depender muito de como cada um trabalha. Eu tô partindo do princípio que você já tem, você já sabe como é que você trabalha e você pode pegar um projeto que já existe e ir pedindo pra ele criar uma skill baseada nos padrões que você já tem. Isso pode ajudar bastante também. Fechou?

---

← [Gestão de degradação](../m06-principios-de-harness-engeering/fc09-m06-a10-gestao-de-degradacao.md) · [SKILL.md e Referencias](../m07-projeto-pratico/fc09-m07-a02-skill-md-e-referencias.md) →
