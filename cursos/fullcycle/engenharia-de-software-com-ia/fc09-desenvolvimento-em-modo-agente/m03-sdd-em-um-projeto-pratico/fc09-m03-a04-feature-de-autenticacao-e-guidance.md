---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 4
titulo: "Feature de autenticação e guidance"
duracao: "12:03"
status: transcrita
conteudo_id: 17782
video_id: "e5d48190-913c-4d9b-b442-0622643b0a48"
temas: []
---

# Feature de autenticação e guidance

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Desenvolvendo primeira feature e PR](../m03-sdd-em-um-projeto-pratico/fc09-m03-a03-desenvolvendo-primeira-feature-e-pr.md) · [Playwright-cli e potenciais problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a05-playwright-cli-e-potenciais-problemas.md) →

## Resumo da plataforma

### Autenticação como Core Feature
Autenticação é uma Core Feature quando estabelece a base operacional da área interna do sistema. Aqui ela não aparece como um detalhe isolado, mas como infraestrutura de acesso para rotas protegidas, sessão de usuário e redirecionamento para `/app`. Isso faz a feature crescer em escopo técnico, porque precisa articular persistência, leitura de sessão, formulários, validação e fluxo de navegação.

### Costura entre features
Retomando o bootstrap já criado anteriormente, uma feature não nasce isolada: ela precisa se conectar ao que a anterior deixou preparado. O `getSession` em `_lib/session.ts` existe aqui como stub justamente para permitir essa continuidade, mesmo antes da autenticação real estar implementada. Essa costura reduz retrabalho e cria pontos de extensão explícitos, o que é essencial em SDD quando o desenvolvimento evolui por incrementos encadeados.

### Stub como contrato provisório
Um stub é uma implementação mínima que preserva a interface esperada enquanto a lógica definitiva ainda não existe. Neste caso, `getSession` retorna `null`, não porque essa seja a regra final, mas porque a Feature 1 precisava deixar um contrato utilizável pela Feature 2. O valor do stub está em permitir integração progressiva sem bloquear o avanço das próximas entregas.

### Especificação detalhada para fluxos de autenticação
A especificação da feature descreve os fluxos de `register`, `login` e `logout` em nível operacional. Isso inclui páginas, formulários, `server actions`, validações, consulta de usuário, verificação de password e decisões de redirecionamento. Em features com mais back-end, a especificação tende a ser maior porque precisa cobrir estados, transições e regras de persistência com mais precisão.

### Data flow como guia de implementação
O data flow transforma requisitos em sequência executável de passos. No registro, o fluxo parte do acesso à rota, passa pelo submit do form, executa validações e decide se cria ou rejeita o usuário; no login, inclui busca do usuário e verificação de credenciais; no logout, encerra a sessão. Esse encadeamento evita lacunas entre interface, regra de negócio e persistência.

### Decisões técnicas e assumptions
Decisões técnicas registram escolhas feitas durante a definição da feature, como modelagem, contratos e abordagem de implementação. Já as assumptions representam inferências não explicitamente confirmadas, mas necessárias para o sistema avançar. Separar os dois é importante porque permite revisar o que foi decidido conscientemente e o que ainda depende de validação.

### Correlação entre critérios de aceitação e testes
Critério de aceitação útil não fica solto no PRD: ele precisa apontar para recursos implementados e para testes que comprovem seu atendimento. A correlação entre critério, recurso e teste cria rastreabilidade, o que facilita validar se a feature realmente entrega o comportamento esperado. Em autenticação, isso é especialmente relevante porque pequenos desvios de fluxo comprometem acesso, segurança e experiência do usuário.

### Especificação ampliada por persistência e infraestrutura
Quando a feature inclui banco de dados, SQL, modelagem em Prisma, variáveis de ambiente e Docker Compose, a especificação deixa de ser apenas de interface e passa a ser também de infraestrutura de execução. Isso explica por que a autenticação gera um documento mais denso do que uma landing page. O aumento de detalhe não é excesso: é reflexo do número maior de componentes que precisam funcionar em conjunto.

