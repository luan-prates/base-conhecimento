---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Session app and runners"
aula: 7
titulo: "Primeiro exemplo de conversação usando a WEB"
duracao: "12:27"
status: transcrita
conteudo_id: 18482
video_id: "4826d0e1-5050-451b-95ab-0e28ad60e7a8"
temas: []
---

# Primeiro exemplo de conversação usando a WEB

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Session app and runners](fc10-m08-session-app-and-runners.md)

← [O que seria uma aplicação agêntica](../m08-session-app-and-runners/fc10-m08-a06-o-que-seria-uma-aplicacao-agentica.md) · [Padrão generators](../m08-session-app-and-runners/fc10-m08-a08-padrao-generators.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos voltar para a nossa aplicação web e criar um exemplo como se fosse um ChatGPT ou um Cloud AI, qualquer coisa que a gente consiga fazer aqui um ChatGPT. Acho que a gente consegue, antes a gente até conseguia entrar sem conta, mas enfim, você já entendeu a ideia. Nós vamos mandar mensagens e vamos ter a resposta da LLM. Então... Qual é a primeira coisa que é necessária para que eu inicie uma conversa? Nós já vimos aqui. A mensagem, obviamente, mais importante do que a mensagem, uma sessão. Eu preciso, essencialmente, do ID dela, que está aqui exatamente nessa linha.

**[00:52]** Então, veja, eu posso fazer a criação de uma rota, POST, para trabalhar com as boas práticas do REST, e tenho aqui um POST da sessão. Então vou criar um async def, criar sessão exatamente com o código que está aqui. Passo o app name do runner que está definido sempre, já está instanciado quando a aplicação iniciar. O ID do usuário a gente poderia pegar aqui de várias formas, independente de você estar trabalhando com qualquer meio de autenticação, não importa. A gente não vai entrar nesses detalhes. Mas para quem está se comunicando com essa API, se a gente tivesse feito uma aplicação front-end, ela precisaria do ID da sessão para que nós pudéssemos passar uma mensagem depois. Então nós estamos aqui com o SessionService em memória.

**[02:02]** Ok, eu já salvei. Agora eu vou utilizar uma extensão aqui no meu VSCode, que é o REST Client, se você quiser fazer os testes da mesma forma que eu. Então nós podemos criar um API .http e fazer um POST para http://localhost na porta 8000/sessao, que foi o que nós criamos. Então ao fazer isso aqui, ele gera... o ID da sessão, que é um UUID. Esse é o padrão dele. Então, ele está armazenado em memória. Enquanto a gente não atualiza... Cuidado, porque se você mudar o código, salvar qualquer coisa, ele faz o restart, você vai perder o que você tem na sessão.

**[02:56]** Nós não estamos armazenando no banco de dados. Cada vez que eu fizer uma nova chamada, ele retorna um ID de sessão. Então a ideia é que nós tenhamos uma rota para poder enviar a mensagem. Então vamos fazer algo nesse modelo. Com content type, application/json, e aqui eu passo a mensagem que é minha lista de faturas, como nós tínhamos feito antes. Então aqui nós vamos criar mais uma rota, que vai ser a mensagem. E aqui nós vamos receber essa mensagem, até porque a gente já vai se acostumando com outra biblioteca que é muito importante, já vem nesse contexto do SDK, que é o Pydantic, que ela já era uma biblioteca muito importante antes do ADK e agora vem com mais destaque ainda.

**[03:57]** Eu já tinha falado sobre ela, Ela permite que você faça modelagem de dados no Python, Validação, trabalhe com o padrão Data Class, que é algo do Python, enfim. Ela já era usada por grandes empresas e agora com a adoção no ADK, Vai só expandir mais. Então, Quando eu estou recebendo dados do meu POST, Eu posso modelar esses dados. Vamos colocar aqui uma classe, Mensagem Request. Ela Vai ser do tipo BaseModel, que é um tipo do Python, Que eu já vou importar aqui em cima.

**[04:45]** Que o VS Code já me ajudou. Então, eu vou colocar que eu recebo a mensagem. Ela já vem bonitinha nesse objeto, dado o que eu vou passar na minha request. Então, aqui nós podemos colocar que Eu vou receber uma request que é do tipo mensagem. O legal de trabalhar dessa forma aqui é que se eu não passar essa mensagem, O FastAPI já trabalha com o Pydantic também. O ADK também trabalha. Então, receberia uma mensagem de validação, enfim. Então, recebendo essa mensagem, o que nós vamos fazer? Eu não preciso fazer Todo esse processo aqui, eu preciso criar essa ação, Mas vou precisar capturá-la para dar continuidade.

**[05:41]** Então, eu vou copiar esse trecho primeiro, tem o conteúdo da mensagem, Então aqui vai ser requestMessage, eu vou passar. A IA já identificou. Agora, eu preciso identificar a sessão. Então, nós vamos fazer um await sessionService.getSession. Imagina esse sessionService como se fosse um repositório do seu RM. Nós temos métodos para poder criar a sessão, pegar a sessão, excluir a sessão. Você está vendo aqui, listar as sessões. Enfim, Você consegue fazer tudo com as sessões. Então, na hora de pegar essa sessão, eu preciso passar alguns parâmetros. Primeiro deles, qual é o ID da sessão?

**[06:31]** Então, nesse caso, eu preciso passar o ID da sessão aqui sempre na mensagem também. Então, eu vou acrescentar o session_id. Então, aqui eu passo. Session ID vai ser igual a request.session_id. Qual é o user ID? Que nós não temos nada dinâmico, Eu vou continuar mantendo o mesmo. Aqui, quando eu criei, eu usei o cliente em 2.3, então está certinho. E por último, o app name. O app name pegamos do runner. Então, pronto. Tenho a sessão, Então, copio esse trecho e Vai ser a mesmíssima coisa.

**[07:25]** Aí aqui eu preciso só alinhar o código. E nós vamos ter um erro, porque o getSession... Vai ser uma coroutine, eu colocando await, nós vamos fazer O processamento, depois que ele terminar, coloco o resultado aqui. Então, Veja que no retorno, podemos receber, isso aqui é o retorno que É armazenado na variável que eu vou colocar ali. Eu recebo a sessão ou não recebo nada, porque eu posso passar um ID inválido, Essas informações podem não bater com o que está armazenado, e ele retorna None. Então, por segurança, eu coloco uma nova sessão, se eu não tiver a sessão, eu coloco sessão não encontrada, que é assim que o chat.pt, cloud.ai vai acabar fazendo. Então, eu não tenho nenhum erro, um código bem simples de entender. Então, eu crio o conteúdo, recapturo a sessão, enfim.

**[08:35]** Então, aqui vamos... Vou ver se está tudo ok primeiro no terminal. Faço a criação da sessão, então agora eu passo a sessão, acho que foi assim que eu coloquei, né? Coloquei sessão, na verdade session ID, né? Eu já ia errar session ID passando esse valor. Pronto. Então aqui eu coloco três hashtags e vamos fazer a chamada. Está vendo aqui embaixo? A waiting é para listar as faturas. Por favor, me informe o ID do cliente. Então, significa que deu certo. Agora, nós podemos enviar a próxima mensagem.

**[09:27]** Vamos colocar cliente 123. A waiting tem, obviamente, a latência, que já é um problema que nós vamos ter que lidar com as nossas aplicações. Está aqui a listagem das nossas faturas. Então, veio como um texto. Nesse formato que a gente teria que colocar onde quer que seja, mas isso não importa. Agora, se eu dou um Enter, ele vai recarregar, como vocês viram aqui. Se eu enviar uma mensagem novamente, usando esse ID, ele vai mostrar se está sendo encontrado.

**[10:16]** Então, até bom ter um IF como esse, para que nós não tenhamos surpresas, principalmente testando em desenvolvimento. Porque toda hora ele vai acabar recarregando uma vez que a gente está usando a sessão em memória. Então aqui nós já vemos um comportamento dessa sessão, porque ela garante a continuidade da conversa. Eu criei essa sessão no endpoint diferente e continuei no outro. Então, não importa. Uma vez que eu tenha a sessão, se o usuário quiser continuar a conversa amanhã... eu tenho tudo isso armazenado. Obviamente, nesse caso aqui, em memória seria arriscado, mas a gente utilizaria banco de dados.

**[11:04]** Então, nós já temos a ideia de como funciona esse fluxo ágil e, na verdade, como que essas aplicações que nós já trabalhamos trabalham também, exatamente dessa forma. Eles vão ter a sessão, armazenam em algum lugar, e a sessão tem todo o histórico e a coisa vai dando continuidade dali, a sessão tem os eventos, nós vimos, System Prompt vai com o conteúdo, tudo que já foi respondido, a IA vai decidindo, vai sendo armazenado de volta na sessão, e por aí vai. Mas, obviamente, aqui nós temos um exemplo mais simples. Porque se nós tivermos Tool Confirmation e outras coisas, Aí nós vamos ter que tanto mudar um pouco esse trecho, quanto também na mensagem Adicionar outras opções.

**[11:58]** Você tem aquelas situações de um questionário que aparece para você poder escolher opções, você autoriza a execução de uma tool, igual acontece na sua ferramenta de codificação local. Então, eu não vou enviar necessariamente uma mensagem, mas outras informações de autorização e outras coisas. Então, feito a nossa primeira conversa básica utilizando uma aplicação web.

---

← [O que seria uma aplicação agêntica](../m08-session-app-and-runners/fc10-m08-a06-o-que-seria-uma-aplicacao-agentica.md) · [Padrão generators](../m08-session-app-and-runners/fc10-m08-a08-padrao-generators.md) →
