---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 22
titulo: "Criando o agente simples de triagem"
duracao: "04:37"
status: transcrita
conteudo_id: 18801
video_id: "8466bbe8-de07-4cd2-b63e-79c1040e5abf"
temas: []
---

# Criando o agente simples de triagem

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Criando as ferramentas do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a21-criando-as-ferramentas-do-agente.md) · [Agente funcionamento na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a23-agente-funcionamento-na-pratica.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora, finalmente, a gente chega para o nosso agente. E somente para você saber, isso sim é um agente de A, a gente está utilizando o Langchain para fazer isso. E nesse caso, somente para você saber, a nossa ideia é o quê? Ter um System Prompt, esse cara aí, ele vai nos ajudar muito. Para a gente ter o resultado que a gente precisa. Porque no final das contas, esse agente é capaz de entender quais as ferramentas que ele tem e baseado no System Prompt e no Dockstring de cada ferramenta que ele vai ter acesso, ele vai conseguir tomar as ações e trabalhar com a gente. Então aqui está falando, você é um agente de suporte de triagem da FCAI Cloud. Sempre responde em português, use as ferramentas somente quando são precisas e nunca mais, e nunca, e também, mais questões do que são necessárias, né? E aqui tem...

**[00:58]** Search knowledge agent base, questões sobre documentação, planos SLA, billing, suporte ao produto, etc. Get current usage. Live usage only. Quota, consumo, uso atual, ingestão atual, projeções, excesso, etc. E crie um ticket de suporte somente quando tiver claro que ele está pedindo para abrir um novo tipo de suporte. E aqui nunca escreva a utilização na questão. Dá documentação e nunca use perguntas de política nas chamadas de ferramentas. Somente retorne os números, tá? Em vez de ficar explicando esses tipos de coisa. Para abrir o ticket, você precisa de duas coisas. A severidade e qual é o problema que está quebrado.

**[01:45]** Quando o usuário fornece para você os dois... Abra um chamado P1, o painel está fora do ar. Isso é o suficiente. Escreva um sumário sobre o que você acha e etc. e abra. Não pergunte por detalhes que o usuário já te deu. Pergunte questões de clarificação quando você genuinamente não puder... preencher essas duas informações. Nunca invente dados de Live Usage Numbers, nunca invente dados de Ticket ID, todos eles vêm através das ferramentas ou eles não existem. Se alguma coisa que for solicitada não tiver nada a ver com o FCAI, simplesmente diga que você só pode responder...

**[02:35]** o que você pode. No final das contas, é plainly instead of answers, tá? Então basicamente é isso. Se não tiver nada... ele só pode responder sobre o que tem sobre o FCAI e a Cloud. Basicamente, essa é a ideia desse prompt, galera. Ou seja, eu estou falando quais são as ferramentas e falando os detalhes de cada uma, né? Então, isso aí é um ponto importante. Aqui eu tenho o Support Agent Result, ou seja, é aqui a minha classe base que eu vou ter o resultado que o meu agente vai retornar. Ou seja, a resposta, se precisa de clarificação sim ou não, se um ticket foi criado ou não, o Ticket ID, caso ele tenha sido criado. Se a tarefa foi concluída no final das contas e qual é o motivo, por que ele fez isso. E aqui a gente tem agent to call, o nome, o argumento, agent run debug.

**[03:23]** Porque a gente vai ter debug mode, debug mode que você vai olhar, E o agent run aqui é o resultado e o debug aqui para a gente. Nós temos aqui a entrada do get agent, Ou seja, eu estou criando um novo agente, de forma geral, caso ele já não exista. Se você perceber, eu tenho o modelo, o support tools, Que são as ferramentas que eu tenho, O system prompt e o formato que eu quero, Que é exatamente o formato que a gente definiu aqui em cima. E agora a gente vai ter extract tool calls, Onde a gente vai conseguir pegar do agente, Através das chamadas que a gente tem lá do LangChain e tudo mais, Quais foram o que foi chamado. A gente tem também o Run Support Agent, Que na realidade vai fazer a chamada ali no nosso Agent Run.

**[04:11]** E a gente tem a imprimindo, Né? Os passos que o agente fez para que a gente consiga entender. E normalmente tudo isso vai rodar essa run dentro do nosso debug. Uma run, na realidade, no caso aí no LangChain, é algo que pode ser executado. Inclusive, nesse caso, uma chamada para um agente. Então, A ideia é que quando eu rodar, a gente vai conseguir ver todos esses detalhes. Então, no próximo vídeo, a gente continua daí.

---

← [Criando as ferramentas do agente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a21-criando-as-ferramentas-do-agente.md) · [Agente funcionamento na prática](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a23-agente-funcionamento-na-pratica.md) →
