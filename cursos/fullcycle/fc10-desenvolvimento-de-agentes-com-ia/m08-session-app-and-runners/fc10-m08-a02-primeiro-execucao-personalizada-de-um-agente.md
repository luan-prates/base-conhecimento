---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 2
titulo: "Primeiro execução personalizada de um agente"
duracao: "14:17"
status: transcrita
conteudo_id: 18477
video_id: "520f655f-e91f-4bf1-8778-3828f59e9a5a"
temas: []
---

# Primeiro execução personalizada de um agente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Introdução a session, app and runners](../m08-session-app-and-runners/fc10-m08-a01-introducao-a-session-app-and-runners.md) · [O artefato App](../m08-session-app-and-runners/fc10-m08-a03-o-artefato-app.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a primeira execução personalizada de um agente. Até o momento, nós rodamos sempre com ADK Run e ADK Web, mas isso é somente para desenvolvimento, para debug. O nosso projeto vai ser alguma capa com CLI, com desktop, com web, com qualquer coisa que seja, e isso vai permitir a interação do usuário de um sistema com o agente. Então, vamos supor que nós estivéssemos criando aqui um programa executável... diretamente no terminal. Então eu vou criar aqui dentro um main.py e aqui não importa, isso aqui não poderia ser na raiz, em qualquer pasta, o ADK não me impõe nada. Então a primeira coisa que eu preciso definir é qual é o gerenciamento da sessão, qual é o gerenciador da sessão. Então de google.adk.sessions eu vou importar WinMemorySessionService, que vai me permitir gerenciar as sessões do meu agente em memória.

**[01:08]** Então isso vai ficar na memória RAM. Uma vez que o meu programa finaliza, então eu perco tudo que está ali, se eu não vier a salvar. Então isso aqui serve muito para testes, para ambiente de desenvolvimento. O próximo passo é criar o runner. Então de google.adk eu vou importar Runner. Lembra que eu falei... Na aula anterior, que nós não executamos o agente de forma direta, eu chego aqui e faço, apesar de ser possível, uso run ou run async. Nós temos o, vamos colocar assim, o executador. Runner é isso.

**[01:55]** Ele vai criar já o ambiente para que a gente não consiga, para que a gente não tenha a responsabilidade de ficar gerenciando o agente. Então vou criar a instância desse runner, tenho que passar qual é o nome do meu projeto, o app name, podemos deixar como operador de conta, não precisa ser o mesmo nome aqui do agente que nós vamos utilizar, e o session service, então o runner acaba usando esse gerenciamento da sessão, conectando com o agente. Para o runner poder executar o agente, nós necessitamos de duas coisas. Uma mensagem, que na verdade nem é obrigatória, é opcional. Podemos executar o agente sem passar a mensagem.

**[02:44]** E a sessão. Como nós já temos o SessionService, vamos criar a sessão a partir do SessionServiceCreateSessionSync. Nós vamos ver esse outro aqui depois, que é o CreateSession, que é o Async, mas... Esse síncrono é o que precisamos no momento. Vamos passar o app name, ele vai precisar para poder fazer o namespace, ele armazena toda a sessão no namespace. Como nós já temos um app name no runner, podemos reusar essa informação. E qual é o user ID? Que nós usamos muitas vezes, na verdade acho que em todos, o cliente123.

**[03:35]** Isso aqui não tem influência nenhuma na execução do agente, mas é só para relacionar com o que nós já tínhamos feito. Então, está aqui a nossa sessão. Agora vem o conteúdo da mensagem. Este conteúdo é formado a partir de um tipo que vem junto com a ADK, que está no Google Jam AI, que nós podemos trabalhar com vários formatos, que é o Types. Então, de... Types, nós vamos criar a mensagem. Eu não posso colocar uma lista minhas faturas diretamente, ele não aceita dessa forma. Então, de types.content, nós vamos passar duas informações. Primeira, qual é a role do conteúdo?

**[04:24]** Se é usuário, ou seja, usuário que produziu esse conteúdo, ou model, que significa que é a LLM que produziu. Lembra lá do ADK? web que nós fizemos a inspeção, tinha parte lá de partes com todos os conteúdos, a cada turno nós tínhamos esse histórico, esse histórico acaba indo para a LLM. Então tem a ver com o que nós estamos fazendo aqui. Então de role, ou melhor, de role não é model, eu tinha mudado para model, é user, aí vem partes, que eu posso passar múltiplas mensagens. Veja que na hora que você está interagindo com o seu agente de IA, você pode passar uma imagem junto com o texto, fazer uma miscelânea de conteúdo. Então, nós podemos fazer essa mesma coisa aqui.

**[05:16]** Mas eu só vou passar apenas uma mensagem. Então, de types.part.fromText, eu quero listar minhas faturas, que precisa ser o parâmetro nomeado. Nós temos vários outros, olha que interessante, se eu colocar aqui from, tem from text, from bytes, from code execution result, enfim, pronto. Aqui ele deu um erro do user ID que eu não coloquei vírgula aqui. Então agora nós podemos fazer um runner, ponto run, passando o session ID, que nós pegamos ali da sessão, nós temos...