### Plano em stages e steps
O plano de execução organiza a implementação em stages e steps para reduzir ambiguidade operacional. Em vez de pedir “implemente autenticação”, a feature já separa pré-requisitos, fundação de banco, Prisma, autenticação e `server actions` em etapas menores. Essa decomposição melhora a previsibilidade do agente e facilita acompanhar progresso, dependências e ordem de construção.

### Guidance mínimo no `CLAUDE.md`
Retomando a separação entre especificação e guidance já estabelecida, o `CLAUDE.md` pode carregar instruções permanentes para evitar repetir prompts operacionais. A regra `Load Next Best Practices skill at the start of any session that will touch code TS, TSX, route, server actions, Prisma, etc.` funciona como guidance leve: não define toda a execução, mas orienta o agente a iniciar com um conjunto de boas práticas adequado ao tipo de código. Isso reduz fricção sem ainda entrar em um harness mais rígido.

### Branch por feature e execução isolada
Criar uma branch com o nome da feature mantém o trabalho isolado do fluxo principal e preserva rastreabilidade entre especificação e implementação. Essa prática já vinha do fluxo anterior e aqui é aplicada novamente para a F02 antes de acionar o agente. O isolamento por branch é especialmente útil quando a feature altera banco, sessão e rotas, porque concentra mudanças correlatas em um único contexto de revisão.

### Foco em SDD com guidance progressivo
O ponto central aqui não é maximizar controle do agente desde o início, mas aplicar guidance progressivo. Primeiro, a especificação estrutura o problema; depois, pequenas instruções permanentes refinam o comportamento do agente; por fim, mecanismos mais intencionais, como Harness Engineering, entram quando houver necessidade de controle mais forte. Esse fluxo preserva a ideia de SDD: a especificação conduz, e o guidance complementa.

## Transcrição

**[00:00]** Bom, pessoal, então, nosso ponto agora aqui é ir para a nossa Feature 2. Eu gerei essa Feature 2, para que você não fique esperando 10 horas aqui, tá? E o ponto importante aqui dessa nossa Feature 2 é o seguinte, né? Vamos apenas dar uma olhada nela, não quero ficar muito tempo aqui nela, tá? Mas, basicamente, a ideia dela, ela também é uma Core Feature, porque ela dá toda a base... para a parte interna do sistema, então ela é a autenticação. Então, technical overview, vai ter usuário, vai ter uma session com a tabela de password e vai ter um cookie backend session store que está compartilhado em um get session reader consumido para o sistema de autenticação.

**[00:52]** Vai ter a rota register, barra login e vai redirecionar para a barra app. Por que ele sabe que vai redirecionar para a barra app, pessoal? Porque tem toda aquela história de uma feature grudar na outra. Ele coloca por quê? Porque toda feature que foi feita, que foi dependendo da feature 01 que a gente fez, da landing page, tem o bootstrap do projeto. Inclusive, ele tem ali o session .ts, que é uma stub. Então, isso aqui, galera, que é algo importante. Se você olhar aqui, a underline lib, session .ts, você vai ver aqui que o getSession, ele sempre retorna em branco. Se você perceber, essa responsabilidade não necessariamente teria que ser da feature que faz a landing page.

**[01:43]** Concorda comigo? Porque isso faz parte da autenticação. Porém, como uma feature precisa grudar na outra, o que acontece? A feature de landing page já criou uma base de getSession como uma stub para que a segunda feature já esteja preparada para fazer esse CRUD, vamos dizer assim, para fazer essa integração. Então, aqui ele até colocou, feature1 stub, this module will replace pela feature2 authentication system. Até então, o getSession apenas retorna nulo por conta disso. Então, se você perceber, há essa dependência, né? de uma feature com a outra que acaba acontecendo.

