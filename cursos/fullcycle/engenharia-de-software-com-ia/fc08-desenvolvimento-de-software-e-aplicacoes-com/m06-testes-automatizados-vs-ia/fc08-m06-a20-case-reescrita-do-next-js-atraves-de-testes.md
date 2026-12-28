---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 20
titulo: "Case - Reescrita do Next.js através de testes"
duracao: "11:00"
status: transcrita
conteudo_id: 17606
video_id: "a12a3d15-7b41-4814-9694-a4aed53c96ac"
temas: []
---

# Case - Reescrita do Next.js através de testes

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [TDD na prática e analise de edge cases](../m06-testes-automatizados-vs-ia/fc08-m06-a19-tdd-na-pratica-e-analise-de-edge-cases.md) · [Arquitetura do projeto - StreamTube](../m07-projeto-pratico-workflow-base/fc08-m07-a01-arquitetura-do-projeto-streamtube.md) →

## Resumo da plataforma

### Testes como especificação executável
Uma suíte de testes deixa de ser apenas um mecanismo de validação quando passa a definir, de forma executável, o comportamento esperado do sistema. Foi isso que tornou possível a reescrita do Next.js: em vez de depender só de documentação textual, o comportamento correto já estava codificado em milhares de testes. Quando a meta é “fazer os testes passarem”, a equipe ganha um critério objetivo de equivalência entre a implementação antiga e a nova. Nesse cenário, os testes funcionam como contrato técnico do software.

### Por que esse caso foi viável com IA
A reescrita só foi plausível porque o domínio já estava muito bem especificado e amplamente presente no treinamento dos modelos. O Next.js tem documentação extensa, grande base de usuários, histórico público de dúvidas e respostas e uma API conhecida pelos agentes. Isso reduz alucinação e aumenta a chance de a IA propor implementações compatíveis com o framework original. Nem todo projeto oferece essas condições, então o caso não deve ser tratado como universal.

### Suíte herdada e equivalência comportamental
Herdar a suíte de testes do sistema original permite medir equivalência comportamental sem precisar reescrever toda a especificação do zero. Se os testes que validam o Next.js também passam no vNext, a nova implementação preserva o comportamento coberto por essa suíte. Essa abordagem não prova identidade absoluta entre os sistemas, mas fornece uma base forte de confiança operacional. Em migrações e reescritas, isso vale mais do que comparações subjetivas de código.

### O papel estratégico dos testes na reescrita
O ponto central não foi apenas usar IA para gerar código, mas usar testes para governar a geração de código. Cada linha produzida precisava satisfazer o mesmo padrão de qualidade já imposto ao framework original. Isso muda a função dos testes: eles deixam de ser etapa final de verificação e passam a orientar a construção do sistema. Em projetos com IA, essa inversão é estratégica porque reduz o risco de velocidade sem controle.

### Iteração até os testes passarem
O workflow adotado foi simples e poderoso: definir uma tarefa, pedir a implementação, executar a suíte, analisar falhas e iterar até aprovação. Esse ciclo transforma erro de teste em feedback operacional para o agente, em vez de tratá-lo como fracasso do processo. Retomando o uso de TDD já trabalhado antes, a diferença aqui é a escala: a iteração não guia apenas uma função isolada, mas a reescrita de um framework inteiro. O valor está na repetição disciplinada do ciclo, não em uma geração única “mágica”.

### IA como acelerador, não como fonte de verdade
A IA acelerou a implementação do vNext, mas a fonte de verdade continuou sendo a suíte de testes do Next.js. Isso é decisivo porque modelos podem produzir código plausível, porém incorreto, especialmente em sistemas grandes. Quando existe um contrato executável forte, a IA pode explorar soluções com muito mais velocidade sem comprometer a segurança técnica. Sem essa base, a mesma velocidade produziria apenas confiança ilusória.

### O que o caso ensina para projetos comuns
A principal lição não é “reescreva frameworks com IA”, mas “construa testes fortes o suficiente para permitir mudanças radicais com segurança”. Retomando auditoria, gates, testes visuais e execução automatizada já vistos antes, todos esses elementos convergem para o mesmo objetivo: criar uma base confiável para delegar trabalho à IA. Quanto melhor a suíte, maior a capacidade de migrar, refatorar ou substituir partes do sistema sem perder comportamento. Testes bem desenhados aumentam não só qualidade, mas também opcionalidade arquitetural.

### Impacto prático da fundação de testes
O caso do vNext mostra a camada mais profunda do uso de testes com IA: eles podem sustentar a reescrita completa de um sistema relevante. Isso só acontece quando testes cobrem features e edge cases de forma suficientemente rica para servir como contrato herdável. Nessa condição, a IA deixa de operar no escuro e passa a trabalhar contra um alvo verificável. O ganho real não é apenas produtividade; é velocidade com critério de aceitação confiável.

