---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 7
titulo: "Entendendo Skill mais de perto"
duracao: "06:05"
status: transcrita
conteudo_id: 17771
video_id: "9cc1652f-36b5-4164-b09f-0a4937025d92"
temas: []
---

# Entendendo Skill mais de perto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Entendimento da estrutura da Skill de PRD](../m02-sdd-fundamentos/fc09-m02-a06-entendimento-da-estrutura-da-skill-de-prd.md) · [Desafio de Integração entre Features](../m02-sdd-fundamentos/fc09-m02-a08-desafio-de-integracao-entre-features.md) →

## Resumo da plataforma

### Skill de PRD Writer
Uma skill como o `PRD Writer` encapsula um processo reutilizável para gerar um PRD independentemente da ferramenta usada, como uma pasta `.cloud` ou um ambiente com Codex. O ponto central não é o local onde ela está armazenada, mas o fato de que o comportamento fica definido em um artefato portátil, aqui representado por um arquivo `.md`. Separar depois o template de output do corpo da skill melhora a manutenção, porque isola instrução de processo e formato de saída.

### Inputs necessários para gerar o PRD
A geração do PRD começa com um conjunto mínimo de entradas: nome do projeto, pasta de output, caminho do PRD e descrição combinada com contexto. Esses dados delimitam o escopo e evitam que a skill produza um documento genérico ou desalinhado com o repositório. Sem esse contexto inicial, a inferência do agente tende a preencher lacunas de forma arbitrária.

### Entendimento inicial e exploração de contexto
Antes de escrever qualquer seção, a skill precisa confirmar o que será feito e verificar se interpretou corretamente a solicitação. Isso inclui explorar pastas, ler documentos e identificar se o projeto já existe ou se é um esforço novo. Retomando a ideia de especificação como fonte de verdade, esse passo reduz ambiguidade antes da construção do artefato.

### Clarificação obrigatória como entrevista guiada
A clarificação obrigatória funciona como uma entrevista estruturada conduzida por prompt. A profundidade dessa etapa depende diretamente das instruções escritas: prompts mais exigentes prolongam a iteração, enquanto prompts mais objetivos reduzem o ciclo de perguntas. A skill `Grilled Me` aparece aqui como apoio para formular melhor esse processo de extração de contexto.

### Construção com respostas explícitas e inferência controlada
Depois da clarificação, a construção do PRD combina duas fontes: respostas já fornecidas pelo usuário e inferências feitas a partir dos detalhes disponíveis. A regra é simples: usar primeiro o que foi respondido explicitamente e inferir apenas o que estiver faltando. Isso preserva fidelidade ao contexto real do projeto sem bloquear a geração quando ainda existem lacunas.

### Features como unidade de organização
Cada item relevante gerado no PRD vira uma feature identificada por um ID como `F01`, `F02` e assim por diante. Essa identificação cria rastreabilidade entre o documento e o desenvolvimento posterior, especialmente quando o trabalho for quebrado em fases ou executado em paralelo. Em vez de tratar o PRD como texto solto, a skill o organiza como um conjunto de unidades manipuláveis.

### Seções do PRD e papel da audiência
O PRD inclui seções como sumário executivo, problema e oportunidade, audiência, objetivos e métricas. A seção de audiência tem impacto direto na qualidade das histórias de usuário, porque explicita quem usa o produto, quais necessidades esse público tem e que experiência espera encontrar. Sem esse recorte, as histórias tendem a descrever funcionalidades sem vínculo claro com comportamento real de uso.

### Histórias de usuário derivadas de features
Retomando o fluxo já estabelecido de especificação para implementação, as histórias de usuário surgem a partir das possibilidades de cada feature. Exemplos como registrar e-mail e senha, resetar password por e-mail ou enviar vídeo por uma drop zone mostram que a história descreve a intenção do usuário e o resultado esperado. O PRD, então, não apenas lista desejos: ele transforma essas intenções em features necessárias para viabilizá-las.

### Funcionalidades e experiência esperada
As funcionalidades detalham o que cada feature faz e qual experiência o usuário deve ter ao interagir com ela. Essa camada é importante porque impede que a feature fique reduzida a um nome genérico sem comportamento observável. Quando a funcionalidade está bem descrita, ela orienta melhor a especificação técnica e a implementação posterior.

### Relação `Consumes and Provides` entre features
`Consumes and Provides` expressa dependências entre features: uma fornece informação e outra a consome. Lembra daquelas features identificadas por `F01`, `F02` e assim por diante? Aqui é onde elas deixam de ser itens isolados e passam a formar uma rede conectada, o que é essencial para desenvolvimento paralelo sem perda de coerência. Essa conexão costuma ser um dos pontos mais difíceis para quem aplica SDD, porque exige modelar explicitamente como as partes do produto se alimentam mutuamente.

## Transcrição

