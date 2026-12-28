---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 16
titulo: "Criando arquivo de decisões técnicas da fase 02 de frontend"
duracao: "06:40"
status: transcrita
conteudo_id: 17953
video_id: "2eb411a4-fee5-43f3-bcef-60bfe29369b5"
temas: []
---

# Criando arquivo de decisões técnicas da fase 02 de frontend

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Entendendo a skill de inventário das telas](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a15-entendendo-a-skill-de-inventario-das-telas.md) · [Criando inventários das telas da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a17-criando-inventarios-das-telas-da-fase-02.md) →

## Resumo da plataforma

### Research como pré-requisito do inventário de telas
O `screen inventory` depende de um `research` prévio da fase para identificar quais capabilities e áreas do front-end estão realmente em escopo. Sem esse contexto, a skill não consegue inferir corretamente o que deve ser inventariado e exige entradas manuais adicionais. A trava existe para forçar um ponto de partida consistente: primeiro definir o espaço de decisão técnica, depois mapear as telas afetadas por essas decisões.

### Escopo isolado para front-end
Nesta fase, o `research` é executado explicitamente apenas para o front-end, porque o back-end já teve suas decisões consolidadas. Esse recorte evita que o processo reabra temas do NestJS e concentra a análise em rotas, BFF, autenticação, formulários e comportamento do cliente. O resultado é um arquivo de decisões mais útil para implementação incremental no Next.js.

### Decisões técnicas como base do planejamento
O arquivo gerado pelo `research` concentra decisões que afetam diretamente a arquitetura do front-end, como estratégia de cookie, sessão, BFF e biblioteca de formulários. Como o workflow já rastreia decisões anteriores, o novo conjunto não nasce isolado: ele se ancora em definições já tomadas para OpenAPI, MSW, tokens e contratos do back-end. Isso reduz inconsistência e mantém continuidade entre fases.

### Autenticação com BFF cookie-based
A decisão por um BFF `cookie-based` define onde a autenticação vive e como o browser interage com o sistema. Retomando o BFF já estabelecido anteriormente, o ponto novo aqui é a política de armazenamento do token entre browser, camada Next.js e integração com o Nest. Essa escolha organiza o fluxo de login em torno de cookies e sessão, em vez de expor diretamente a lógica de token ao cliente.

### Sessão no servidor e armazenamento de token
Quando o front-end usa um BFF, a pergunta central deixa de ser apenas “qual token usar” e passa a ser “em qual camada ele deve ficar”. A decisão observada aponta para um modelo em que o token participa de uma sessão no servidor e também se relaciona com o cookie no browser. Isso importa porque afeta segurança, renovação de credenciais e a forma como o front-end faz chamadas autenticadas sem espalhar detalhes sensíveis pela aplicação.

### Iron Session como estratégia de sessão
`Iron Session` aparece como candidata para implementar a estratégia de sessão sem exigir armazenamento tradicional de sessão no servidor. O mecanismo se apoia em cookie criptografado, que é descriptografado a cada requisição, reduzindo dependência de um session store centralizado e favorecendo escalabilidade horizontal. A escolha, portanto, não é apenas de biblioteca: ela define um modelo operacional para autenticação stateful com menor custo de infraestrutura.

### Orquestração de refresh token
A renovação de credenciais precisa de uma política explícita, porque `access token` e `refresh token` têm ciclos de vida diferentes e impactam a experiência de login. A orquestração do `refresh token` determina quando renovar, em qual camada executar essa renovação e como evitar falhas silenciosas ou estados inconsistentes de sessão. Em um front-end com BFF, essa lógica tende a ficar centralizada no servidor intermediário, não espalhada pelos componentes.

### Escolha da biblioteca de formulários
A decisão por `React Hook Form` se encaixa no conjunto de escolhas do front-end porque formulários são parte crítica do fluxo de autenticação e de outras interações da fase. A biblioteca reduz custo de controle de estado, integra bem com validação e costuma oferecer melhor ergonomia para formulários complexos do que abordagens totalmente manuais. Aqui, a relevância não está em redefinir formulários, mas em registrar a dependência técnica que orientará a implementação.

### Lacunas de decisão e impacto no Playwright
Playwright já havia sido definido como ferramenta de E2E em decisões anteriores, mas ainda não aparece consolidado neste ponto porque o projeto não recebeu instalação nem configuração correspondente. Essa ausência é relevante: decisões técnicas não devem depender apenas de intenção documentada, mas também de presença operacional no contexto da fase. Se necessário, a decisão pode ser promovida para o contexto atual para influenciar corretamente a implementação futura.

