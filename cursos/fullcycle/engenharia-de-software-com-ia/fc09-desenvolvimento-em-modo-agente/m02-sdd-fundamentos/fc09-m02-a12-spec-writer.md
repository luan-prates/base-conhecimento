---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 12
titulo: "Spec-writer"
duracao: "13:23"
status: transcrita
conteudo_id: 17776
video_id: "502abe18-db5a-4cea-b28b-0306c659c73b"
temas: []
---

# Spec-writer

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Entendendo o PRD gerado](../m02-sdd-fundamentos/fc09-m02-a11-entendendo-o-prd-gerado.md) · [Criando especificação e plano](../m02-sdd-fundamentos/fc09-m02-a13-criando-especificacao-e-plano.md) →

## Resumo da plataforma

### Papel do Spec Writer no fluxo de SDD
O Spec Writer deriva artefatos técnicos a partir do PRD já consolidado. Em vez de redefinir o produto, ele transforma uma feature do PRD em dois documentos operacionais: uma especificação técnica detalhada e um plano de implementação. Isso posiciona o PRD como fonte de verdade funcional e o Spec Writer como mecanismo de tradução para execução técnica.

### Saída por single feature
No modo single feature, a skill gera dois arquivos por feature dentro de `docs`: `spec.md` e `plan.md`, organizados com o ID e o nome da feature. Essa separação evita misturar profundidade técnica com sequenciamento de trabalho. O `spec.md` concentra decisões e detalhes de implementação; o `plan.md` resume as fases e os passos necessários para concluir a feature.

### PRD como entrada obrigatória
O PRD é obrigatório porque a skill depende dele para identificar escopo, dependências e critérios de aceitação. Retomando a estrutura já definida anteriormente, o Spec Writer lê o que a feature consome, o que ela provê, o core scope block, os fluxos de erro e os critérios de integração entre features. Sem esse mapeamento, a especificação técnica perde contexto e tende a gerar implementação isolada demais.

### Verificação de dependências entre features
A skill consulta o grafo de dependências do PRD para entender como uma feature se conecta às demais. Isso importa porque uma implementação correta localmente ainda pode falhar na integração se não respeitar o que precisa consumir ou expor. Retomando o problema de ligação entre autenticação e dashboard, a especificação já precisa prever o ponto de conexão para que a próxima feature consiga completar o fluxo sem retrabalho estrutural.

### Tratamento de projetos Greenfield e foundation features
Quando o projeto é Greenfield, a skill precisa decidir se já existe fundação suficiente para implementar a feature pedida. Essa análise distingue cenários com fundação inexistente, parcial ou completa, porque certas features só fazem sentido depois que a base técnica está pronta. Foundation features funcionam como pré-condições do sistema: sem elas, gerar features de negócio cedo demais produz código sem apoio arquitetural.

### Descoberta de padrões da codebase em duas camadas
A exploração da codebase é dividida em duas camadas para separar base técnica de estilo global do projeto. A primeira camada extrai o mínimo observável: linguagem, framework, banco de dados, ORM, autenticação, estratégia de API, testes, exceções e estrutura de pastas. A segunda camada amplia a leitura para decisões arquiteturais, convenções de nomenclatura, abstrações e padrões de implementação, o que reduz soluções tecnicamente válidas, mas desalinhadas com o sistema existente.

### Comportamento em codebase vazia
Se a codebase estiver vazia, a skill não força uma leitura inexistente; ela procura sinais mínimos como scaffolding ou arquivos como `package.json`. Quando nem isso existe, parte da exploração é ignorada porque não há padrões reais a observar. Essa distinção evita inferências artificiais sobre arquitetura e mantém a especificação ancorada no que o projeto realmente oferece.

### Entrevista técnica de clarificação
Depois da leitura do PRD e da codebase, a skill entra em uma entrevista técnica inspirada no padrão já usado para clarificação de produto. A diferença é o foco: agora as perguntas investigam arquitetura, organização, escopos principais e adições técnicas, sem repetir o que o PRD já resolveu. O objetivo é preencher lacunas de implementação antes de escrever a especificação, não rediscutir requisitos funcionais já estabilizados.

### Complexidade como regulador da profundidade
A skill classifica a feature em níveis como trivial, simples, média ou complexa e usa essa classificação para calibrar fases e steps do plano. Features triviais exigem poucas fases e poucos passos; features complexas pedem mais etapas, mais contexto e mais detalhamento. Essa gradação impede tanto o subplanejamento de mudanças grandes quanto o excesso de formalismo em mudanças pequenas.