**[00:01]** Bom, pessoal, o seguinte, tá? Nós temos aqui, então, o nosso PRD Writer, tá? E essa aqui é uma skill, tá? Tá aqui numa pasta .cloud, mas, novamente, você poderia estar usando isso com Codex ou com qualquer outra ferramenta. É uma skill, pode ser utilizada em qualquer lugar, tá? Dentro dessa skill, eu tenho esse PRD Writer, onde eu tenho apenas um skill .md. Depois eu vou separar o template do output dele como referência para não ficar somente no arquivo de skill, tá? Mas o grande ponto aqui é o seguinte. Nesse nosso PRD Writer, eu vou apenas passar pelas principais fases sem dar... tantos detalhes, porque a gente vai ter esses detalhes maiores na hora que depois que a gente terminar o desenvolvimento da geração do nosso arquivo.

**[00:59]** Eu acho que vai ficar mais claro. Mas lembrando que nós tivemos aqui essas cinco fases que eu acabei mostrando para vocês. Então... Primeira coisa, ele precisa dos inputs, o nome do projeto, a pasta de output, o caminho que vai ao PRD e a descrição combinada com o contexto. Então, aqui ele tem um processo muito claro. Primeiro, entender o que vai ser feito e confirmar o cara se ele entendeu realmente o que é. Explorar o contexto do projeto, olhar pastas, olhar os documentos, entender se o projeto é novo ou não e etc. Aí nós temos o que? Uma classificação, clarificação obrigatória, ou seja, tem um prompt aqui que basicamente ele vai fazer com que nós tenhamos essa nossa entrevista, tá?

**[01:54]** Eu adaptei inclusive parte desse prompt através de uma skill chamada Grilled Me, depois eu vou passar para vocês, ele ajuda muito de como que isso funciona. Mas o grande ponto aqui é... Esse prompt, essas linhas aqui, é aquilo que vai fazer com que você fique ali iterando por muito tempo ou por pouco tempo, depende do nível de profundidade que você quer fazer. Depois disso, a gente vai para a construção. Ou seja, se tem pergunta que já foi respondida pelo usuário, usa a pergunta respondida. Senão, você vai inferir e tentar entender de como você vai gerar baseado nos detalhes. E aí... Ele tem uma regra bem básica aqui, é que para tudo que ele for fazer, ele vai gerar uma feature e cada feature vai receber um ID. F01, F02, etc, etc.

**[02:44]** E aqui nós vamos ter as nove seções do nosso PRD. Ou seja, sumário executivo, ou seja, o que é o produto, para quem é, qual é o core value dele, como que ele funciona em alto nível. Problema e oportunidade. Outro ponto, audiência. Por que a audiência aqui é importante? Porque a audiência em si fala quem vai usar o produto. E quando você fala quem vai usar o produto, quem vai usar o produto normalmente tem necessidades diferentes e experiências que ele espera ter para que o produto funcione. Então, a gente vai pegar algumas características de tudo isso, ou seja, do comportamento desse tipo de público.

**[03:33]** e ver como que nós conseguimos utilizar isso para que a gente possa fazer o quê? Gerar as nossas, vamos dizer, histórias de usuário ali na frente. Então, eu vou ter o objetivo do produto e eu vou ter também algumas métricas que eu considero que, quando elas são alcançadas, o meu produto também está funcionando da forma como eu queria. E aqui, então, a gente entra na parte interessante, que são as histórias. Ou seja, eu quero fazer o registro de autenticação. Então, eu falo, eu como usuário, eu quero registrar meu e-mail e senha, então eu consigo acessar a plataforma. Eu, como usuário, eu quero resetar meu password via e-mail, então eu quero recuperar a minha conta. Eu quero fazer um upload de vídeo, então eu consigo jogar o vídeo numa drop zone para ele começar. Entendeu? Então, se você perceber...

**[04:29]** ele vai gerar aqui para a gente um monte de histórias de usuário baseadas nas possibilidades que determinada feature vai existir. Então, o que você vai entender é que, com base nessas informações aqui todas, nós temos uma lista de features que vão ser necessárias para essas histórias serem geradas para a gente, tá? Ou seja, cada história vai ser gerada através de uma feature. que o nosso PRD vai perceber que ele vai ter que fazer. Então, esse aqui que é o grande importante. E aqui estão as funcionalidades. E essas funcionalidades, elas são pontos extremamente importantes, porque vão trazer para a gente qual é a feature e o que ela faz, e qual é a experiência que o usuário tem que ter naquela determinada feature. E aí, a gente vai entrar em outro aspecto em relação à parte de 'Consumes and Provides', que eu não vou falar agora especificamente, tá?

**[05:30]** Eu vou falar principalmente quando a gente for trabalhar de forma paralela, mas basicamente eu vou falar aqui, uma feature consome outra feature, e outra feature provê informação para outra feature que vai consumi-la. Quando você faz isso, você consegue conectar... as features, tá? Essa é a maior dificuldade que grande parte dos desenvolvedores que vão trabalhar com SDD têm. Inclusive, eu vou pausar o vídeo aqui e vou trazer um detalhe e problemas clássicos que acabam acontecendo ali nesse momento.

---

← [Entendimento da estrutura da Skill de PRD](../m02-sdd-fundamentos/fc09-m02-a06-entendimento-da-estrutura-da-skill-de-prd.md) · [Desafio de Integração entre Features](../m02-sdd-fundamentos/fc09-m02-a08-desafio-de-integracao-entre-features.md) →