## Transcrição

**[00:01]** E galera, pra gente terminar com chave de ouro essa parte de testes, tá? Eu quero mostrar pra vocês o quão importante... Conseguir entender e trabalhar com testes na hora que você está trabalhando com o IA é algo fenomenal. O que aconteceu foi o seguinte, recentemente um camarada que trabalha na Cloudflare, ele resolveu, adivinha fazer o quê? Reescrever o Next.js usando o IA em uma semana. Então, o que o cara fez foi o seguinte, ele reescreveu o Next.js. Basicamente, foi isso que ele fez. Em uma semana, 1.100 dólares de token, ele conseguiu reescrever o Next.js inteiro. E eu não quero passar aqui e fazer com que isso seja um post falando sobre Next.js.

**[00:52]** Eu quero trazer muito mais aqui o nível de metodologia que ele utilizou para fazer isso. Obviamente, o grande ponto que ele queria fazer, ele chamou esse cara de vNext, basicamente porque ele é feito em cima do Vite para fazer o deploy no CloudFlare Workers e para conseguir tirar um pouco o Detected do Next.js diretamente com a Vercel. Mas o grande ponto é o seguinte, ele traz o problema do Next.js, que eu não quero saber, e ele iniciou essa história do vNext aqui. Então, ele mostra como é que instala e etc. e os números e tudo mais e tal. Coisas interessantes aqui de números, somente para contextualizar, o Next.js 16.1.6 com TurboPack, Ele trouxe aqui com 3.7.38 segundos, tá? E o VNEXT com o VT7, com o rollup, demorou 4.64, ou seja, 1.6 mais rápido que o Next.js.

**[02:02]** e com o 8, com o rundown, dá 1.67 segundos, quatro vezes mais rápido que o Next.js. Em relação a bundle, o tamanho do arquivo gesipado, basicamente, a 56% menor. Então, o que a gente está querendo dizer é que o cara, em uma semana, ele reescreveu o Next.js inteiro, conseguiu fazer esse cara, no final das contas, compilar quatro vezes mais rápido e ficar com o tamanho do bundle size 50% a menos. O cara fez isso em uma semana e tudo mais. Aqui ele explica muito sobre como fazer deploy e eu não estou interessado nesse momento aqui.

**[02:47]** O que eu quero mostrar aqui para vocês que tem nesse artigo que é interessante aqui? É essa parte. Taking on Next.js Challenge, but this time with AI. Então, o grande ponto aqui é que, para fazer isso, demoraria anos, ainda mais um projeto tão grande quanto o Next.js. Então, são muitas coisas, ele coloca a quantidade de módulos e etc e tudo mais. Mas o que aconteceu? Ele falou o seguinte, esse problema, ele foi feito pra IA, tá? E ele falou assim ó, olha só que interessante, nem todo projeto vai ser desse jeito. Esse one foi por conta de algumas coisas que foram alinhadas de cara. O quê? O Next.js é muito bem especificado. Então, ele tem uma documentação extensiva e massiva com base de usuários, com anos de Stack Overflow e respostas e tutoriais.

**[03:51]** A API do Next.js está extremamente treinada com todos os tipos de dados na hora que as IAs fazem os treinamentos. Quando você pede para o cloud implementar um GetServerSideProps ou ExplainHowUserRouterWorks, ele não vai alucinar, porque ele sabe como o Next funciona. Ou seja, tem um ponto importante. o agente, o treinamento, o modelo entende de Next.js. Esse é um aspecto. O outro ponto, que na minha opinião é o ponto mais importante na realidade, é que o Next.js já tem um sistema elaborado de teste, tá? Ou seja, se você olhar o repositório do Next.js, ele tem um link ali, o que acontece? Existem ali milhares de testes end-to-end cobrindo tudo com Test Features e Edge Cases.

**[04:49]** Então, o grande ponto aqui é o seguinte, uma vez que você tem os testes todos feitos para você, o que aconteceu? Os testes viraram a especificação do software dele. A documentação do software dele era fazer os testes passarem, tá? Então, qual que foi a grande sacada, aqui tirando os detalhes de como ele fez as implementações de forma específica, foi o quê? Que ele acha que, alguns meses atrás, isso não seria possível, principalmente por tamanho de codebase, os módulos não estavam tão bons, etc. Mas, o que realmente eles conseguiram fazer aqui foi o seguinte, eles conseguiram escrever esse novo framework, o VNEXT, usando o IA, mas a coisa mais importante é que cada linha passou pela mesma qualidade de código que os testes que o Next.js faziam. Então, para que ele ganhasse um pouco mais de confiança de que o software que ele estava criando iria funcionar, era basicamente fazer com que o que ele estava escrevendo passasse na suíte de testes que já estava pronta do Next.js. Então, olha só que interessante, uma vez que você tem todos os testes definidos nesse caso ali, na hora que ele foi começar a fazer o desenvolvimento, simplesmente ele pensou, cara, eu vou fazer esses testes passarem. Óbvio que tem muito mais coisas em relação a isso, tá pessoal? Leiam, depois com calma esse artigo eu tô passando por cima e focando especificamente na parte de teste, que é o contexto que a gente tá nesse capítulo, tá? Ele utilizou o Cloud em OpenCode, que depois eu recomendo que você olhe, o OpenCode.ai, é um...