**[02:30]** E aí tem o que está no escopo, tudo que vai ser feito, como é que vai ser feito, vai ter um Docker Compose, vai ter um .wav e .local no workflow, o Docker Compose ele vai subir, pode utilizar, o que está excluído, impactos, arquivos, e galera, aqui vai longe, que é toda a especificação de como é que funciona. Então tem todos os arquivos, as especificações, o visitante, acesso barra register, register barra page, tem o form, daí tem o submit, daí tem o server action, faz a validação, se está inválido, se não está inválido, se existir, ou seja, ele traz todos os aspectos aqui para a gente. Mas esse aqui é o data flow de registrar. A gente tem o data flow da outra parte, que é o de login.

**[03:17]** Visita o login, faz o login, etc., valida, busca. O usuário verifica o password, se não retorna. Então, ele gera todo esse fluxo aqui para a gente e como é que funciona o fluxo de logout. E aí tem as decisões técnicas. Essas decisões técnicas, elas foram feitas na entrevista, na hora que eu fui gerar as conversas ali com o modelo. Então, isso aí é um ponto importante para a gente conseguir trabalhar. Então, aqui, olha as instruções e tudo mais. Então, essa que é a ideia principal, ele gerou essas especificações, os contratos da API que ele vai trabalhar, ou seja, aqui já é uma especificação, como tem muito back-end, acaba sendo uma especificação muito maior, no final das contas, do que necessariamente uma especificação daquela landing page, porque tem mais código, tem mais detalhes, então ele traz até tabelas do banco de dados, o SQL.

**[04:20]** que ele vai precisar, como que isso pode ser modelado lá no Prisma, a estratégia de teste de como que isso funciona. E uma das coisas mais interessantes de tudo isso, novamente, é que ele vai conseguir entender o mapeamento e os critérios de aceitação, ou seja, baseado no critério de aceitação do PRD, vai estar coberto esses critérios aqui. Esses critérios vão ser baseados nesses recursos que vão ser feitos. Esses aqui vão ser baseados nesses caras, nesses testes aqui. Esse vai ser nesse. Então, ele traz uma correlação do que é critério e para eu testar esse critério, o que vai precisar fazer.

**[05:06]** Então, isso aí é um ponto importante. Está falando que é uma cross-features. E assumptions, basicamente, é o que ele acha que deve fazer. Ou seja, o que ele tirou da cabeça dele, que não foi feito em uma entrevista, e se eu quiser, eu posso vir aqui e mudar e avaliar. Então, normalmente, é super importante a gente trabalhar nesse tipo de aspecto. Então, basicamente está aqui, lembrando que ele já está preparando, inclusive, essa feature para outras features lá da frente. Então, é importante que você consiga ver. E depois, nós temos aqui o nosso plano. que ele trouxe aqui para a gente trabalhar. Ou seja, ele vai usar esse plano, aqui são os pré-requisitos, e aqui tem passo 1, banco de dados e fundação.

**[05:59]** Prisma, aqui, autenticação, daí vai, server actions, daí tem todos os passos aqui que ele faz. E, ou seja, tem quatro steps, quatro fases, quatro stages, com quantos steps? com 15 steps para ele fazer cada um desses stages aqui para mim. Então, isso aí eu acho que é um ponto importante. E agora, para a gente conseguir fazer, basicamente, o que eu vou trabalhar vai ser basicamente o que a gente fez da outra vez. E enquanto ele vai gerar isso, no vídeo futuro, lá em seguida, eu quero mostrar a estrutura do PRD, porque é muito importante que você vai... entendendo como uma feature costura a outra, tá? Então, se você perceber, eu tô reforçando muito isso, porque essa é a maior dor de todo mundo que vai trabalhar com SDD, tá? Então, tá aqui essa feature de como que ela vai ser feita e como que ela vai ali ser trabalhada, beleza?

