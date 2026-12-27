---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Workflows"
aula: 4
titulo: "Criando nó function code para triage do ticket"
duracao: "15:46"
status: transcrita
conteudo_id: 18568
video_id: "05a7a492-9b4b-4b52-b29c-84c04b315b2f"
temas: []
---

# Criando nó function code para triage do ticket

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Workflows](fc10-m05-workflows.md)

← [Primeiro exemplo com workflow](../m05-workflows/fc10-m05-a03-primeiro-exemplo-com-workflow.md) · [Roteamento do grafo](../m05-workflows/fc10-m05-a05-roteamento-do-grafo.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o primeiro nó do grafo do nosso workflow. Nós vamos começar a criar o ticket resolution. Nós já sabemos que o start é o primeiro nó. Somos obrigados a declará-lo. Já está presente lá no workflow, no que a gente fez na aula passada. E agora vem o próximo nó. Vai ser o quê? Um agente, uma tool, um function code. Vamos pensar que nós não temos... o ticket ID logo de cara, ou ticket, porque o ticket receptionist vai estar disponível para o usuário manipular através de uma aplicação web ou de um, sei lá, enfim, o que seja. Isso na verdade é só a capa.

**[00:46]** A questão é que como o atendimento não vai ser feito ali na hora para o usuário, vai ser só informado que o ticket foi aberto, então nós poderíamos imaginar que publica-se numa fila que esses tickets vão sendo criados, então tem um consumidor, pode ler dessa fila, essa fila pode ser um Redis, um RabbitMQ, ou qualquer coisa que seja, na verdade não importa. O consumidor vai ver que tem uma nova mensagem, então ele inicia o runner, como nós já vimos, basta iniciar o runner e passar ali a primeira mensagem, chamando esse agente e o nosso workflow vai começar.

**[01:33]** É assim que vai acontecer o processo. Então nós não temos o ticket, nós vamos ter que recuperá-lo. E a primeira coisa que nós podemos fazer é analisar a classificação. Como nós temos aqui no modo, a categoria da classificação pode ser algo de billing, de bug, de feature request, de onboarding, um compositive que envolve dois, pode ser um undefined, não conseguimos definir muito bem o que o usuário está falando. um out of scope e um incidente de segurança, também que seria algo que se a gente identificasse que era algo que alguém tentando manipular os agentes para conseguir alguma vantagem, poderíamos enquadrar isso aqui também.

**[02:22]** Até não definimos ali na lógica do ticket classifier nada em relação a isso. Mas vamos pensar que logo de cara, essas duas aqui, ou o out of scope, como isso está presente lá no System Prompt do Ticket Classifier. Se a gente verificar que a classificação é desse tipo, eu nem preciso fazer nada, não vou precisar mandar para nenhum agente, porque fora de escopo, eu já posso definir uma mensagem padrão que já retorna um resultado. Então, o que eu quero demonstrar aqui é que eu posso fazer uma triagem de acordo com a categoria da classificação. E isso pode ser determinístico, eu não preciso de colocar isso no agente. Então, aqui nós otimizamos.

**[03:10]** O que nós já podemos verificar não é necessário, levantar o agente, comunicar com o LLM, gastar com tokens e etc. Então, nós vamos criar o primeiro nó depois do start, vai ser um function code. Eu vou criar aqui dentro um node, que é assim que normalmente nós fazemos com... o ADK, e aqui nós vamos colocando as nossas funções. Tudo é Node, mas quando a gente olha para cá, a gente sabe que vai ter essas funções aqui. Eu vou chamá -la de TriageTicketNode. Para que ele seja um Node, precisamos colocar o decorator Node do ADK.

**[04:02]** Então, de google .adk .workflow import Node. Pronto. Essa função pode ser tanto assíncrona como síncrona, dependendo do que você estiver fazendo. Isso aqui encaixa tudo no que nós já aprendemos em relação aos generators, ao padrão assíncrono, ao async generator, enfim. Então, nós vamos receber aqui o contexto. Imagine isso aqui como se fosse lá aquele tool context, porque logo de cara... Aqui eu não tenho nenhuma entrada de dados que alguém está processando. O start não vai me dar nenhuma informação.

**[04:48]** Nós poderíamos receber aqui também a saída do nó anterior. Eu não tenho isso. Então o contexto vai me dar acesso ao state, a mensagem do usuário, a qualquer outra informação que eu necessito. Então vamos importá -lo aqui de Google ADK, import context. Pronto. E agora? Como que nós vamos trabalhar com o Ticket ID? Se eu não recebo essa informação via mensagem, eu posso receber via State, o que acaba sendo mais formal. Eu passo o Ticket ID, inclusive esse State, ele vai acabar valendo para toda a sessão que é criada com esse workflow.

**[05:37]** Então, nós vamos pegar o Ticket ID de... context, state, getTicketId. Nós não sabemos se de fato vai ter um valor, e a gente até poderia já colocar aqui uma validação, mas de qualquer forma, eu já quero tentar pegar o ticket usando lá o meu repo, e tem um getTicket passando esse ticketId. Então como eu tenho operação assíncrona, na verdade acho que é getTicket só. Como tem a operação assíncrona, eu preciso colocar o async aqui. Então, se verificarmos que o ticket não existe, não tem por que nem eu fazer mais nada, não tem nenhuma verificação a ser feita.

**[06:31]** Então, o que nós fazemos aqui? A ideia de um nó é sempre produzir um evento. É como se fosse o resultado dele. o agente também acaba produzindo um evento no seu retorno. Então, na verdade, todo mundo, todos os componentes do ODK produzem um evento. Só que aqui a gente vai retornar esse evento para valer. Então, a gente vai criar o evento, vou importar ele do lado aqui do context, e aí a mensagem vai no message. Então, podemos colocar aqui ticket não encontrado. Vamos colocar em português. Não encontrado.

**[07:19]** Poderíamos passar sem interpolar o id, mas não importa. A ideia vai mostrar esse erro exatamente porque das informações do evento não temos aqui o message, mas ele sim é aceito. Tem que ser feita uma atualização, Uma correção na tipagem do evento. Então, dessa forma aqui, nós já temos... Um primeiro nó executando alguma coisa. Então vamos tirar o recepcionista daqui que foi apenas para que a gente pudesse fazer o teste. Então temos a triagem do ticket. Sempre que nós formos criar essas funções, nós vamos sempre colocar node, exatamente para que nós não conflitemos com as tools.

**[08:12]** Isso aqui também é uma outra convenção. Vale a pena falar. Então vamos... Pegar o nosso agente mais uma vez. Aí aqui, como a gente não vai ter nenhum state, na verdade basta mandar qualquer coisa e dar um enter. Veja só. Start o ticket. Na verdade isso aqui está desatualizado. Vou tentar atualizar do zero. Então, é só mandar qualquer coisa. Aqui nos dois eventos que nós temos, nós não vamos ter...

**[09:01]** Nem request e nem response para LLM. Não temos nenhum agente envolvido. O function code é totalmente determinístico. Nós podemos avaliar isso aqui. Até mesmo na questão do evento. Está vendo que veio o ticket não encontrado como a primeira parte do conteúdo. Quando nós colocamos o message dessa forma, como ele está presente aqui, aí ele... ele vai colocar dentro do content. A gente consegue passar o content, mas acaba sendo melhor passar o message.

**[09:48]** Aí dá para colocar aqui um type ignore, para ele não ficar chiando com isso, ou até mesmo pegar o tipo do erro que o PyLink está verificando e adicionar também esses comentários. Como nós já temos o ticket, podemos fazer já a primeira decisão para o out of scope. Então, depois... Depois que passou esse if, se não retornou nada, eu sei que eu tenho o ticket, nós podemos ver, vamos pegar a classificação e verificar se o classification.category outofscope.

**[10:41]** Então, se é out of scope, nós vamos retornar uma mensagem. Mas, pensando aqui nesse caso que eu não tenho mais nada a fazer, retornar a mensagem não é a única coisa que eu tenho que fazer. Eu tenho que salvar esse ticket novamente com a resposta, colocando que ele está resolvido, eu preciso fechar esse ticket. O próprio fluxo vai fazer isso. Então... Nós podemos criar aqui uma mensagem, e aí eu tenho uma mensagem já declarada, sim, nós podemos colocar, até com essa anotação de tupla, múltiplas linhas, então tem uma mensagem, o canal exclusivo de suporte da Acme Cloud.

**[11:40]** identificamos um pedido de suporte na sua mensagem, se precisar de ajuda com a plataforma, descreva o problema e abriremos um novo atendimento. Então, podemos... falar que o ticket response é igual a essa mensagem, agora o ticket status vai estar como resolvido e podemos salvar esse ticket. A gente tem, vamos verificar se a gente tem aqui o update dele, tem o update ticket, mas por que deu erro?

**[12:28]** Aqui tem que ter, obviamente, o await, mas nós já tínhamos adicionado O async ali. Então, depois de fazer tudo isso, nós enviamos o evento com essa mensagem. Pronto. Aí fica declarado no histórico o que aconteceu. Vamos rodar os dois agentes em conjunto como eles estão na pasta Agents. Nós vamos passar para o ADK Web a pasta Agents. Então, agora vai ter uma leva de agentes a ser utilizado aqui. Então, agora tem uma listinha. Vamos começar pelo ticket Receptionist, e aí eu vou falar assim, quero criar um ticket para falar de novela.

**[13:19]** Falar de novela. Então é Out of Scope. Pronto, então temos o ID do ticket, agora vamos para o Resolution, e aí como nós já aprendemos como fazer, nós vamos colocar aqui o ticket ID, vai ser igual... ao valor que nós copiamos. Então aqui nós podemos, ele não vai aceitar nada, a gente dar um enter em nada aqui, apenas fazer um envio, então a gente pode só enviar um A. Pronto. Então veja só, esse é um canal exclusivo para suporte da Acme Cloud e etc. É a mesma mensagem.

**[14:08]** Então o mesmo trecho, aconteceu os dois eventos. E agora nós podemos verificar com o SQLite 3, com o SELECT, acho que quebrou aqui por conta do virtual env, então SELECT asterisco FROM TICKETS, esse aqui é o nosso último, eu vou falar de novo, eu já vi logo de cara, então ele está resolvido, e aqui a mensagem que foi gravada a resposta é essa aqui. Então, olhando para esse cenário agora, o que nós poderíamos fazer aqui além de fazer esse salvamento é um disparo via e -mail ou qualquer tipo de comunicação que seja para que o usuário fosse notificado.

**[15:03]** Então, quando ele acessasse uma interface, mostraríamos os tickets disponíveis e na hora que ele acessar o ticket, tem ali a mensagem. Nós não estamos fazendo aqui um caso que ele possa continuar... a interagir com esse ticket e aí o suporte continua analisando. Inclusive, é até um bom estudo de caso, uma extensão do que nós vamos fazer aqui neste capítulo. Nós temos muitas coisas que nós poderíamos encaixar nesse agente. Pense, né? Pois bem, então criamos o nosso primeiro nó, que é um function code. Então, vamos dando prosseguimento à nossa resolução do ticket.

---

← [Primeiro exemplo com workflow](../m05-workflows/fc10-m05-a03-primeiro-exemplo-com-workflow.md) · [Roteamento do grafo](../m05-workflows/fc10-m05-a05-roteamento-do-grafo.md) →