**[06:49]** é um outro agente de programação com IA, e ele utilizou o Cloud por baixo do OpenCode. E aqui, o que ele fez, basicamente? Ele tinha que ter um workflow básico. Então, ele fez o quê? Definiu uma tarefa, que é implementar o Next Navigation Sheet usando esse cara, usando useSearchParents, usingRouter. Depois, ele falou, vou pedir para a IA escrever a implementação e os testes. Ele roda os testes, se o teste passou, faz o merge, se não, dá erro, o output, e faz iterar até passar. E aí, basicamente, o que começou a acontecer no final das contas, galera? Ele tinha os testes, ele pediu para a IA implementar, rodava os testes, fazia passar, fazia passar, e ele conseguiu desenvolver essa parada em uma semana.

**[07:38]** Ele gastou aproximadamente 800 sessões dentro do OpenCode, um total de custos de US$ 1.100 em API tokens do cloud. O que eu vou dizer para você que é muito barato. Muito barato mesmo! pra conseguir fazer um... Nossa, é muito barato, galera! Pra você conseguir refazer um framework, que é um dos mais utilizados no mundo atualmente, fazer esse cara reduzir o tamanho pela metade e multiplicar a velocidade dele por 4, simplesmente, isso aí não tem quase que explicação. Então, o grande ponto que eu quero trazer aqui pra vocês é o seguinte, perceba como o teste de software pode ser algo muito mais poderoso quando a gente está trabalhando com IA do que a gente imagina. Sem dúvida alguma, se o Next.js não tivesse essa suíte de teste pronta, esse cara não ia ter conseguido fazer isso. Porque o que dava tranquilidade para ele saber que a migração dele, a reescrita do Next.js estava indo bem, era garantir que os testes que existiam estavam passando.

**[08:46]** Se todos os testes do Next passam com o Next, e todos os testes do Next passam com o software reescrito dele, significa que ele vai ter o mesmo resultado que o Next está tendo. E depois ele fez as confirmações no benchmarks e etc. Pelo que eu estou sabendo, já tem de cara várias empresas já utilizando esse VNext em produção, uma vez que ele teve uma confiabilidade extremamente alta para que você... pelo fato de estar passando ali em diversos... em todos os testes que o Next está passando. Então, é algo simplesmente de você conseguir refletir e pensar realmente, galera, no quê? Pense o seguinte, tá? Pense o seguinte, o quanto você gasta tempo com testes no dia-a-dia e o quanto que você pode agora dar um shift, mudar a forma de você pensar em testes com a IA na sua frente. Hoje, você teve a possibilidade de ter uma pancada de opções e formas de a gente falar com testes, verificar, auditar, criar, fazer gates de testes, fazer testes visuais, trabalhar com TDD e, inclusive, agora ver um exemplo como esse para ver o quão isso é possível, tá? Então, espero que você tenha curtido esse capítulo. Ele, para mim, é um dos capítulos mais importantes, inclusive, para você desenvolver com o IA, porque não existe desenvolvimento de software sem teste. Não existe desenvolvimento de software com o IA sem fazer com que a IA suba o ambiente dela. Não existe ambiente de desenvolvimento com o IA hoje em dia sem skills, sem comando, sem agentes. Então, são esses pontos que estão dando a base para que a gente consiga desenvolver software com o IA cada dia a mais de uma forma efetiva daqui para frente. Eu sei que, eventualmente, você está ali super ansioso para sair desenvolvendo um monte de software, mas, galera, isso aqui é fundação.

**[10:45]** só dessas coisas que eu tô passando pra você, se você aplicar um pouquinho no seu trabalho, você já vai sentir a diferença. Mas, obviamente, tem bastante chão aí pela frente, então, espero que vocês estejam curtindo, um grande abraço e até o nosso próximo vídeo.

---

← [TDD na prática e analise de edge cases](../m06-testes-automatizados-vs-ia/fc08-m06-a19-tdd-na-pratica-e-analise-de-edge-cases.md) · [Arquitetura do projeto - StreamTube](../m07-projeto-pratico-workflow-base/fc08-m07-a01-arquitetura-do-projeto-streamtube.md) →