### Diferença entre `spec.md` e `plan.md`
O `spec.md` é o documento profundo da feature: pode incluir esquemas, índices, migrações, pontos de escala, contratos e impactos técnicos. O `plan.md` opera em nível alto, descrevendo fases, pré-requisitos, decisões e passos numerados para execução. Separar esses papéis melhora a atuação de agentes e desenvolvedores, porque um documento responde “como a feature deve existir tecnicamente” e o outro responde “em que ordem implementá-la”.

### Cross-cutting features e integração futura
Quando uma feature é cross-cutting, a especificação precisa registrar explicitamente seus pontos de integração com outras partes do sistema. Retomando o caso da autenticação, a feature não termina no login em si; ela também precisa prever o redirecionamento e os testes que permitirão o encaixe com o dashboard. Isso transforma dependências futuras em contratos técnicos visíveis desde a geração da especificação.

### Templates e estrutura dos documentos
A geração final segue templates para `spec.md` e `plan.md`, o que padroniza profundidade e formato. No spec, aparecem seções como overview, arquitetura, decisões, componentes, contratos de API, data model e testes; no plano, entram technical overview, impacto arquitetural, expectativas, pré-requisitos, passos e diagramas. Os critérios de complexidade que alimentam essa estrutura são arbitrários e refletem heurísticas práticas de projeto, não uma taxonomia universal.

## Transcrição

**[00:01]** Bom, pessoal, com esse PRD gerado, a partir dele a gente tem que derivar o quê? Aquilo exatamente que eu passei para vocês logo aqui no início. Nós precisamos de algo que gere uma especificação técnica para cada fase e um plano de desenvolvimento para cada fase. Eu tenho uma outra skill chamada Spec Writer. Para que a gente não fique aqui de uma forma extremamente só maçante, eu vou iniciar o processo. do desenvolvimento, como que eu posso dizer, da geração dessa feature, tá? Da primeira feature, para que a gente possa, então, entender como que é feita essa skill para fazer a geração dessa documentação, porque a partir dali a gente consegue fazer o desenvolvimento e fazer a implementação e etc, tá? Então, basicamente, o que eu vou fazer aqui vai ser o seguinte.

**[01:01]** Eu vou pegar essa skill chamada Spec Writer, depois a gente vai olhar ela com mais calma. Eu não quero entrar no nível de profundidade que eu dei para o PRD, porque o PRD é o documento mais importante nesse nosso caso. Mas essa skill aqui, especificamente, o que ela acaba trazendo? aqui pra gente de, vamos dizer, de importante, tá? Basicamente, ela vai gerar uma especificação técnica no formato, nesse caso, de single feature. Eu vou falar apenas de single feature por agora, depois a gente vai falar em batch mode, tá? Mas, basicamente, ele vai gerar dois arquivos, tá? Ele vai usar esse padrão, vai jogar dentro de barra docs, com o nome da feature.

**[01:51]** Com o ID da feature, com o nome da feature, com um arquivo chamado spec.md e outro como plan.md. Basicamente isso. E ele tem seis passos para execução. Primeiro ponto é analisar o PRD. Ou seja, ele vai carregar, ele vai precisar analisar o PRD. Ou seja, o PRD é obrigatório aqui para a gente. Depois disso, o que ele precisa fazer? Verificar dependências. Por quê? Como uma feature tem uma dependência da outra, ele vai verificar o gráfico de dependências do PRD para conseguir entender o que cada feature consome da outra. E aí, baseado nisso, ele vai verificar, por exemplo, se for um projeto Greenfield, por exemplo, o que tem por trás do projeto. Ou seja, qual é a tecnologia? Qual é o framework?

**[02:47]** Baseado nisso, ele consegue fazer o quê? Ele consegue falar, ok, esse projeto é um projeto Greenfield, que vai começar do zero, então como ele vai começar do zero, eu preciso ter algumas features que são foundation features, ou seja, eu não posso criar nada antes dessas features, porque se eu fizer isso, não dá para trabalhar, porque eu preciso de uma foundation, eu preciso de uma base ali no meu sistema. Então, isso aí é importantíssimo. Então, ele vai detectar se o meu projeto é Greenfield, ele vai ver se tem uma fundação parcial ou se ele já tem uma fundação completa, que a partir dali ele já pode sair criando um monte de casos. E aqui tem os cenários. Se for Greenfield e tiver uma foundation, então, basicamente, são algumas verificações, basicamente, é um monte de IFPs.

