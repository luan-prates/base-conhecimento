---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 3
titulo: "Desenvolvendo primeira feature e PR"
duracao: "11:40"
status: transcrita
conteudo_id: 17781
video_id: "95fbec80-04f5-4367-8cc5-ebfcd306031a"
temas: []
---

# Desenvolvendo primeira feature e PR

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Instalando Skill para Next.js](../m03-sdd-em-um-projeto-pratico/fc09-m03-a02-instalando-skill-para-next-js.md) · [Feature de autenticação e guidance](../m03-sdd-em-um-projeto-pratico/fc09-m03-a04-feature-de-autenticacao-e-guidance.md) →

## Resumo da plataforma

### Classificação da execução guiada por skill

Uma skill ativa no ambiente funciona como uma camada de guidance operacional para o agente. Retomando a configuração anterior de Cloud Code e das skills do projeto, o ponto novo aqui é o uso explícito dessa skill no prompt para disparar a implementação da feature. Isso reduz ambiguidade na execução e força o agente a operar com convenções mais próximas do stack adotado, como boas práticas de Next.js. O ganho principal não é “ensinar” o framework ao modelo, mas restringir a forma como ele toma decisões durante a geração.

### Geração da feature a partir da especificação

A implementação da landing page parte diretamente da especificação já preparada anteriormente. Isso mostra o papel central do SDD: a execução automática só se torna confiável quando a feature já tem direção clara, critérios de aceitação e limites definidos. O agente não está “inventando produto”; ele está materializando uma decisão já tomada. Por isso, o investimento maior acontece antes da codificação, e não durante o commit.

### Execução autônoma do ambiente e adaptação de porta

Quando o agente sobe o projeto, ele também precisa lidar com o estado real da máquina, como portas já ocupadas. Nesse caso, a aplicação não ficou presa à porta padrão e foi iniciada em `3005` após detectar conflito nas anteriores. Esse comportamento importa porque desenvolvimento em modo agente exige autonomia operacional mínima: não basta gerar código, é preciso conseguir executar, inspecionar e continuar o fluxo sem intervenção manual a cada detalhe do ambiente.

### Validação visual com Playwright CLI

Playwright CLI permite automatizar inspeção visual e interação com a aplicação sem depender de uma integração via MCP. Em vez de o agente apenas assumir que a interface ficou correta, ele abre o browser, captura screenshots, registra snapshots e verifica a renderização das seções implementadas. Isso é especialmente útil quando os critérios de aceitação incluem estrutura visual, presença de CTAs e consistência de layout. A validação deixa de ser puramente textual e passa a observar o comportamento real da interface.

### Screenshots como artefato de aceitação

Os snapshots gerados durante a execução podem servir como referência para evoluções futuras da mesma feature. Lembra da ideia de uma feature “grudar” na outra? Aqui isso ganha forma concreta: a próxima implementação pode comparar sua saída com evidências visuais já aceitas anteriormente. Em um fluxo de Harness Engineering, esses screenshots podem virar parte dos critérios de aceitação e ajudar a preservar continuidade entre entregas sucessivas.

### Entrega parcial com links preparados para a próxima feature

A landing page foi considerada correta mesmo sem navegação funcional em `create account` e `login`. Isso faz sentido porque os links existem como contrato de integração com a próxima feature, mas ainda não precisam concluir o fluxo enquanto a autenticação não foi implementada. Em SDD, uma feature bem recortada entrega o que foi especificado agora e deixa pontos de extensão explícitos para o próximo passo. O resultado é uma sequência de incrementos conectados, em vez de uma tentativa de resolver tudo de uma vez.

### Commit automatizado com descrição contextual

O commit não é apenas um `git commit` mecânico; o agente usa o diff para produzir uma mensagem e uma descrição alinhadas ao que foi alterado. Isso melhora rastreabilidade porque o histórico passa a refletir intenção e escopo da mudança, não só um texto genérico escrito às pressas. Em times que trabalham com muitas entregas pequenas, esse detalhe reduz atrito na revisão e facilita entender por que determinada alteração entrou naquela branch.

### Pull request com sumário, testes e checklist de revisão

A pull request gerada automaticamente organiza a entrega em três frentes: resumo da mudança, evidências de validação e pontos de revisão humana. No exemplo, aparecem `npm test`, build executado, smoke test manual no browser e a orientação para verificar se a identidade visual corresponde ao estilo minimalista definido no PRD. Isso mostra um limite importante do modo agente: a automação acelera a produção e a documentação da mudança, mas a revisão final continua dependendo de julgamento humano, especialmente em aspectos visuais e de aderência ao produto.

### Especificação detalhada como mecanismo de assertividade

O principal efeito de uma especificação detalhada não é garantir que tudo funcione de primeira, e sim aumentar a qualidade das decisões tomadas durante a execução. Quanto mais claro o recorte da feature, mais cedo aparecem edge cases, dependências e pontos de integração entre etapas do projeto. Em vez de descobrir esses problemas só no fim, o processo antecipa incertezas e transforma parte delas em instruções verificáveis. Essa é a base para fazer uma feature evoluir naturalmente para a próxima sem perder coerência arquitetural ou funcional.

