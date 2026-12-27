---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 8
titulo: "ADK Hooks"
duracao: "14:06"
status: transcrita
conteudo_id: 18563
video_id: "79f98129-3faa-44a4-8f4d-9158cfbc3476"
temas: []
---

# ADK Hooks

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Tratamento de erros e logging](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a07-tratamento-de-erros-e-logging.md) · [ADK Plugins](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a09-adk-plugins.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre os hooks do ADK. Uma vez que um ciclo é iniciado, vários hooks são disparados, que vão ser chamados de algo que aconteceu no meio desse processo. Essa imagem que está aqui ilustra muito bem essa ideia dos hooks. Quando o usuário manda uma mensagem, temos o onUserMessage. Então, nós podemos adicionar um callback, no meio do agente para capturar essa mensagem, fazer um log dela ou fazer qualquer modificação. Quando o runner começa a executar, tem o before run, antes dele executar, podemos fazer alguma coisa.

**[00:47]** Aí, quando o agente é acionado, tem o before agent. E por aí vai. Então veja que tem o agente, o model e a tool. Então temos o before e after para cada um. E aí entra, até no caso da tool aqui, o onToolError, que acaba sendo também esse hook. Mas tudo isso acaba desencadeando em eventos. Toda vez que o agente processa, o model processa, a tool também processa, nós temos os eventos. E aí tem um dos hooks mais importantes, na verdade ele concentra tudo, que é o onEvent. Nós conseguimos capturar aquele evento. Podemos até mudar o evento que vai ser produzido, desencadear um comportamento diferente.

**[01:36]** Conseguimos transformar essa execução que está acontecendo. Então, nós podemos manipular esses hooks para fazer o log, preparação da tarefa, enfim, uma série de configurações. Nós vamos fazer um exemplo com o Ticket Receptionist em que o agente não vai conseguir responder. Ele vai dar um erro que nós chamamos de response mal-formed, ou vai responder vazio, na verdade vai responder como uma string vazia, não temos nenhum tipo de conteúdo. E nós vamos usar os hooks para que nós possamos contornar esse comportamento, aprendendo como eles funcionam. Eu mudei o modelo para o Gemini 2.5 Flash, porque aí vai ficar mais fácil da gente tentar simular esse comportamento.

**[02:24]** Então vamos colocar aqui, quero criar... um ticket. Como é aleatório, pode ser que ele não aconteça de primeira. A mensagem é estouro. Aqui nós estamos trabalhando, obviamente, com más práticas, porque a gente teria que pedir detalhes desse ticket para o usuário. Criou. Então, quero criar outro ticket. Erro 500. Pronto. Aconteceu um dos comportamentos. Veja que... Foi feita a classificação e tivemos uma resposta vazia. Veja só, o conteúdo da LLM não tem nada. Tem um stop e não veio nada. Não tem erro, nós podemos até olhar aqui os logs, não tem nada.

**[03:30]** É alguma coisa que nós fizemos de errado? Não, é o comportamento do modelo. Com todo o conteúdo que foi enviado para ele, nós podemos pegar aqui a request, já tem o system prompt. Aí, tem as tools, inclusive o registrar ticket está lá. Nós já estamos aqui na parte 13, que foi a classificação. Ela é Enviada ali para o modelo e não teve nada. Então, pode acontecer um mal formed ou length. O mal formed é um erro que acontece. Do modelo não conseguir gerar a resposta.

**[04:15]** É um tipo de resposta vazia, mas acaba mostrando um erro aqui. Nós conseguimos capturar esse erro. Ou uma resposta vazia, que é um erro silencioso. E dessa forma, imagina que o usuário recebe isso, ele vai ficar totalmente perdido. Ele teria que interagir, continuar e tentar novamente. Então, nós podemos corrigir esse comportamento através de hooks. Então... Eu adicionei três callbacks, nós vamos utilizar o before model callback, o after model callback e o after agent. Então, pegando aquela imagem, veja, o before model, ou seja, antes do model executar, o after model, depois do model executar e o after agent.

**[05:04]** Então, esse aqui vai executar primeiro, antes de ir lá para o model. Depois do model, é o segundo, e aí vem para o agent, aí vem o after agent. Nós conseguimos capturar, então, um, dois e três. Qual vai ser a ideia por trás disso? No before model, usamos um captureRequestCallback, nós vamos capturar a request. Nessa variável de requests pendentes, é um dicionário, chave valor, que nós vamos armazenar essas requests, que são enviadas para o LLM. Então, nesse callback, nós recebemos o contexto do callback e qual é a request que está sendo feita. Isso aqui é legal, porque nós conseguimos interferir nessa request, mudar ela, fazer uma série de transformações.

**[05:56]** Então, eu pego esse dicionário com o ID da invocação daquele turno, guardo o LLM request que nós vamos usar mais tarde. Então, é somente isso. Veja que eu posso retornar um LLM response fazendo com que eu já determine uma resposta como se fosse a LLM que determinou. Então, isso aqui é legal porque, às vezes, dependendo do que estiver acontecendo no seu agente, você nem deixa ir lá para a LLM. Você já faz um LLM response e coloca aqui a sua resposta. Isso aqui é muito utilizado. Ok. Então, o primeiro comportamento. Então, o próximo é o after model. Então, tem o retry malformed callback. Nós vamos receber mais uma vez o callback context e aí o llm response, que é a resposta do que foi executado lá na LLM.

**[06:48]** Então, a primeira coisa é verificar se eu tenho as condições para fazer o retry. Capturo o llm request lá da minha variável, uso o pop em vez do get, porque ele já pega tirando do dicionário, porque senão a gente fica armazenando isso infinitamente e vai usando cada vez mais memória. No software. Então, eu passo o ID da invocação que é aqui. Caso não tenha nada, vai ser nome. Ok. Tenta identificar qual é o código do erro. Então, do llmResponseErrorCode, nós vamos tentar pegar o atributo name. Está vendo esse getAttribute? É uma função do próprio Python que você tenta pegar uma propriedade de um objeto.

**[07:36]** Caso não tenhamos nada, Ele vai pegar o próprio error code. Então, nós vamos ver se o code não está Presente nos erros que nós possamos retentar com o LLM. Isso aqui é uma variável que eu deixei aqui em cima. Então, é retornado um malformed response. Então, se esse erro não está presente, eu poderia colocar outros também. Se não está presente aqui, se não é uma resposta vazia, e para isso eu tenho um helper, veja só. Eu passo o LLM response para esse helper. Se for uma resposta parcial, se eu estiver trabalhando com streaming, então não é vazio. Se tiver error code, também não é vazio. Aí nós vamos pegar, então, o conteúdo e as partes.

**[08:24]** Então, para cada parte, nós olhamos se tem texto, se tem o function call que nós já vimos, se tem function response, se tem line data, se há algum código executável, enfim. Algumas verificações que tem lá. Aqui, na verdade, para esse agente nem precisava disso tudo. Apenas o texto ou esses três aqui já seriam o suficiente. O resto não vai ser utilizado. Mas aqui nós já abrangemos mais essa função para ser utilizada em agentes mais complexos. Então, se passou tudo isso e ele não retornou falso, então é vazio. Ok. Ou também se eu não conseguir pegar a LLM request. Então eu gero uma cópia dessa request com esse model copy, fazendo deep true, então ele vai copiar propriedades alinhadas.

**[09:18]** E na parte de conteúdo da request, que é esse conteúdo que vai, eu pego o conteúdo que foi enviado, como eu fiz a cópia, ou se não tiver conteúdo nenhum, fazemos esse else da listagem vazia e acrescentamos um nut, que é o empurrãozinho. que é um conteúdo de texto, que é justamente para forçar a barra com a LLM. Olha, sua resposta não teve conteúdo. Por favor, tente novamente e forneça uma resposta clara. Um incentivo para que ele faça isso. Então, nós grudamos isso como uma mensagem. Porque não adianta nada a gente tentar, ficar tentando novamente. A LLM vai retornar, tem uma chance muito grande dela retornar o mesmo resultado. Ok.

**[10:10]** Então, nós vamos pegar... o modelo de LLM do contexto de invocação, porque se a gente pega o agente, esse canonical model, a gente vai pegar o Gemini 2.5 Flash, que nós vamos fazer a chamada direta. E aí eu tenho a parte de retries, que coloquei aqui um max de 5, enfim, você pode definir qual número que você quiser. Então vai de 1 até 5. Aí vai mostrar um logger. Dessa resposta e das retentativas. Então, nós tentamos fazer o LLM generateContentAsync. Então, aqui nós estamos fazendo a chamada direta, desabilitando o modo stream, para pegar a resposta de uma vez. Então, uma vez que nós tenhamos a resposta, se a resposta não for none, se não for vazia, senão ele vai retentando, a ideia é justamente essa. Então, depois que nós fizemos tudo isso aqui, Se eu tiver uma resposta com o conteúdo, nós estamos olhando aqui, né?

**[11:16]** Ou se não tiver error code, retornamos essa resposta. Ah, esgotou o meu retry. Então, a gente vai informar. Aqui nós estamos fazendo esse retorno do LLM response, que é o retorno como se fosse do modo. Tive um problema técnico, eu concluí essa tarefa. Pode reenviar sua mensagem, por favor? Então, nós estamos depois do before. melhor, depois do after model, então eu consigo transformar a request que está indo, quanto transformar a response, reescrever ela totalmente, ou fazer alguma mudança precisa. E aí, esse after agent callback serve apenas para poder fazer a limpeza, porque pode ser que o hook não seja executado com sucesso, se o hook não seja executado aqui, e aí eu vou recebendo solicitações, então isso aqui serve como um...

**[12:12]** uma válvula de escape para limpeza. Ele faz ali o pop apenas para poder fazer a remoção. Aqui eu poderia até colocar um return none, mas acaba sendo retornado none se eu não colocar nada também. O after agent callback também eu consigo, nesse caso aqui eu não estou interferindo diretamente na LLM, mas depois que ele acontece, eu consigo ter um novo conteúdo. Eu posso avaliar o que foi feito ali. e poderia controlar qual é a resposta final que vai para o usuário. Eu fiquei tentando algumas vezes até conseguir, porque tem alguma hora do dia que esse erro nem acontece. Então, acabei mudando o modelo para o Gemini 2 .5 Flashlight e depois de alguns minutos deu certo.

**[13:03]** Então, veja só, tem um warning aqui com o agent na linha 163. Resposta vazia, retry 1 de 5. Aí depois a coisa... acabou acontecendo. Então eu fiz essa mudança aqui. Então isso é muito comum de usarmos vários hooks em conjunto para dar consistência a um comportamento que nós queremos alterar ou fazer no meio do processamento do turno. Ou às vezes nós podemos usar o hook para um comportamento específico. Tem vezes que diante de alguma coisa que acontece, não, não vai nem lá para o modelo. Então nós podemos usar o before model callback, ah, verifiquei alguma coisa, já faço o LLM response como nós vimos que ele pode ser montado.

**[13:52]** Então nem vai lá para o LLM e já retorna o resultado. Então nós capturamos todos esses comportamentos e podemos fazer qualquer tipo de transformação e processamento no meio desse processo.

---

← [Tratamento de erros e logging](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a07-tratamento-de-erros-e-logging.md) · [ADK Plugins](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a09-adk-plugins.md) →