**[03:39]** E aqui o batch mode é quando eu quero fazer a geração de várias features ao mesmo tempo. O que acontece? Nesse aspecto aqui, eu fiz uma separação importante, que é o code base pattern discover. Normalmente, a gente tende a pedir para o agente explorar o nosso code base. E ele faz isso já naturalmente. Mas eu quero que ele faça essa exploração em duas etapas, em duas camadas. A primeira camada... Ou seja, é a fundação. Ou seja, extrair o mínimo observável de padrões em determinadas categorias do sistema. Ou seja, qual a linguagem, qual o framework, qual o banco de dados, qual o RM, qual a estratégia de autenticação, qual a estratégia de API, como que é o framework de teste, como que ele trabalha com as exceções, qual que é a estrutura de pastas. Então, basicamente, ele fala, é o chão, não é o teto que ele vai olhar.

**[04:37]** Essa exploração inicial, nessa primeira camada, vai fazer com que ele entenda a base do sistema. E a segunda exploração é Broad Exploration, ou seja... Ele precisa agora olhar o projeto como um todo e entender os padrões do projeto, as decisões arquiteturais, a forma de como o projeto é escrito, como estão criados os nomes das variáveis, as abstrações e tudo mais. Então, ele faz uma verificação fundacional e ele faz uma verificação, de forma geral, mais ampla agora em nível de implementação. E aqui tem caso, no caso, se tiver um code base vazio, ele vai buscar, por exemplo, se tem um scaffolding, sei lá, um package.json e etc.

**[05:31]** Então, ele vai dar um skip nesses layers ali. Ignorando por hora o batch mode. E agora, o que eu peço para ele fazer? Ler o PRD e entender a feature com ID, verificar se ele tem... Se essa feature consome algo de outra feature e se essa feature provê algo para outra feature. Entender qual que é o core scope block, ou seja, a parte base do escopo da aplicação e os outros escopos da aplicação que são o que vão grudando as features adicionais que vão sendo adicionadas no sistema. O que cada feature faz, a experiência, o processo de erro e também os critérios de aceitação de cada feature, e os critérios de integração de uma feature e outra.

**[06:21]** É isso que eu estou pedindo para ele ler do meu PRD. E aí, ele vai trazer para a gente, baseado nessa análise do usuário, eu entendi isso aqui. Então, esse passo é para ele entender de uma forma minuciosa o código. os padrões que a gente tem, e o PRD com as features que a feature que ele vai desenvolver. E aí a gente cai. na entrevista de novo, tá? E o que que acontece? Eu tô colocando aqui batch mode, eu vou falar depois pra vocês quando a gente chegar na fase de programar de forma paralela, tá? Mas basicamente, eu peguei também a adaptação do prompt do Grilled Me, que é uma skill bem legal que é feita, e novamente ele vai fazer o quê? Ele vai fazer agora perguntas técnicas.

**[07:11]** Da mesma forma... Como no PRD nós tivemos interações com perguntas extremamente de produto, principalmente de comportamento, aqui ele vai fazer perguntas explorando tecnicamente. E quando você for fazer a sua prova de conceito e utilizar, eu recomendo que você vá fazer isso depois, um projeto especificamente com essa skill para você sentir. Você vai ver o nível de exploração, o nível de detalhe, o nível de discussão que você chega para que a estrutura do projeto esteja ali criada. Então, aqui tem as regras de como ele vai perguntar, entender cada aspecto de arquitetural, de organização, e ele vai começar primeiro perguntando de escopos principais e depois as adições.

**[08:04]** Não seja redundante o que tem no PRD, você não vai perguntar de novo. Foque na entrevista. E aqui ele vai trazer o resultado de tudo que ele entendeu baseado naquilo. E com isso ele vai gerar dois documentos. E esses documentos vão ser baseados em um nível de complexidade. Ou seja, se for apenas umas duas fases de desenvolvimento, ele vai ser algo trivial. Se for simples, vai ser de duas a três fases com cinco a oito steps. Se for uma complexidade média, vai ser de dez a quinze, com três fases. E complexo, com quatro a cinco fases, com quinze a vinte e cinco steps. Que steps são esses? O nosso plano de implementação vai ter o quê?

