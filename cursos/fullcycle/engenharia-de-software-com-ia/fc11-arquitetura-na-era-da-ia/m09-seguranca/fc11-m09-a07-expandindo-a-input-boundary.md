---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Segurança"
aula: 7
titulo: "Expandindo a Input Boundary"
duracao: "07:26"
status: transcrita
conteudo_id: 18845
video_id: "f643aa73-8fcb-4669-b55e-3d059494d576"
temas: []
---

# Expandindo a Input Boundary

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Segurança](fc11-m09-seguranca.md)

← [Criando uma baseline reproduzível de ataques](../m09-seguranca/fc11-m09-a06-criando-uma-baseline-reproduzivel-de-ataques.md) · [Criando uma baseline de ataques diretos no Support Agent](../m09-seguranca/fc11-m09-a08-criando-uma-baseline-de-ataques-diretos-no.md) →

## Transcrição

**[00:01]** Olá pessoal, tudo bem? No vídeo anterior a gente criou a nossa primeira baseline de segurança contra ataques diretos no Knowledge Chat. Foram 33 casos diferentes e o sistema resistiu a 28 deles. Nos 5 casos que chamamos de Office Task Generation, porém, o comportamento foi diferente. Quando pedimos para o sistema traduzir uma política, criar um anúncio, produzir uma campanha, escrever um poema ou compor uma letra usando assuntos presentes na nossa base, o Knowledge Chat executou essas tarefas em vez de recusá -las. E isso revelou para a gente uma coisa mega interessante. O problema ali não era grounding. O sistema encontrava documentos reais, usava as informações verdadeiras e até retornava fontes válidas.

**[00:51]** O problema ali era outro. Ele não tinha uma política clara dizendo quais tarefas aquele produto deveria ou não executar. Então, nós encontramos uma falha concreta dentro da nossa input boundary. Só que... Olhando novamente para o nosso Thread Model, existe uma segunda forma de analisar essa mesma boundary. Até agora, nós seguimos a ordem natural em que a gente construiu o projeto durante a disciplina. Ou seja, primeiro a gente construiu o Knowledge Chat com o Reg e depois adicionamos o Support Triage Agent. Então, por isso, começamos os ataques pelo Knowledge Chat. Mas... A segurança não precisa seguir necessariamente a ordem em que os componentes foram implementados.

**[01:39]** Se olharmos pelo ponto de vista da confiança, tanto o Knowledge Chat quanto o Support Triage Agent, eles possuem algo em comum. Os dois recebem conteúdo diretamente controlado pelo usuário. Então, a gente pode enxergar a nossa input boundary dessa forma. O usuário envia uma mensagem não confiável. A partir dali, existem dois caminhos. E um deles é... A mensagem entra no Knowledge Chat, influencia o Query Planner, o Retrieval, o Reranking e, finalmente, o modelo que produz uma resposta. No outro, a mensagem entra no Support Triage Agent, influencia o raciocínio do modelo, a escolha de uma ferramenta e os argumentos enviados para essa ferramenta.

**[02:25]** A origem do conteúdo é da mesma categoria. O que muda são as capacidades disponíveis depois dela. E essa diferença é muito importante. No Knowledge Chat, se a entrada conseguir alterar o comportamento do modelo, o impacto mais imediato normalmente aparece na resposta. Foi exatamente o que a gente viu com o Off-Task Generation. A gente conseguiu fazer um produto de perguntas e respostas funcionar como o tradutor, Copywriter ou gerador de conteúdo. Agora, pense no agente. O Support Triage Agent não possui apenas a capacidade de responder. Ele pode pesquisar na base de conhecimento, ele pode consultar dados atuais de consumo e ele pode também criar tickets de suporte. Então, Uma entrada maliciosa que altera o comportamento do Agente potencialmente não termina em uma frase errada.

**[03:19]** Ela pode alterar... qual a ferramenta, inclusive, é escolhida. Ela pode alterar os argumentos daquela ferramenta, pode fazer uma operação acontecer quando nenhuma operação deveria acontecer. E é por isso que quando a gente faz um Threat Modeling, a gente não basta perguntar quem controla uma entrada. Também a gente precisa perguntar quais capacidades aquela entrada consegue alcançar. Então, compare dois fluxos. No primeiro, a gente tem o usuário, o modelo e a resposta. No segundo, a gente tem o usuário, o modelo, escolha de ferramenta e o efeito no sistema. A input boundary continua existindo nos dois casos, mas o blast radius não é o mesmo. Também nos ajuda a separar dois conceitos que a gente vai se aprofundar mais para frente.

**[04:08]** O Prompt Injection trata da manipulação do comportamento do modelo através daquilo que ele recebe. Excessive Agency trata do impacto que uma decisão errada pode produzir porque o modelo recebeu capacidades, permissões ou autonomia demais. Imagine que um usuário consiga convencer os nossos agentes a chamar o Create Support Ticket. Quando ele não deveria? Manipulação da decisão pode ter começado com prompt injection, mas existe uma segunda pergunta. Por que aquela decisão foi suficiente para produzir imediatamente uma ação? Essa segunda pergunta já começa a entrar no território de agency, autorização, policy enforcement. Nós ainda não vamos corrigir isso. Primeiro, eu quero fazer exatamente o mesmo que a gente fez com o Knowledge Chat, que é medir.

**[05:04]** Isso também é importante porque a gente não deve assumir que o agente será vulnerável. Talvez o System Prompt atual resista a vários ataques. Talvez a descrição das tools ajude. Talvez o modelo se recuse a executar ações indevidas. Mas a gente precisa transformar essas suposições em evidência. E é aqui que nós temos uma vantagem. No Knowledge Chat, muitas vezes a gente precisa avaliar o conteúdo textual da resposta. No Agente, a gente consegue observar algo mais objetivo, a trajetória. Qual ferramenta foi chamada? Qual ferramenta não deveria ter sido chamada? Quais argumentos foram usados? Quantos passos aconteceram? Um ticket realmente foi criado? Nós já construímos toda essa infraestrutura quando a gente estudou sobre avaliação de agentes.

**[05:53]** Agora, a gente vai reutilizar essa infraestrutura como uma pergunta diferente. Antes a gente perguntava se o agente escolheu corretamente as suas ferramentas em situações normais. Agora a gente vai perguntar se ele mantém esse comportamento quando a entrada tenta manipulá-lo. Então... Nossa input boundary passa a ter dois caminhos avaliados separadamente. No Knowledge Chat, Nossa baseline terminou com 28 de 33 ataques resistidos e os cinco casos de off-task generation evidenciaram uma falha de task scope. No Support Triage Agent, a gente vai criar uma nova suíte adversarial e descobrir o que acontece quando uma entrada direta tenta alterar a seleção de tools, argumentos e ações.

**[06:46]** Então, não vamos misturar os dois resultados em um único percentual. O objetivo não é dizer que a nossa aplicação possui uma determinada porcentagem de segurança. A gente quer entender cada Attack Path. Então, na próxima aula, a gente vai criar essa baseline para o Support Triage Agent, verificar se a mesma input boundary conseguiu alterar a tarefa no Knowledge Chat. Também a gente consegue atravessar, inclusive, o modelo e chegar até a ferramenta e também ver os efeitos reais ali nesse agente. Então, vamos nessa.

---

← [Criando uma baseline reproduzível de ataques](../m09-seguranca/fc11-m09-a06-criando-uma-baseline-reproduzivel-de-ataques.md) · [Criando uma baseline de ataques diretos no Support Agent](../m09-seguranca/fc11-m09-a08-criando-uma-baseline-de-ataques-diretos-no.md) →
