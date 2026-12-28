---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Subagents"
aula: 9
titulo: "Agente Mode Task"
duracao: "13:49"
status: transcrita
conteudo_id: 18264
video_id: "94b49f72-81ad-4fa0-af58-c83d28629d2d"
temas: []
---

# Agente Mode Task

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Subagents](fc10-m07-subagents.md)

← [Agenttool](../m07-subagents/fc10-m07-a08-agenttool.md) · [Material Didático Sobre o Capítulo](../m07-subagents/fc10-m07-a10-material-didatico-sobre-o-capitulo.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos trabalhar com o agente em modo task, que é o último tipo disponível no ADK. Vamos entender onde que ele se encaixaria. Pegando o consultor de faturas e o consultor de assinaturas, que são subagentes, todos os dois têm tools, todos os dois vão precisar perguntar pelo menos uma informação ao usuário, que é o ID do cliente. Então, eles vão precisar de ter uma interação. Então, o modo chat faz com que eles tenham controle, consigam pegar a informação e fazer o processamento. Mas será que eles necessitariam ou seria legal dar esse controle para que ele possa conversar diretamente com o usuário?

**[00:56]** Ou esses agentes são mais de processamento de uma tarefa, de uma task? E depois o operador da conta retorna o resultado. Então, são dois modelos diferentes. Nesse caso, eu vejo mais como subagentes de processar uma tarefa e retornar para o operador da conta do que eles terem um controle. Porque até mesmo aqui no operador da conta, nesse caso eu estou atendendo o usuário, eu posso ter uma série de políticas e controles que não vão estar nesses subagentes. E até bom não estar, porque eles sejam especialistas no que eles fazem, porque eles não comecem a fazer um monte de coisas. Lembra lá do conceito do Solid, do Single Responsibility? Então, nós podemos usar o Task nos dois, tanto no de listar faturas, quanto no de colocar ele em cima, e esse aqui também. Então, temos três subagentes, esse aqui seria Single...

**[02:05]** Churn ou agent2, como nós já havíamos falado, aqui ele está como agent2 porque eu copiei o exemplo da aula anterior. Então, veja essa arquitetura que foi montada. Nós podemos considerar que o task é um meio termo entre o chat e o single churn. Enquanto o single churn... Nós até testamos, vimos que ele vai tentar mandar uma resposta para o usuário, mas vai perder o controle, e aí nós vamos ficar num loop infinito, porque toda hora que eu mandar uma informação, ela não vai ser processada corretamente. Então, ele está aqui, como meio termo. Por quê? Não só nós conseguimos fazer um esclarecimento, pedir mais informações, mas a questão é que o controle não vai para esse subagente.

**[02:58]** Obrigatoriamente, ele tem que devolver o controle, ou melhor, devolver não, o controle continua sempre com o agente operador, na verdade, o nosso coordenador. Então, sempre volta para ele. Então, isso que é interessante, porque nós tínhamos colocado no consultor de faturas que, quando ele terminar, ele tem que fazer o transfer to agent. Então, isso aqui se torna redundante. Interessante. Então, não preciso colocar aqui. E nem tinha colocado em assinaturas, e essa parte, por exemplo, de ser cordial e direto, não tem necessidade, porque sempre vai voltar agora para o operador da conta. Então, vamos fazer a execução do novo subagente.

**[03:51]** Antes disso, na verdade, deixa eu fazer uma mudança. Eu vou começar a utilizar o 3.5, e nós vamos falar sobre isso daqui a pouco, o 3.5 Flash. Ah não, ele já está na verdade presente nos dois, então ótimo. Esse aqui pode ficar com 3.1, 3.5, é o modelo melhor. Ok. Então agora, até mesmo a questão aqui para a gente poder testar, eu vou tirar, vou comentar aquela parte do return aqui do erro, mas se você quiser brincar depois, você pode ativar, mas eu quero que ele liste as faturas corretamente, a assinatura não foi mexida.

**[04:37]** Então eu tenho que... Rodar novamente o exemplo. Então estou com o agente correto, vou colocar listar minhas faturas. E acredito que aconteceu algum problema. Eu cometi algum erro de indentação? Ah, não coloquei um comentário aqui embaixo. Então não executou de forma correta.

**[05:25]** Então aqui, só criar uma nova seção. Então listar minhas faturas. Agora sim. Então veja. Nós... Estamos do operador da conta acessando. Igual o single task parece com o single turn, só que com essa extensão de poder pedir mais coisas para o usuário. Então, eu acesso como uma ferramenta o subagente. Aqui aparece o consultor de faturas, mas não houve a transferência para ele. É só, nós estamos dando uma permissão para que ele faça essa interação.

**[06:11]** O controle continua com o operador da conta. Aqui na request, nós vamos ver todo o system prompt. Aí veja que não tem aquela parte toda dos agentes que você pode transferir. Então ele vai formatar o system prompt colocando os nossos agentes. Esse aqui é a primeira ferramenta do consultor de faturas e depois o consultor de assinaturas. Então eles recebem o request como parâmetro para poder executar. Então liste -me as faturas que foram passadas para ele. Então vamos colocar aqui o cliente 123, ele vai acessar a ferramenta que está aqui.

**[06:57]** Então foi executada a ferramenta, tivemos o resultado retornado para o operador da conta e a invocação de uma ferramenta chamada de finish task. Essa aqui é que faz com que esse agente fale que ele terminou de executar, acabou, não tem... Mas nada, porque se eu tiver uma ferramenta de confirmação, se eu passar aqui para o consultor de assinaturas, eu vou ter um ponto de parada que vai pedir mais informações, diferente de só pedir o ID do cliente. Então, isso aqui é um controle para saber de fato que o agente finalizou a tarefa.

**[07:53]** Nós até aqui não vai ter, aqui no final. Temos o System Prompt e o histórico das tools, mas o que aconteceu? Então, liste minhas faturas com a primeira mensagem, aí foi passado, teve a invocação da tool e depois a resposta. No 3, nós conseguimos ver que ele foi invocado, teve a chamada para a LLM, a LLM retornou, olha, faz aí a chamada de listar faturas. Então foi executado, aquela mesma dinâmica. E aqui no final nós vamos ter a response que ele está aqui com o finish task. Então a gente está falando assim, olha, terminou a tarefa, porque o agente consultor de faturas passou para ele o resultado, então ele fala, invoca aí o finish task, ok, aí volta para o operador da conta, ele vai ter acesso à informação.

**[09:09]** Depois acaba retornando essa informação para a LLM. Aqui ele fez a chamada, né? Passando tudo. E aqui é a formatação. Aqui estão as suas faturas. É interessante ver todas essas chamadas que aconteceram. Vamos criar aqui uma nova sessão. Agora quero cancelar minha assinatura. Então vai lá o controle para o consultor de assinaturas. Preciso informar. O ID do cliente, então temos aqui o subagente perguntando e agora ele pode pedir quantos esclarecimentos forem necessários. Ele está pedindo a minha senha, vou colocar a senha secreta.

**[09:58]** Então a gente confirma. Então ele vai lá, chama a tool de cancelar assinatura, depois passa o finish task com o resultado. Então o operador da conta pega e faz a formatação dele. Então, nesse caso, foi esse o resultado que aconteceu. Em determinado momento, se nós passarmos o mouse aqui, nós vamos ver que ele chamou cancelar assinatura, no finalzinho aqui, teve o finish task. Com esse gráfico, nós conseguimos acompanhar toda a comunicação que aconteceu.

**[10:46]** E por que eu estava atribuindo, preocupado em colocar esse modelo 3.5 para os dois? coloquei no de assinatura e coloquei no de faturas. Pegando o caso de assinaturas que temos uma tool de confirmação. Ele pode executar a tool de cancelar e a tool de invocar o human in the loop. Então vai parar o processamento, vai aguardar com que o usuário faça uma nova interação. Mas como ele é uma task, nesse momento aqui que foi passado, quando ele faz esse pedido, acaba indo para a LLM de novo.

**[11:40]** A LLM pode falar assim, olha, finalize, faz um finish task, já terminou, que ela considera que foi como se fosse uma resposta, e não. Então, essa tool no ADK não pode ser chamada até que eu tenha terminado. Então, se eu coloco o modelo 3.1, Aumenta-se muito a chance dele finalizar, a tarefa quando não era para finalizar. Então, utilizar um modelo muito cru, muito básico, nós podemos, apesar de que o ChatGPT é um modelo muito simples, mas o 3.5 é bem melhor e não é o Lite. O Lite ainda é um modelo bem mais básico, então nós temos que ter atenção também à escolha dos modelos.

**[12:25]** É importante que a gente crie os nossos agentes, faça os nossos testes. Antes de só simplesmente colocar o modelo e sair colocando em produção. Essa é mais uma dica que a gente adquire aqui no curso. Então, nesse caso, nós colocamos o modelo task, o system prompt fica mais básico. Nós até conseguimos ver o system prompt, vamos pegar aqui o caso do... quando ele vai mudar aqui, exatamente do que a gente está falando. Ele está acrescentando no system prompt, olha... Não finalize a task de forma prematura. Use as ferramentas disponíveis para completar todos os aspectos delegados.

**[13:14]** Depois, se a tarefa não está clara, pergunte ao usuário para que ele possa interagir. Depois que tudo estiver completo, finalize a task. Isso é embutido no System Prompt. Então, nós vamos vendo aqui cada vez mais que... A ideia abstrata vai se mudando, o sistema imprime e criando esse controle para que nós criamos essa aplicação inteligente. No final das contas, ela usa o cérebro da LLM para poder fazer todas as tarefas e pensar em cada etapa do processo.

---

← [Agenttool](../m07-subagents/fc10-m07-a08-agenttool.md) · [Material Didático Sobre o Capítulo](../m07-subagents/fc10-m07-a10-material-didatico-sobre-o-capitulo.md) →