## Transcrição

**[00:01]** Bom, pessoal, agora que a gente já tem essa skill instalada, para quem utiliza Cloud Code, vale a pena você dar um reload de skills, mas isso vai valer para qualquer plataforma que você for falar, a skill tem que estar ativa ali no seu sistema. E o que acontece? Eu vou falar aqui para ele o seguinte, eu vou colocar aqui no meu prompt, na minha chamada, faço implementação. usando a skill, e eu coloquei o nome da skill aqui para mim. E agora eu vou pedir para ele fazer a execução aqui do meu projeto. Então, vou dar um enter aqui, e agora é onde que a mágica começa a acontecer, né? Ou seja, tudo que a gente fez com esse monte de vídeo que a gente viu...

**[00:56]** foi na realidade para a gente chegar nesse momento. Se você perceber, ele já carregou a skill Next Best Practice aqui para mim, então isso vai pelo menos dar um mínimo de guideline para a gente não sair criando muita coisa errada, apesar de que como o Next .js já é um projeto muito conhecido, a Yala já é muito treinada para isso, então raramente ela vai fazer algo muito diferente. Ali no Next, tá? Mas o grande ponto aqui é que a gente consegue ver esse processo de criação e de como que ele vai fazer. Existem também, pessoal, algumas abordagens que cada dia estão acontecendo mais, tá? Que é usar as ferramentas, como que eu posso dizer, sem estar dentro da IDE, tá?

**[01:49]** E parte de algumas features eu vou mostrar isso aqui para vocês, mas não necessariamente... você é obrigado a trabalhar qualquer coisa dessa forma, tá? Mas se você ver, ele está aqui trabalhando e ele está aqui produzindo a minha landing page e está rodando e a gente tem que aguardar, ele está dando build. Vamos ver quanto tempo ele demora para criar. Se ele fizer isso de uma forma mais rápida, vai ser melhor aqui para a gente olhar. Vou dar um pause aqui somente para ele terminar esse processo. E pessoal, olha só o que está acontecendo aqui. Ele saiu criando, ele foi ver portas que estavam utilizadas, viu que a minha porta 3000, 3001, 3002 estavam usadas, ele subiu na porta 3005. Mas olha só o que começou a acontecer, o que ele começou a fazer aqui.

**[02:40]** Ele utilizou uma skill chamada Playwright CLI, que eu vou falar dessa skill aqui para vocês também. E o que ela faz? Ela utiliza o Playwright. para conseguir tirar screenshots e ver como é que está a tela. Mas o que acontece? O Playwright é algo muito importante. Ele é extremamente utilizado, mas normalmente ele é utilizado via MCP. Por outro lado, existe um projeto do próprio Playwright que é chamado de Playwright CLI. Ou seja, você não precisa usar MCP. Basta você ter uma skill do Playwright CLI que a IA não fica ali o tempo todo chamando o MCP e toda aquela história.

**[03:31]** Ele saiu executando o comando CLI, tirando os prints e conseguindo fazer todas as interações no site, no sistema. Então, por padrão aqui, como tinha critério de aceitação, provavelmente o meu modelo já olhou e falou: deixa eu ver como é que está saindo esse site para ver se a parada está funcionando. Então, ele criou aqui para mim, carregou a skill Playwright CLI. Perceba, eu não coloquei nada disso no cloud.md, tá? Mas ele conseguiu carregar, porque eu tinha, e aí o nosso próximo passo eu vou mostrar depois melhor aí para vocês o Playwright CLI também, tá? Então, ele subiu o servidor, tá? Na porta 3005. Aí ele, com o Playwright, abriu o browser, né? Depois disso, tirou o snapshot.

**[04:18]** Depois disso, salvou o snapshot. Depois disso, colocou, deixa eu scrollar mais para baixo agora. Depois disso, tirou, viu que está renderizando correto todas as sessões. Parou o servidor. E aqui, ele falou para mim que fez a landing page, implementando conforme a especificação, a página, os componentes, a CSS, a testing harness, ou seja... Tem um teste aqui que depois eu vou mostrar para vocês os detalhes que fazem com que uma feature grude na outra, inclusive, tá? Fez aqui next build, next test, criou o header, o hero com CTA, laranja, né? Como que isso funciona, o footer, os CTAs apontando para barra login e barra register, conforme o snapshot.

**[05:05]** Depois... Quando a gente entrar especificamente só em Harness Engineering, a gente pode ter os nossos critérios de aceitação, inclusive pedindo que aqueles screenshots fiquem salvos como referência para próximos desenvolvimentos, inclusive. Então, esse aí é um aspecto interessante para a gente. Como que eu consigo ver o que foi feito? Eu vou pedir aqui para ele. Seguinte, mate todos os processos, eu vou escrever aqui para ele subir o ambiente, né? Suba, tuba novamente, o ambiente. Então, ele está dando aqui, o Bashport NPM Rundev, e ele subiu aqui o ambiente para mim.