**[07:03]** Eu vou colocar aqui pra mim, eu vou dar um... Eu posso mudar de branch, obviamente, aqui. Ou se eu quiser, eu não vou comitar diretamente no master, no main, mas o ponto importante aqui é que eu vou criar e vou mudar de branch para a gente conseguir trabalhar. Então eu vou pegar e vou chamar esse branch do nome aqui da minha feature, Tá? Então eu vou colocar aqui git checkout -b, vou colocar esse cara aqui dentro, legal? E agora que ele está dentro desse branch, eu vou pedir para ele fazer a mesma coisa que ele fez da outra vez, que é fazer a parte de implementação.

**[07:49]** E enquanto ele faz essa parte de implementação, eu quero mostrar para vocês também a parada e a skill do Playwright CLI também, que a gente viu ele utilizando da última vez. Ele pegou a skill que eu já tinha colocado ali no meu computador. Beleza? Então... Eu vou colocar novamente, sem nenhum prompt, e depois você pode ver que eu tenho um cara aqui, de Implement Feature, que facilita a minha vida, que tem mais regras, mas por enquanto eu vou fazer aqui na boa, aqui com vocês. Então eu vou colocar Implement, a F02, ele não está conseguindo, ele ainda não achou.

**[08:41]** Porque eu acho que não está comitado ou acabei de mudar. Implemente, eu vou colocar o arroba... Ixi, espera aí. É que eu estou com zoom gigante, então o Claudio acaba caindo. Implemente arroba... Vou copiar aqui o perf relativo. Aqui, baseado no arroba PRD, utilize a skill... Next best practice aqui pra gente, tá? Mas, o que que acontece? Pra eu não ficar agora escrevendo isso ali o tempo todo, o que que eu posso já começar a querer fazer, tá?

**[09:32]** E eu vou fazer isso de forma progressiva, pessoal, pra dar o mínimo de guidance, mas não vai ser algo com harness muito forte, porque a gente vai ter a parte de harness engineering, Tá? Então, o que eu posso fazer aqui pra facilitar a minha vida, eu posso... Chegar no meu Cloud.md, tá? E colocar uma parte assim, ó. Que eu tenho aqui. É a seguinte forma. Development. Load next best practices skill at the start of any session that will touch código TS, TSX, route, servers, actions, Prisma e etc. Basicamente, é isso aqui que eu estou colocando.

**[10:19]** Vamos ver agora que eu vou iniciar uma nova sessão. Vamos ver se esse cara... Se esse cara acaba subindo. Deixa eu copiar aqui somente para não perder o meu texto. E agora, deixa eu diminuir um pouquinho o meu zoom, galera. E agora eu vou colar esse cara aqui, tá? Não vou pedir para ele escrever para usar skill, Mas vamos ver como é que ele vai se comportar agora, daqui para frente. Vamos nessa. Vamos ver esse cara começando a iniciar. Então, ele está lendo a especificação e também... vai ler ali o nosso PRD para ele começar a fazer o desenvolvimento. Então, leu o CloudMD também, carregou a skill Next Best Practice, que foi importante para a gente, o mínimo de guidance que a gente está dando aqui para ele. E agora, provavelmente, ele vai começar a fazer o processo de desenvolvimento. Primeira parte, provavelmente ele vai explorar o que ele já tem pronto e daí ele vai começar a desenvolver. Fechou?

**[11:25]** Pessoal, eu vou deixar isso aqui rodando, tá? E aí eu quero entrar e falar para vocês um pouco do Playwright CLI por cima, tá? Porque isso aí vai ser feito de uma forma mais intencional quando a gente estiver na parte de Harness Engineering. Lembre que o nosso ponto principal aqui é focar no quê, no final das contas? Focar no SDD. A especificação é gerada e eu vou dar o mínimo de guidance ali pro nosso agente da forma como ele for trabalhar. Então, vamos nessa.

---

← [Desenvolvendo primeira feature e PR](../m03-sdd-em-um-projeto-pratico/fc09-m03-a03-desenvolvendo-primeira-feature-e-pr.md) · [Playwright-cli e potenciais problemas](../m03-sdd-em-um-projeto-pratico/fc09-m03-a05-playwright-cli-e-potenciais-problemas.md) →
