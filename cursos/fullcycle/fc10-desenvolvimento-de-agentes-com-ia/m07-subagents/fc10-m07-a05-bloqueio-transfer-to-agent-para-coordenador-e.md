---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 5
titulo: "Bloqueio Transfer To Agent para Coordenador e Subagents"
duracao: "10:15"
status: transcrita
conteudo_id: 18260
video_id: "ad1bd02f-f34b-4170-9276-74363bcd7ae4"
temas: []
---

# Bloqueio Transfer To Agent para Coordenador e Subagents

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Autoflow e Agent Description](../m07-subagents/fc10-m07-a04-autoflow-e-agent-description.md) · [Agente Mode Chat](../m07-subagents/fc10-m07-a06-agente-mode-chat.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre controlar o comportamento de como pode ser delegado para outro agente poder assumir o controle. Nós tivemos um comportamento interessante na última aula, em que nós iniciamos com 'quero cancelar minha assinatura', do agente operador de conta passou a bola para o consultor de assinatura, teve aquela questão do tool confirmation. Depois que terminou o processamento, nós pedimos para listar as minhas faturas, ou seja, um outro subagente que vai ser especialista em fazer isso. Então, ele delegou direto para o irmão dele, que é o consultor de faturas. Ele não precisou passar pelo operador da conta.

**[00:48]** Então, assinatura delegou para o consultor de faturas. Então, nós podemos ter, como já foi falado, de um subagente... delegar o controle para outro. Ele pode até delegar para algum filho dele, que é outro subagente dele mesmo, que está cadastrado nele. Ou ele pode voltar para o coordenador, aí o coordenador processa alguma coisa e vai para o subagente, até que isso fique satisfeito e uma resposta aconteça. Mas nós podemos querer fazer um controle, mas... Restrito. Nós temos esse autoflow, às vezes o autoflow pode não ser interessante.

**[01:39]** Então, por exemplo, se nós chegarmos aqui no cancelar minha assinatura, podemos proibir que ele faça a delegação direta para irmãos dele. Então, vamos colocar aqui, disallow, transfer to peers, igual a true. Então, estou negando o padrão, isso aqui é falso. Da mesma forma, se eu quiser centralizar tudo no meu agente coordenador, coloco também no listar faturas. Vamos realizar um novo teste. Vou colocar listar minhas faturas. Já vai delegar para o subagente.

**[02:32]** Então vai listar as faturas. Mas agora eu quero cancelar minha assinatura. Veja só. Ele fez o transfer to agent para o operador da conta. E o operador da conta depois fez o transfer to agent para o consultor de assinaturas. Aí vem todo aquele processo. Então aqui nós já podemos ver esse procedimento. Aqui eu estou no operador da conta. É a primeira chamada que nós temos permissão. Ele vai mostrar os dois subagentes. Tudo ok.

**[03:34]** No transfer to agent, que é passado lá para o LLM, ele está falando que você pode usar um ou outro. Ok. Mas aí depois que tivemos o nosso resultado chegando aqui, aqui nós já estamos no cancelar, na verdade aqui eu estou no listar, na verdade o consultor de faturas, né? Nós mudamos para ele. Então veja que mudou o prompt que é passado. Eu tenho a descrição. Até mesmo agora, toda vez que é passado, a descrição é acrescentada também. Isso até nós não tínhamos frisado na última aula.

**[04:20]** Então, ele só libera o operador da conta. E aqui embaixo também só tem essa opção. Então, veja, tudo é algo abstrato. Nós estamos criando esse ciclo com base no system prompt que é passado para a LLM. E nós, como agentes, só obedecemos. Da mesma forma... Se eu passasse aqui, agora que eu quero listar as minhas faturas, ele iria mostrar somente o operador da conta de novo. Temos também o disallowTransferToParent. E ele pode ter, na verdade, ele tem uma interpretação dúbia, porque se nós entendemos que ToPears não vai listar ali os outros irmãozinhos dele para transferir, ele vai fazer a mesma coisa por parent. E, na verdade, é isso. Ele vai impedir que a gente seja transferida para o pai, mas, na verdade, ele vai obrigar a transferência para o coordenador, vou colocar root agent, no próximo turno.

**[05:52]** Vamos rodar mais uma vez. Então, eu quero listar minhas faturas, ID do cliente, e veja só. Aqui nós vemos que ele mudou para o consultor de faturas e depois voltou para o operador da conta. Aí ele coloca que, como sou operador da conta, vi que você está sendo atendido pelo especialista de faturas. Ele solicitou o seu ID para progredir e dar continuidade. Obviamente, aqui nós vamos ficar presos. Mas veja só, se colocarmos assim, quero listar minhas faturas.

**[06:45]** E meu client ID é 223. Porque como eu já passei todas as informações, aí sim ele vai conseguir fazer o que é executado. Então, o ponto dessa configuração é que em algumas situações nós podemos ficar nesse jogo de vai para o subagente, vai para o parent. Então, o usuário fica preso. Na verdade, também o two peers acaba sendo... Nesse sentido. Nós podemos até usar um modelo melhor, que o comportamento também pode melhorar um pouco. Então, usando esse modelo 3 .5, e não é o Lite, ele vai ser um pouquinho melhor, veja só.

**[07:52]** Então, listar minhas faturas, somente sem o ID, ele vai pedir o ID. Então, agora, cliente 1, 2, 3, aí sim. Então, o modelo também influencia nesse ponto. Nós podemos ter uma resposta vazia. E também, como eu já havia falado, nós temos que prestar atenção nas novas versões do ADK, porque esse comportamento aqui é o comportamento que, dependendo do modelo, ele pode ter aquela resposta invasiva, mas ele vai sendo melhorado ao longo do tempo. Então, dessa forma, veja só, nós até não fizemos a inspeção.

**[08:49]** Quando nós ditamos aqui o cliente 123, que o controle já foi passado para o consultor de faturas, exatamente aqui, veja que o operador não Aparece aqui mais. Mas o ponto é que se eu mandar um obrigado, o controle não vai mais ficar com a gente. Quando eu mandei esse obrigado, está vendo que o system prompt quer passado? Porque quando ele é acionado novamente e...

**[09:39]** Dado que aconteceu o turno da interação, nós vamos ter uma nova interação ou a gente vai acabar obrigando o coordenador a assumir novamente. Aí ele pode fazer a transferência e etc. Então, em muitas situações, a gente faz esse controle para travar o comportamento, para que ele seja mais restrito. Em algumas situações vai ser interessante. Então, com isso aqui a gente fecha. Esse comportamento básico dos subagentes.

---

← [Autoflow e Agent Description](../m07-subagents/fc10-m07-a04-autoflow-e-agent-description.md) · [Agente Mode Chat](../m07-subagents/fc10-m07-a06-agente-mode-chat.md) →