**[08:52]** Fase um, quais são os passos para terminar a fase um? Fase dois, quais são os passos? Então, esses passos são os passos que ficam dentro de cada fase. E no spec, ele vai trazer informações profundas, desde esquemas, índices, migrações, pontos de escala. E o plano, ele traz apenas a visão alto nível do que vai ser feito. Então, para especificação, ele vai analisar o nível de complexidade e vai colocar, falando sempre, se essa feature é uma cross -cutting, ou seja, se ela é integrada com outras features ali também. Então, a ideia é que... Eu tenho o PRD, que faz o mapeamento, e aí eu tenho o que consome, o que provê, se isso está incluso no escopo principal do projeto ou se está nas features adicionais que vão ser feitas em outras etapas.

**[09:46]** Isso é importante, porque quando eu gero a minha especificação, eu tenho que falar, eu vou fazer aqui até a autenticação, mas eu sei que para a autenticação... funcionar, ela vai ter que redirecionar para o dashboard. Então, eu já vou deixar prover um teste, por exemplo, Para que o dashboard já seja integrado e que a outra feature já consiga fazer o grude de toda essa história. Então, ele traz os detalhes, ou seja, eu provei, ele vai trazer isso. Então, ele fez uma tabela de correlação até os testes ali de critérios de aceitação que vão virar testes. De técnicos mesmo que vão ter que ser executados. Ou seja, baseado nisso, eu vou ter quais são os testes que são necessários para fazer aquela funcionalidade trabalhar.

**[10:37]** E para gerar o plano, basicamente, é uma sentença com um pequeno parágrafo falando o que vai ter que ser feito. E o plano e tudo mais, eles estão para ele ler nessa referência Feature Template aqui para a gente. Ele vai validar e depois vai salvar aqui para a gente. Não quero falar de batch mode aqui. Aqui está a referência só para você ver do nosso template. Então, aqui eu tenho dois templates. Um do spec.md e o plan.md. Deixa eu só colocar aqui para ficar mais fácil para a gente ver. E aqui eu tenho como que eu detecto o nível de complexidade. Lembra que eu falei para vocês que ele verifica a complexidade? Então, aqui está, trivial. Só tem um componente, não tem a mudança na API, não tem a mudança no banco de dados, não tem integração.

**[11:25]** Simples, tem poucos componentes. Tudo isso aqui que está dessa forma foi arbitrário. Eu tirei da minha cabeça do que eu acho, baseado nos projetos que eu trabalho, do que eu acho que uma feature é complexa, simples, média e etc. E aí, basicamente, eu detalho como que o plano vai detalhar um nível. De explicação de cada feature baseado em quantidade de parágrafos. Porque quanto mais complexo, eu preciso de mais detalhes, preciso de mais contexto. Então, ele vai ter sessão de overview, arquitetura, as decisões, os componentes, os contratos de API, o data model e o processo de teste. Então, essas são as sessões que eu vou ter ali na hora de gerar minha especificação. E para high level, para o documento de planejamento, ele vai ter technical overview, o impacto de arquitetura, vai trazer o que é certo, o que é errado, o que é esperado, e um diagrama de como que ele pode gerar, por exemplo, numa aplicação, porque cada feature tem o seu próprio diagrama, aqui é um exemplo de diagrama, e aqui basicamente, galera, é o template de como que funciona, tá?

**[12:34]** Como que eu imagino o output da minha especificação aqui pra gente, tá? E aqui é a estrutura do documento do plano, ou seja, o nome do plano, os pré-requisitos, e passo 1, numerado, passo 2, com as decisões. Eu não quero chegar aqui nesses níveis de detalhes, mas o grande ponto aqui é que essa skill tem o objetivo de gerar dois documentos, e esses dois documentos passam novamente pelaquela entrevista que eu falei ali para vocês. Então, no próximo vídeo, eu vou executar essa skill, vou mostrar o início dela. E vou fazer igual eu fiz no PRD, Porque senão a gente vai ficar até amanhã aqui especificando, E o nosso objetivo é mostrar na realidade tudo isso aí funcionando.

---

← [Entendendo o PRD gerado](../m02-sdd-fundamentos/fc09-m02-a11-entendendo-o-prd-gerado.md) · [Criando especificação e plano](../m02-sdd-fundamentos/fc09-m02-a13-criando-especificacao-e-plano.md) →
