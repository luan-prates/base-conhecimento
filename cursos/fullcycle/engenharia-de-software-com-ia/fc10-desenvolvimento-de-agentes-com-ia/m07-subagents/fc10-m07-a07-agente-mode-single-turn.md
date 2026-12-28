---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 7
titulo: "Agente Mode Single Turn"
duracao: "19:20"
status: transcrita
conteudo_id: 18262
video_id: "7ea489a3-783f-44d3-92fb-c15ea9e0c542"
temas: []
---

# Agente Mode Single Turn

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Agente Mode Chat](../m07-subagents/fc10-m07-a06-agente-mode-chat.md) · [Agenttool](../m07-subagents/fc10-m07-a08-agenttool.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver o agent mode chamado de single churn. Ele permite que o agente não tenha controle da conversa. Como nós temos o consultor de faturas, se eu ativar esse mode aqui, quem continua tendo controle é o operador da conta. Vamos fazer uma experimentação. É bom a gente brincar e ver os resultados. Esse é o momento para que nós possamos experimentar. Eu vou colocar o mode single churn nesse agente. E aqui nós não precisamos daquele bloqueio de transferência, até mesmo que agora ele sendo um single churn, mas eu vou deixar comentado de qualquer forma.

**[00:49]** Vamos fazer um novo teste? E a questão é que nós não vamos ter mais aquele transfer para esse subagente. Vai ser bem diferente. Então eu quero listar minhas faturas. Veja só, para listar, eu preciso do ID do cliente. Veja que a forma de invocar, ele conseguiu chegar no agente, mas não ocorreu o transfer to agent, ou seja, esse agente de consultor de faturas não pegou a bola para ele, a bola continua com o operador da conta, porque quando foi enviado... não ocorreu a transferência, e mesmo que ele tenha conseguido mandar essa mensagem aqui, ela volta como resultado, está vendo? Esse result que está aqui é aquele que a gente tinha falado lá nas tools, quando você não delimita que é um dicionário que está sendo retornado, ele vai acabar encapsulando isso no result. Então, na verdade, isso aqui acabou sendo retornado para o agente coordenador e ele repetiu a mensagem.

**[02:26]** Mas está aparecendo duplicado, então nós estamos num loop, exatamente porque quando o subagente é um single churn, vamos verificar o que está acontecendo aqui. Na lista de agentes que nós podemos transferir, está constando apenas o consultor de assinaturas. Então, aquele mesmo prompt que nós já tínhamos visto. Aí temos o transfer to agent, porque está relacionado com a possibilidade do consultor de assinaturas, mas o nosso agente, consultor de faturas, agora se torna uma tool em que passamos uma request do tipo string, ou seja, podemos passar uma frase, um conteúdo, vai ser processado e retornado.

**[03:24]** para o agente coordenador. Então, veja que interessante. Colocando aqui mais uma vez, no próximo, veja que foi ativado o System Prompt do agente, tem a tool de listar faturas, ele está recebendo todo o contexto, só que com uma abordagem diferente. Então, a ideia aqui é que eu execute e retorne um valor para o coordenador. Mas o single churn tem a ideia de ser esse turno único. Eu retorno já um resultado sem interferência do usuário. Então, se eu precisar perguntar qualquer informação para ele, não é o modo ideal. Se eu tiver tool confirmation, também não vai caber, porque eu perco esse controle, justamente porque eu não tenho...

**[04:28]** uma transferência, e na estrutura do ADK, quando, por exemplo, nós temos essa confirmação, nós vamos ter um registro no meio da sessão que garante que eu pare ali, eu posso continuar de onde eu parei, colocando aquela mensagem do yes. Então aqui é como se nós estivéssemos invocando uma função retornoValor e pronto, apesar dela receber todo o contexto, que nós vimos aqui que ela está recebendo o... Listar faturas, né? Se tivesse outras coisas, ela receberia todo o histórico. Então, é importante cometer esses erros, porque uma definição errada pode fazer o usuário ficar preso.

**[05:16]** Ele manda mensagens para a gente e nunca acontece nada, não sai do lugar. Isso é muito comum. Não somente aqui com a escolha de um modo errado, mas também, às vezes, se você não trava a transferência, voltando à questão lá... de bloquear a transferência para os irmãos ou para o pai. Pode acontecer, dependendo do modelo que você tem, que o usuário fica preso em um looping e não vai para lado nenhum. Então, esses controles servem para colocar a rédea no cavalo, fazendo uma analogia. Então, está clara essa questão do Seagull Churn, que é transformar o agente em uma tool. Executa, retorna o resultado. Eu nem vou mostrar o agente apenas com isso.

**[06:01]** Nós já entendemos o contexto, já sabemos criar subagente. É totalmente desnecessário. Mas nós vamos encaixar esse single churn adicionando um pouco mais de complexidade porque nós vamos alinhar a fome com a vontade de comer. Nós adicionamos esse contexto e circulamos com muito mais conhecimento. Agora nós vamos ter um controle mais específico. Não deixando apenas que o out of flow determine as coisas. Então vamos supor que na hora de listar as faturas possa acontecer, é muito comum, acontece um erro com o banco de dados ou a sua tool faz um HTTP e pode acontecer um erro. É recomendado que você evite fazer um, no caso aqui do Python, fazer um raise da exceção, um lançarelo.

**[06:55]** Faça um try, except, capture o erro e no except, transforme ele num dicionário que determina um pouco do erro e faça também um log que é importante para que você tenha rastreabilidade disso. Então, dessa forma aqui, nós podemos ter esse tipo de erro. Agora, pensando que o subagente de consultor de faturas vai ter esse erro, não deveria ser ele o responsável por retornar isso para o usuário. Nós poderíamos delegar... isso para o agente coordenador. Então, eu adicionei aqui uma regra.

**[07:42]** Quando um subagente, quando algum subagente retornar um erro do sistema, Use o subagente AcmeStatus. Então, agora temos um subagente para verificar o status do sistema. Nós poderíamos ter um endereço que a gente... Normalmente, Esses status apontam alguma coisa para verificar se está funcionando ou não. Então, tem a descrição dele. E o System Prompt que não tem muita coisa, é apenas um agente de status. E aí nós vamos ter uma tool que vai fazer um comportamento aleatório, poderia ser até determinado. Mas ele vai retornar um status, Está operacional, manutenção intermitente, uma mensagem específica.

**[08:30]** Portanto, se algum subagente ou de assinaturas ou de faturas retornar um erro desse sistema, nós vamos verificar se está operacional ou não. Então, se está intermitente, vai informar o usuário que está indisponível, que ele tente mais tarde. Caso os serviços estejam operacionais, informe o usuário de um erro do sistema e que ele deve tentar mais tarde. O que são erros do sistema? Seria importante usar as nossas capacidades de criar prompts, tudo que nós já aprendemos no MBA, para... Que ele pode confundir. Então, erros de sistema são bugs, erros de comunicação com sistemas externos, bancos de dados, IP de terceiros e tudo mais.

**[09:18]** Mas não informe esses detalhes ao usuário. Posso informar um erro de SQL e coloco o SQL lá para o usuário. Enfim, o risco não é só com a gente. A gente já fazia antes de existir inteligência artificial. Então, isso aqui vai ser interessante, porque se acontecer um erro... O operador de conta agora é responsável por retornar o resultado. Então, vamos rodar novamente o nosso exemplo. E agora eu vou pedir para listar minhas faturas. Vou transferir para o consultor de faturas. Cliente 1, 2, 3. Acionou o ato e retornou um erro de conexão com o banco de dados.

**[10:09]** Não era para ter acontecido isso, mas porque... O transfer to agent mandou o controle para o consultor de faturas. Então, não voltou para o operador da conta. Então, vê o que é necessário fazer aqui. Nós precisamos chegar no consultor de faturas. E agora ele não vai responder direto, mas nós vamos mudar. Quando terminar, nós vamos adicionar aqui uma instrução. Quando terminar, Faça um... Transfer to agent para o operador da conta. Posso continuar a conversa com o usuário. Eu precisaria colocar exatamente dessa forma, não preciso colocar transfer, poderia colocar delega a conversa para o operador da conta.

**[11:04]** Existem várias formas de colocar isso. Ele vai interpretar e vai conseguir entender o que nós estamos dizendo. Mas cuidado aqui com os bloqueios de transferência para peers e para parent, isso é o que eu vou tirar. Ele precisa... ter liberdade para fazer essa transferência. Na verdade, nós até poderíamos colocar para bloquear que ele faça transferência para outros irmãos. É porque sempre que ele acabar, ele vai ter que ir para o operador dar conta mesmo. Então, você está vendo como que cabe uma configuração para ter essa rédea e ter uma segurança do comportamento? Ótimo. Então, vamos...

**[11:52]** Vou dar mais uma vez. Então, list minhas faturas. Está aqui os três subagentes. Então, ele chegou no consultor de faturas pedindo o ID do cliente. Então, agora vai consultar, atua. E aí, está aqui. Não sei por que ele não avançou. Ele continuou aqui no evento passado. Então, o tanto de coisas que aconteceram aqui. Ele foi lá, executou a ferramenta, temos aqui a resposta.

**[12:42]** Como ele terminou, vai fazer a transferência para o operador da conta. Transferiu. E aí nós vamos ter o aviso de performance, porque antes nós tínhamos o system prompt, que estava alinhado com o consultor de faturas. Agora ele volta para o operador da conta. Então aquele aviso que ele perde o cache. Ok. Então, aqui nós temos a transferência para o Acme Status. E aqui que está o erro, porque como é uma operação que vai executar e vamos ter a resposta, mora o problema porque dependendo do que for para esse agente, ele pode começar a interagir com o usuário e nós não queremos essa interação.

**[13:35]** Então, é aí que entra justamente, por todas as questões, o modo single churn. Então, vê como isso muda tudo? Então, agora, vamos listar minhas faturas, o ID do cliente, e agora vemos que não tem mais essa transferência do controle.

**[14:22]** Nós já tínhamos visto o obter status, na verdade, o Acme Status, como subagente, vai ser chamado como Matu, como nós já havíamos visto. Então, aqui, ele transferiu o controle de volta para o operador da conta. Aí agora vem o agente e executa a ferramenta dele e depois, no momento, está apresentando problemas de intermitência. Então, lamento informar que os serviços estão temporariamente indisponíveis devido a uma intermitência. Poderíamos formatar essa mensagem e fazer quaisquer outras coisas. Então, aqui, nesse ponto, que é onde o operador da conta já tem o controle, o system prompt que antes estava focado no consultor de faturas mudou, por isso que tem um aviso de performance.

**[15:20]** Ele vai falar, olha, antes eu tinha um prompt desse, agora mudou, então perdi o cache. Aí ele vai falar que é o operador da conta. Temos os dois subagentes que ele pode fazer a transferência se ele quiser, Então temos a tool de transfer agent. E o Acme Status. E aí que é interessante, porque até antes, quando o Acme Status estava com o modo chat, ele apareceu aqui embaixo. Então, nós colocamos uma restrição aqui em cima, que, olhando por um ponto contraditório, na verdade, entra em contradição com o que está aqui.

**[16:08]** Nós estamos falando que, se houver um agente melhor para ele redirecionar... isso vai em confronto com o que nós colocamos aqui em cima. Mas essa instrução vai prevalecer. Nós colocamos algo específico, então ela tende a prevalecer sobre aquela instrução genérica. Mas, obviamente, se eu tiver um agente que é muito ruim para fazer inferência, ainda assim, nós podemos ter um comportamento... Então, por isso que é importante você fazer os testes e ver se está trabalhando com o modelo que você quer utilizar. Então, dessa forma, nós conseguimos usar o Single Churn.

**[16:57]** Eu posso ter uma mistura desses modos de agente. Então, nós temos aqui dois que são chat e esse aqui que é Single Churn, como uma tool. Ele recebe histórico, mas não detém controle, e não vai acabar tendo uma resposta direta para o usuário. A ideia não é essa, que é justamente essa do status do sistema da Acme. E voltando para o nosso exemplo, eu quero lembrar sobre o que é passado para esse agente Single Churn. Temos o parâmetro request, e quem delimitou essa mensagem, que o serviço de listagem de faturas está operacional, então veja que o serviço de status poderia ver algo específico, é o próprio...

**[17:49]** A própria LLM que inventou isso aqui, essa frase, criou essa frase, para o agente poder fazer essa invocação. Então, nós temos um texto que, a princípio, não é determinístico, ele pode dizer a mesma coisa de forma diferente. Então, a gente recebe lá e vai fazer a sua interpretação e vai passar a bola. Nós podemos até ver aqui na resposta, quando foi passado tudo isso com o erro, temos todo o histórico que foi passado, teve o transfer que aconteceu, mas teve aqui o erro. Então, ele não perguntou nada de banco de dados.

**[18:50]** Então, a gente que determinou, olha, o serviço de faturas está operacional, dado o system prompt, dado o histórico das mensagens, ele identificou que isso aqui seria necessário. Poderíamos ter mais controle também, como que ele vai mandar essa mensagem e tudo mais, mas é um request, ele pode mandar aqui um JSON, pode mandar um texto, pode mandar qualquer tipo de conteúdo que ele julgar necessário. Então, isso aí é o nosso Single Churn funcionando. Agora com um pouco mais de complexidade.

---

← [Agente Mode Chat](../m07-subagents/fc10-m07-a06-agente-mode-chat.md) · [Agenttool](../m07-subagents/fc10-m07-a08-agenttool.md) →
