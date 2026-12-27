---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 5
titulo: "Primeiro contato com aplicação web agêntica"
duracao: "05:22"
status: transcrita
conteudo_id: 18480
video_id: "df831bfa-e79a-421a-bb8c-2b91e2b629c3"
temas: []
---

# Primeiro contato com aplicação web agêntica

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [Primeiro contato com o padrão async](../m08-session-app-and-runners/fc10-m08-a04-primeiro-contato-com-o-padrao-async.md) · [O que seria uma aplicação agêntica](../m08-session-app-and-runners/fc10-m08-a06-o-que-seria-uma-aplicacao-agentica.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ter um primeiro exemplo de um agente de AI rodando em uma aplicação web. Eu tenho esse web.py que está dentro do próprio operador Conta Session, com um código que é bem parecido com o que está no main. Tem apenas 48 linhas. Ele não tem o async.io porque ele já vai trabalhar com esse padrão embutido no framework que nós utilizamos, que é o FastAPI. Não é necessário instalar esse framework porque o SDK já incorpora esse framework por padrão, um framework muito conhecido na comunidade Python, um dos principais para a criação de APIs. Então, quando nós rodamos, na verdade, o SDK Web, o FastAPI já é usado por debaixo dos panos. Então, o que é legal é que você já pode utilizá-lo se você vai...

**[00:57]** ter os seus agentes de IA habilitados em uma API. Então, nós vamos rodar esse exemplo, já vamos entender algumas coisas, e ao decorrer das aulas, nós vamos trabalhando com esse conceito da web. Então, veja que esse começo é idêntico, criamos o SessionService, o app do SDK, mas aqui eu tive que mudar o nome porque... Normalmente, se dá, na verdade, não é obrigação, mas quando criamos a instância do FastAPI, chamamos de app. Então, eu mudei o nome para SDK app. Então, temos o app do SDK e o runner. E aí, a instância do FastAPI. E aí, com o padrão decorator, colocamos em cima de qualquer método, ele vira uma rota.

**[01:51]** Então, aqui por padrão, acesso na porta 8000. Eu já consigo brincar com esse teste direto. E veja que ele é uma função já assíncrona. Então, que eu já poderia usar a wait para melhorar a minha concorrência, como está sendo aqui no caso do session service, que nós já tínhamos utilizado na aula anterior. Então, aqui não mudou nada, exceto por esse trecho que está aqui. Porque nós poderíamos colocar um return já com a resposta, retornar isso aqui direto, que ele vai... fazer um JSON, mas quando nós estamos rodando esse trecho que é um async generator, ele vai acabar tendo uma finalização e o return vai finalizar antes que essa estrutura feche, lançando um aviso.

**[02:46]** Nós vamos ter o resultado, mas não é bom ter esse fechamento porque depois nós podemos ter problemas como memory leak. Então... É recomendado que você coloque uma variável, inicie ela com qualquer valor, ou None, armazene, e depois que passou tudo isso, você usa o valor, faz alguma coisa, faz qualquer coisa que você necessite. Então, chama esse via GET e dá essa resposta. Para executarmos essa aplicação web, nós rodamos este comando, uvicorn. Esse Uvicorn também é um pacote que vem junto com o FastAPI, que vem junto com o SDK, tudo vem, na verdade, emaranhado de coisas.

**[03:35]** Ele que vai levantar, Ele vai rodar o servidor web já com o padrão assíncrono. Então, Nós não nos preocupamos em fazer nada ali, A não ser desenvolver o nosso código. Então, Daqui para frente, é exatamente o caminho... Do arquivo do Python. Então, nós colocamos sempre ponto, Como se a gente estivesse importando. Então, Temos ali a pasta agents.operador.conta.session.web. Aí colocamos os dois pontos para Qual é a variável que iniciou o FastAPI, porque ela concentra tudo. Ela está com o decorator, Ela vai saber tudo o que precisa. E aí passamos o menos menos reload, que é uma opção para desenvolvimento, Porque ele vai habilitar o modo watch, Qualquer coisa que eu mudar no código, Ele levanta o servidor sem que eu tenha que ficar parando e rodando novamente.

**[04:32]** Então aqui nós vamos rodar o localhost na porta 8000, ele Vai ter a latência porque tem aquela comunicação com o LLM, nós já entendemos isso, E aqui ele mostra aquela mensagem pedindo o ID do cliente, então não teve diferença. Nós só não vimos ainda como é a continuidade De uma comunicação quando o usuário está mandando várias mensagens. Então, veja só, Nós acabamos de ver mais um exemplo em que Nós utilizamos um agente de IA junto com um projeto. Isso aqui esclarece muito bem que não é um bicho de sete cabeças. O agente de IA acaba sendo um componente do software, Assim como eu posso ter banco de dados, cache, mensageria, Storage e várias outras coisas.

---

← [Primeiro contato com o padrão async](../m08-session-app-and-runners/fc10-m08-a04-primeiro-contato-com-o-padrao-async.md) · [O que seria uma aplicação agêntica](../m08-session-app-and-runners/fc10-m08-a06-o-que-seria-uma-aplicacao-agentica.md) →
