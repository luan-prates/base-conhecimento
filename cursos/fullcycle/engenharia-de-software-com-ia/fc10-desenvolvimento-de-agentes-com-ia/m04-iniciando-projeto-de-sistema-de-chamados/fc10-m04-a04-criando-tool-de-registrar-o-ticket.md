---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 4
titulo: "Criando tool de registrar o ticket"
duracao: "14:03"
status: transcrita
conteudo_id: 18559
video_id: "004eb5e6-e9c2-497b-a5d7-6ae299db96c8"
temas: []
---

# Criando tool de registrar o ticket

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Estruturando banco de dados de tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a03-estruturando-banco-de-dados-de-tickets.md) · [Trabalhando com state temporários](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a05-trabalhando-com-state-temporarios.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar a ferramenta que vai registrar o ticket, assim como nós aprendemos que qualquer operação externa deve ser feita, na verdade é uma das opções que nós temos, que é a ferramenta. Então, eu vou criar o registrar, vou colocar em português, registrar ticket. E aí eu poderia pedir para que fosse passada a mensagem que vai ficar nesse ticket, mas... Como nós vamos pegar o que o usuário está enviando? Através do tool context nós conseguimos extrair essa informação. Então vamos importar de google.adk.tools import tool context. Pronto.

**[00:56]** Então a ideia, vou até deixar essa sugestão aqui da ideia, ela vai registrar um ticket, tem o tool context. e vai retornar um dicionário com o status do registro do ticket. Então, o que nós vamos fazer aqui, logo de cara, é pegar a mensagem do usuário. Vamos ter o userMessage. De toolContext, nós conseguimos pegar o userContent, que é a mensagem que o usuário enviou, e ele está segmentado em partes, como nós já vimos.

**[01:46]** Esse userContent pode estar em partes, que podem ser null, dentro da parte posso ter o texto que é null. Então nós temos que tomar cuidado com isso. E eu prefiro criar um método adicional de mensagem ao usuário. Então recebemos aqui o conteúdo, que é do tipo content. Aí de google.gen.ai.types importamos o content. Então, se verificarmos que o conteúdo não existe, ou se... conteúdo.parts não existe, vai ser vazio. Não tem nada para fazer. Agora, caso contrário, ele até está sugerindo o que eu vou fazer, nós temos que pensar o que eu quero pegar dessa mensagem.

**[02:42]** A ideia aqui é pegar tudo, porque o usuário pode começar assim, com um olá, aí ele tem a resposta, você pode listar os tickets, criar os tickets, aí ele fala assim, eu quero criar um ticket. Aí depois ele manda a mensagem. O LLM vai pedir para ele colocar qual é o assunto do ticket. Então são três mensagens. Eu quero pegar somente a última, quero pegar todas. A ideia aqui é pegar todas, mas isso depende do que você está fazendo. Então eu vou usar um artifício de usar o barra n com o join para poder concatenar tudo. Então veja só. Nessa estrutura de repetição, para cada parte que tiver em partes, se tiver parte.text, porque ele pode ser None, nós vamos incluir, depois o join faz com que cada pedacinho do array seja juntado com o barra n, que aí fica fácil depois para poder mostrar.

**[03:43]** Então pronto, temos aqui a nossa função. Então passamos o userContent, que pode ser None, então aqui também. Vai ser None e retorna uma string. Mas se o userMessage não existir, é algo que é uma falha grave aqui. Tem que ter esse userMessage de alguma forma. Então, eu não quero nem retornar um dicionário com um erro. Eu quero retornar um erro que aconteceu alguma coisa. É porque se ele não pediu a mensagem, se a mensagem não veio...

**[04:33]** Não é nem o ponto de continuar esse processo, tem alguma coisa bem errada. Então depende da forma como nós queremos lidar com isso. Nós já vimos que nós poderíamos retornar um dicionário sendo mais permissivos, mas aqui eu considero que é um erro grave. Então quando tiver essa mensagem de usuário, agora vem a hora da classificação. A ideia aqui no System Prompt é eu classifico, depois registro. Então, ao fazer a classificação, inclusive eu fiz uma mudança antes aqui da aula, para poder colocar essa key sobre uma constante, porque aí fica fácil para que a gente possa trabalhar.

**[05:23]** Tem esse output key com output schema, então tem que verificar se ele existe também. Então nós vamos importar esse output key e até mesmo... Antes de verificar essa mensagem, eu quero verificar se eu tenho o classifier output key no contexto, melhor, no state. Porque se eu não tiver, aqui eu posso ser permissivo. Nós podemos falar, olha, o ticket não foi classificado, eu vou classificar antes de registrá -lo.

**[06:10]** Essa instrução nós não adicionamos lá no system prompt, mas nós vamos adicionar. Então aqui é diferente do de baixo, que nós estamos preferindo lançar um erro. Aqui nós lançamos esse dicionário. Agora, como que eu vou lidar com esse state? Porque eu tenho do context state passando essa aqui, vai ser um dicionário, mas eu posso garantir que ele seja uma instância do próprio ticket output aqui, que é uma classe do Python, que é todo bonitinho. E eu não posso confiar também que... isso às vezes pode ter um formato inválido. Então, nós conseguimos criar um objeto desse tipo usando o ticket classifier output ponto model validate passando o dicionário.

**[07:08]** Então, ele vai validar e cria uma instância do próprio ticket classifier output. Se isso aqui for inválido, ele vai lançar um erro. Então, aqui eu tenho certeza... de estar trabalhando com a classificação. Então, usar esses outputs e esquemas quando cabe, quando é necessário, vai ser muito bom, porque tem outros momentos, o ADK vai forçar a validação, já vai te dar ali o objeto. Não aqui, ele não vai fazer isso, mas temos outras áreas que ele até te dá o objeto já pronto. Então, depois de termos a classificação, temos a mensagem do usuário. Nós vamos chamar aqui um await repo, lá do banco de dados, create ticket, Passando a instância de Ticket Model. Ela já foi importada aqui em cima.

**[08:07]** Na hora que eu dou um tab aqui, veio um monte de coisas que não eram necessárias. Agora, se não temos erro, provavelmente ele vai importar ou não. Nós vamos passar o Customer ID que nós pegamos do context. userId. Temos a mensagem do userMessage, e a classificação, que a gente tem que passar um ClassificationModel, que é uma subclasse, como ela é idêntica ao TicketClassifierOutput, nós podemos usar esse artifício aqui no Python, de classificationModelDump.

**[08:54]** Esse ModelDump do Pydantic vai converter de novo para adicionar, e como eu tenho que passar parâmetros, esses dois asteriscos fazem com que eu tenha a conversão deles em parâmetros nomeados. Então ele vai lá, coloca a categoria, coloca o valor, depois coloca o justification e assim vai. Pronto. São essas informações que nós precisamos, porque por padrão o ticket vai ser criado de forma pendente, porque ele não foi atendido ainda. Agora nós temos que importar o restante do que é necessário. Ah, coloquei na verdade errado, né? TicketModel. Pronto.

**[09:49]** O erro aqui provavelmente vai sumir, mas nós temos que tornar a nossa tool uma coorte. Aí ele vai demorar um pouquinho para sumir o erro. Vamos colocar aqui o ticketCreated e aí nós retornamos um status de sucesso e o ticket criado. Trabalhar nesse padrão aqui é interessante, né? Não precisamos... Colocar nenhuma mensagem não é escopo da tool, ela só vai registrar. Então, podemos trabalhar sempre com status de erro e mensagem.

**[10:39]** A mensagem não seria obrigatória aqui nesse caso. Então, pronto. Vamos agora adicionar em tools o Registrar Ticket, que é a nossa tool. Aí nós precisamos adicionar um System Prompt dizendo esse processo de criação do ticket. Então, se o usuário pedir para criar um ticket, pergunte qual é a mensagem do ticket e em seguida ative o processo de classificação do ticket e proceda com o registro. Então, ele precisa classificar e depois registrar. Se a gente quisesse até dar aqui regras, você não pode registrar sem fazer a classificação, seria também um reforço interessante.

**[11:26]** Então, vamos lá. Eu vou enviar um olá, como nós tínhamos feito anteriormente. Em algum lugar, eu coloquei o import errado. Qual lugar que eu estou utilizando? Aqui. Ele importou de novo no mesmo lugar na hora que eu fui digitar alguma coisa.

**[12:14]** Então, vamos recarregar com uma nova seção. Então, olá. Como posso te ajudar hoje? Quero... criar um novo ticket. Com Certeza, a mensagem do ticket tem um erro 500 na integração do GitHub. Isso porque essa era uma mensagem muito genérica, por isso que aquele reforço no System .Prompt iria permitir que ele pegasse mais detalhes.

**[13:02]** Então, ele fez a classificação, o usuário relata, tem um erro 500, é um bug. O Confidence é 100%, aí ele vai registrar o ticket e aqui está o nosso resultado. E aí nós poderíamos até colocar uma mensagem de como que ele deveria retornar isso, colocar a classificação talvez não seria interessante, só o ID do ticket que seria, mas algumas instruções, obviamente, de como que essa mensagem vai ser trabalhada, vai ser notificada por e-mail, enfim. Então, conseguimos fazer isso adicionando mais algumas coisas que nós...

**[13:51]** juntando, na verdade, todo o conhecimento que nós adquirimos aqui até o momento. E agora a nossa ferramenta ficou bem bacana. E já fizemos esse registro do ticket.

---

← [Estruturando banco de dados de tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a03-estruturando-banco-de-dados-de-tickets.md) · [Trabalhando com state temporários](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a05-trabalhando-com-state-temporarios.md) →