### Do research ao inventário de telas
Com as decisões técnicas registradas, o inventário de telas deixa de ser apenas uma enumeração visual e passa a refletir autenticação, rotas, formulários e integrações reais da fase. O mapeamento das telas se torna mais preciso porque já sabe quais fluxos existem, quais dependem de sessão e quais exigem suporte do BFF. O inventário, portanto, é consequência de contexto arquitetural suficiente, não uma etapa isolada.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer o research para ter as decisões técnicas a serem tomadas para essa fase 2 de front-end. Mas antes de rodar o comando de research, eu rodei o comando de screen inventory, que é a nossa skill que nós vamos fazer nessa aula. Mas para demonstrar que ela está ligada a esse research, a essas decisões técnicas, ela vai usar isso como referência. Se eu rodar antes de ter o research aqui da fase 2 somente para o front-end, nós vamos sempre colocar assim para que ele não faça nada de back-end porque já está criado, ele vai falar que ele não consegue identificar as capacidades. Então ele está falando para eu rodar aqui o research da fase 2 front-end, pode ser apenas dessa forma.

**[00:55]** Porque nós precisamos saber o que está sendo coberto e inicia-se através do research. É uma trava que eu coloquei apenas para que nós tenhamos mais contexto, porque se eu rodá-la diretamente sem ter algo do tipo, ou nós teríamos que informar aqui, ou ficar apontando mais coisas. Então, nós vamos pegar esse mesmo bloco, só vou trocar aqui por... research, e aqui nós vamos ter um arquivo com muitas decisões, porque vai ter questão de cookie, questão de formulário, alguma questão de BFF, outras configurações, a parte de client, enfim, vamos ter muitas coisas a serem decididas.

**[01:51]** Ainda mais porque nós já temos muitas decisões técnicas. Está vendo que ele está rastreando o que nós já temos também? Então, vamos ver. o que ele vai mandar aqui para a gente, porque ele vai acabar fazendo algumas perguntas. Na verdade, ele nem perguntou nada, gerou aqui sete decisões. Vamos verificar essas decisões que foram tomadas. Então, temos aqui o Next Front End, Primary Subject, ele já identificou aqui as rotas que vamos trabalhar, vai ter a parte ali do ALF e do BFF também.

**[02:39]** Aqui eu já vejo que ele vai trabalhar com a sessão no servidor, nós vamos destrinchar isso depois. Não temos nada para o NestJS, ele já foi totalmente coberto. Ok. Então temos âncoras para as outras decisões. Configuração base do Nest, OpenMPI, MSW, token de back-end, a questão ali do tempo, de rotação do token, isso aqui aponta para a decisão. Do back-end, do e-mail token shape, que tem a questão do envio do link, ok. Então a primeira decisão é sobre autenticação.

**[03:26]** Vamos ver qual é a decisão dele. Vai ser um BFF cookie-based. Nós temos que entender que vai existir o front, vamos colocar o browser, vai comunicar com o BFF do Nest. do next.js e o next com o next. Então, quando eu me autenticar, aonde que eu vou guardar o token? O token vai ser guardado aqui ou aqui, ou nos dois lugares ao mesmo tempo, enfim. Então, a princípio, pelo que eu vi, é que ele vai trabalhar com um cookie, ele vai ser guardado numa sessão aqui no servidor e vai ser guardado no browser.

**[04:18]** Então, é uma política básica. para poder fazer essa autenticação. Agora, session cookie strategy, para a questão aqui do login, ele está coberto por ela. Se nós vamos guardar o access token e refresh token, provavelmente ele vai escolher, eu ia falar que a A foi a B. O Iron Session é uma decisão que eu usaria, porque eu também trabalho bastante com o Next, então ele vai usar aqui o Iron Session, que é uma... Eu não sei se exatamente ele vai instalar uma biblioteca ou se ele vai usar esse conceito que com Iron Session eu não preciso armazenar essa sessão no servidor, o que deixa livre para poder escalar.

**[05:04]** Ele vai criptografar o cookie e sempre descriptografa quando recebe as chamadas. Ok. Temos a questão da orquestração do refresh token, que é importante para poder fazer a renovação. Formulário de... ou melhor, biblioteca de formulário, ele deve escolher essa primeira opção aqui do React Hook Form, que é a que eu escolheria, aqui está a opção A, enfim, temos várias decisões importantes para esse primeiro desenvolvimento. Agora, não temos algo aqui do Playwright, porque nós não fizemos nenhuma configuração ainda no projeto, não instalamos nada, então isso aqui nós deveríamos...

**[06:01]** ter mais atenção, poderia pedir, inclusive, para ele já consolidar isso aqui nas decisões técnicas, porque já serve para outras decisões que vão vindo, ou eu poderia adicionar também no contexto. Eu posso fazer essa adição, que depois ela vai acabar incidindo lá na implementação. Então, eu vou deixar exatamente dessa forma. para que nós vejamos como ele vai lidar com isso, porque em algum momento ele vai ter que instalar, Playwright, fazer arquivo de configuração e tudo mais. Então, com isso aqui feito agora, nós vamos conseguir fazer o inventário das telas.

---

← [Entendendo a skill de inventário das telas](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a15-entendendo-a-skill-de-inventario-das-telas.md) · [Criando inventários das telas da fase 02](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a17-criando-inventarios-das-telas-da-fase-02.md) →