**[06:00]** Obviamente, eu poderia estar usando o próprio, sei lá, o cursor que ele tem no navegador, ou eu posso entrar no meu navegador e acessar e tudo mais, isso aqui não seria, na realidade, o problema. Posso chegar aqui e vamos ver como é que ficou toda essa história aqui que ele acabou criando. Então, foi isso aqui que ele criou aqui para mim. Ou seja, Videomax MBA, Private Video Library, AI Transcription, Turning every video you own into a searchable, readable archive. Então, ele criou, utilizou lá o laranjão aqui do HubSpot, criou aqui o login, criou o create account, explicou como é que funciona, upload, transcribe e summarize.

**[06:49]** Basicamente, é isso que ele criou de landing page. Eu não estou preocupado muito com o design, mas ele criou alguma coisa bem clean, que é o que eu tinha pedido lá na especificação. Se eu clicar em criar conta, o que vai acontecer? Não vai mandar para nenhum lugar. E ele não vai mandar para nenhum lugar de propósito. Simplesmente por quê? Porque nós não queríamos isso. Mas ele deixou o Jarolink preparado para a próxima feature. A mesma coisa acontece aqui para login. Então, insights e pontos importantes. Integração entre essas features. Então, a gente já fez a nossa primeira parte. O que eu vou fazer agora é, eu vou pedir para ele fazer o commit disso aqui para mim. Gerar a pull request aqui para mim, para a gente fazer o merge no branch main. Legal? Depois disso, eu quero mostrar para vocês como é que funciona logicamente essa parte onde faz uma feature sair grudando na outra.

**[07:52]** Isso aí é um ponto super, mas super importante mesmo para você conseguir entender. Beleza? Então vamos voltar aqui para o nosso editor. E agora, o que eu vou pedir para ele fazer, simplesmente, comitar, né? Então, eu vou pedir aqui para ele dar um commit. E, pessoal, não estou olhando qualidade de código nesse momento, tá? Não é nem a minha intenção, nem de longe, fazer isso aqui nesse momento, tá? E quando ele dá esse commit aqui para mim, é um comando, né? É um plugin da Anthropic que ele entende o que foi mudado e ele cria já descrição, utilizando diversos padrões aqui para mim. Então, ele criou esse commit aqui no... nesse branch, f01 landing page, e se eu quiser eu posso dar um commit, push pr, ou seja, ele vai dar um push e vai criar a pull request ali para mim. Então, vou dar um enter aqui, eu já poderia ter feito isso direto, na realidade.

**[08:51]** E agora, vamos lá, vamos ver ele criando ali a nossa pull request, que é o que a gente está querendo aqui nesse momento. Então, vamos lá. E ele gerou aqui o link da nossa pull request agora aqui para mim. Vou clicar para ele abrir o meu GitHub com a minha pull request aqui colocada, bonitinha aqui para mim. Então, o que nós temos aqui na minha pull request? Sumário, ou seja, foi adicionada uma landing page pública com todos aqueles aspectos. O testing plan colocou o npm test, o build rodou, ele fez um manual smoke test, ou seja, abrindo o browser. Ele tem o cta barra register barra login.

**[09:38]** E ele conseguiu renderizar, e o reviewer, quem vai fazer a revisão desse pull request, precisa verificar a identidade visual para ver se bate com a forma minimalista do HubSpot como tinha sido pedido no PRD. E aqui foi gerado como Cloud Code, aqui tem o commit, não tem nenhum conflito, então posso dar um merge pull request, aqui para mim, vou dar um confirm merge, vou aproveitar e já deletar o branch lá de cima, E aqui a gente terminou a nossa primeira funcionalidade, galera. Então, essa primeira funcionalidade nossa foi importante para a gente ter, na realidade, a nossa landing page que ele acabou criando. Agora, o mais importante que eu queria trazer aqui para vocês é que ele fez Tudo baseado em uma especificação e essa especificação tem uma ordem lógica até chegar no final do meu projeto.

**[10:38]** Então, esse aí é o grande ponto. Você gasta um tempo muito forte no início para que nesses momentos você consiga fazer as coisas da forma mais assertiva possível. Vai tudo funcionar de primeira? Não, não vai. Mas, obviamente, grande parte do trabalho de decisões. Uma coisa que eu gosto muito da parte de SDD é pelo fato de quando você para para especificar no nível de detalhes com entrevistas dessa forma, como é colocado, você começa a pegar muitos edge cases que a gente consegue trabalhar. Então, agora que a gente tem essa parte aqui, vou acabar esse vídeo e eu vou para a feature número 2 de autenticação.

**[11:24]** Eu não vou ficar rodando aqui na sua frente a geração da especificação dessa feature 2, porque... Se não, vai demorar um tempão. Então, enquanto ele vai rodar, eu quero trazer algumas outras explicações ali para você. Vamos nessa.

---

← [Instalando Skill para Next.js](../m03-sdd-em-um-projeto-pratico/fc09-m03-a02-instalando-skill-para-next-js.md) · [Feature de autenticação e guidance](../m03-sdd-em-um-projeto-pratico/fc09-m03-a04-feature-de-autenticacao-e-guidance.md) →