**[06:15]** muitas coisas nesse objeto, tem o id, os eventos, o app name, modo config, state. Então, passo o session ID, o user ID, nós vimos ali que é possível também pegar da sessão, e o new message, que é a mensagem, a primeira mensagem que eu estou passando. Na verdade, eu coloquei errado aqui. Nós estamos trabalhando em português. Então, isso aqui vai acabar. adicionando o contexto da invocação e aí o agente vai começar a rolar. Poxa, mas aonde que eu conecto o agente?

**[07:04]** Nós temos o root agent aqui nesse arquivo, então aqui em cima de agents.operador.session.agent vamos importar o root agent. Então aqui juntamente com os outros dois parâmetros no runner nós vamos informar para ele qual é o agente. Então aqui vem agente, root agent. Ok. Então agora não falta nada. Mas aqui nós poderíamos de forma ingênua colocar uma response. Mas nós já vimos no ADK Web que quando nós fazemos a invocação... Aí vai para o agente, do agente vai para a LLM, a LLM e o agente fazem alguma coisa, aí manda para a LLM de volta, pode fazer o transfer to agent, enfim, nós podemos ter N coisas acontecendo.

**[08:07]** E cada uma dessas coisas vai ser os eventos. Lembra lá no topo da parte da esquerda que tinha a coleção dos eventos que nós navegamos, na verdade, muitas vezes durante as aulas? Pois é. São os eventos que estão acontecendo. Então, quando ele terminar, ter ali a resposta final, vai ser o último evento que aconteceu. Nós não sabemos quando esse último evento vai acontecer. Nós podemos, às vezes, ter seis eventos sendo executados nessa invocação e em outra cinco, em outra três. Então, nós vamos recebendo aqui desse run uma série de eventos, na verdade.

**[08:54]** E esses eventos vão acontecendo ali em tempo real. Então, na verdade, aqui nós passamos um for, porque nós vamos receber uma turminha desses eventos. E a questão, eu vou até colocar aqui um print do evento que está sendo recebido. Nós só estamos interessados no evento final. Então, do evento, nós temos muitas informações, mas são muitas. Nós poderíamos verificar o que é que tem, se é tool call e mais um monte de outras coisas. Mas tem um isFinalResponse que a IA já está sacando que é o que eu quero, que mostra se é o evento final, que é a resposta que a LLM vai mandar para a gente, que ela processou, está aqui o resultado. Então, a partir deste evento, temos o conteúdo.

**[09:59]** E conteúdo partes, como aqui em cima. É um tipo que lida com o mesmo formato. Nós vimos isso lá no ADK, vai sendo acumulado as partes. Então, nesse evento específico, eu vou ter uma resposta de texto, eu consigo pegar partes na posição 0 .text, porém, eu posso não ter o conteúdo que ele pode ser None, posso também não ter partes que ele pode ser None. Então, nós vamos fazer um if. Se event content e partes, aí nós colocamos aqui a resposta final. Pronto. Veja, essa aqui é a execução personalizada de um agente. Vai ser parecido com isso em qualquer outro projeto, só que nós vamos tender a trabalhar com paradigma assíncrono, mas não vamos falar, nós não vamos focar nesse assunto nesta aula.

**[11:01]** Então, eu vou executar um Python apontando para esse main.py. Olha só. Ele disse que não conseguiu encontrar o API key. E aqui nós já vemos as facilidades que o DKRun e o DKWeb fazem. Por padrão, ele vai na raiz do projeto, tanto um como o outro, e lê o meu .env que tem a minha Google API key. Então, neste projeto... melhor, nesse arquivo, eu vou importar o .env que é a biblioteca que vai me permitir carregar as variáveis de ambiente aqui do meu arquivo.

**[11:48]** Então logo no princípio nós fazemos isso. Então ela por padrão já faz o carregamento e nós temos que fazer de modo manual. Ou melhor, opa, eu executei outro agente. Pronto. Então veja só, eu tenho muito conteúdo que aconteceu aqui justamente para poder demonstrar. porque nós temos um print antes de executar esse if, foram os eventos. Então, tivemos aqui o primeiro, listar faturas. Aí depois teve mais um, para listar suas faturas, por favor, me informe o id.

**[12:42]** Nós tivemos esses dois eventos que aconteceram. Então, não tem como garantir, poderia ser 3, 4, 5. Então, nesse for... Nós vamos capturando os eventos e a partir das informações do evento nós vamos entender o que é. Nós estamos focados aqui no final response para dar a resposta final. Mas o evento poderia ser que o usuário precisa ativar, precisa dar permissão lá no toolpol. Aí eu poderia pegar, formatar bonitinho um botão, quando o usuário clicasse ia voltar aqui para o... meu projeto, meu software, iria continuar a execução.

**[13:31]** Nós vamos ver ainda como reiniciar a sessão novamente, como manuseá -la através de toda a interação que o usuário vai fazendo, mas aqui é só para ter essa primeira noção de como as coisas funcionam. Então, no final das contas, ODK Run e ODK Web estão fazendo exatamente isso aqui. Eles já estão criando para você o gerenciador da sessão, o runner, e já lá com a execução totalmente pronta. Você só está preocupado em mandar a mensagem e ver as informações, fazer o trace, fazer o debug, ver tudo o que está acontecendo.

---

← [Introdução a session, app and runners](../m08-session-app-and-runners/fc10-m08-a01-introducao-a-session-app-and-runners.md) · [O artefato App](../m08-session-app-and-runners/fc10-m08-a03-o-artefato-app.md) →
