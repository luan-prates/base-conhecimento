---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 18
titulo: "Primeira resposta com RAG"
duracao: "06:45"
status: transcrita
conteudo_id: 18438
video_id: "06900bbf-d169-492c-92ca-4582351238b1"
temas: []
---

# Primeira resposta com RAG

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Montagem do contexto e prompt final](../m06-rag/fc11-m06-a17-montagem-do-contexto-e-prompt-final.md) · [Resposta com fontes, recusa e debug](../m06-rag/fc11-m06-a19-resposta-com-fontes-recusa-e-debug.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente está chegando num ponto que começa a ficar legal, porque finalmente a gente saiu de um retrieval e agora a gente tem o nosso primeiro chat, ele é simples, mas agora a gente já vai montar o nosso prompt. E esse prompt é o que vai fazer com que a resposta do nosso chat seja uma resposta gerada por IA, mas com o contexto que a gente tem. Então, basicamente, destaquei cinco, ou seja, vai trazer cinco registros no banco de dados, tem os meus filtros, e agora comece a prestar atenção. Eu tenho aqui o meu system prompt, tá? O meu system prompt, ele está em inglês, poderia estar em português, aí vai depender muito de como você quer trabalhar, por padrão aqui está em inglês. Está falando, você é um assistente de suporte para o FCAI, responda às perguntas do usuário, somente com o contexto abaixo, não use...

**[00:54]** conhecimentos anteriores e não invente informações. Se esse contexto não tiver informação suficiente para responder, diga claramente. Você não tem informação suficiente na sua base de conhecimento. Seja objetivo e claro e sempre responda em português, aqui nesse caso. E aqui, se você olhar, eu tenho o contexto que está sendo interpolado, concatenado com o meu contexto. E agora sim a gente vai entender qual que é esse contexto. Então, tem uma função aqui chamada de format context. O que ela está fazendo? Ela está pegando uma lista de documentos, pegando os metadados e organizando as linhas desses documentos para como? O nome do documento e de onde ele vem, o título dele, se tiver a seção, traz o título, traz a versão, traz conteúdo dois pontos e o conteúdo do documento embaixo.

**[01:47]** E ela dá um join, ou seja, ela pega todos os conteúdos e gera exatamente nesse formato aqui para a gente. Então, essa que é a ideia. E aqui, só para você saber como é que vai ficar depois, eu criei um --show prompt para a gente ver como é que o prompt ficou sendo exibido. Então, eu tenho --show prompt para a gente conseguir verificar. Então, na prática aqui, na minha função principal, é... Eu me conecto com o banco de dados, chamo o modelo da OpenAI, tá? E agora sim eu vou chamar o modelo, entende? Agora sim eu estou fazendo a chamada do LLM. Então, eu estou pegando o meu prompt inicial, mais a pergunta do usuário, ok? E aqui é um loop, né? Que eu posso ficar fazendo várias perguntas.

**[02:35]** Mas agora o que vai acontecer? Ele busca aqui por similaridade, né? Faz a chamada agora para a IA. Então, quando você olha aqui o prompt .invoke, nesse momento, eu estou chamando o LLM. Então, pela primeira vez, entre aspas, a gente está chamando o LLM, porque antes a gente estava chamando e fazendo consulta no banco de dados. Agora aqui não. Eu estou pegando os documentos que recebi baseado nesse prompt e jogando esse prompt lá para, nesse caso, a OpenAI. para pegar esse resultado e retornar para o usuário baseado naquelas instruções. E aqui a gente pega a resposta do modelo para fazer essa chamada aqui.

**[03:21]** Então, é basicamente isso que acaba acontecendo. E aqui tem a resposta e o texto. Então, primeiro eu vou fazer uma pergunta normal e depois eu vou rodar com o menos menos prompt, só para a gente olhar. Então, Python, aqui, RegChat, eu vou perguntar. Me fale sobre o suporte P1. E agora ele vai trazer aqui para mim, olha só. O suporte P1 no plano Enterprise oferece atendimento 24 por 7 com respostas em até uma hora. Chamados classificados com P1 são considerados críticos e são relacionados imediatamente com o plantão local. Ok. Me fale do plano Enterprise. Então você vai começar a perceber que no final das contas...

**[04:12]** ele vai responder aqui para mim agora. Perceba que ele já está pegando informações do meu contexto. O plano Enterprise do FC Cloud é voltado para empresas com times grandes, alto volume. Agora, se você perceber, eu nunca treinei o meu modelo. A única coisa que eu fiz é como se fosse, na realidade, na minha opinião, é como se Reg fosse uma espécie de uma gambiarra, onde você concatena a resposta junto com a pergunta do usuário para ele responder. Então, vou dar um Ctrl C aqui para ele sair. E vou colocar aqui, menos show prompt. Eu vou fazer a pergunta novamente. Olha só. Me fale sobre o plano enterprise. E vamos ver o que foi enviado para o LLM. Então, vamos lá. Olha só que interessante. Lembra aquelas instruções iniciais? Sistema. Você é um assistente de suporte, responda isso em português. Isso a gente tinha lido. Agora aparece contexto.

**[05:07]** Documento enterprise plan .md. O título. O section, a version, o conteúdo. E aqui tem um trecho, tá? Que veio dos meus chunks, tá? Aqui eu tenho um outro cara aqui também, olha só. Enterprise, plano. Aqui, sessão, gestão de usuários de acesso. E aqui ele traz um conteúdo sobre essa parte. Aqui um outro documento de perguntas frequentes, a sessão aqui, tá vendo? E aqui tem, enterprise tem seu limite de usuários? Não. Então está trazendo informação. Billing, ou seja, está trazendo coisas desse plano em relação à parte de pagamento. Política comercial. E depois tem, acabou o conteúdo, se você perceber, tudo isso aqui é conteúdo que ele montou. Eu tenho agora humano aqui para mim e está escrito aqui a pergunta do humano.

**[05:58]** Me fale sobre o plano enterprise. E aqui eu coloquei aqui end of prompt, basicamente. E aqui tem a resposta. Então, a resposta que ele trouxe aqui para a gente. Então, no final das contas, o LLM está recebendo esse prompt aumentado para fazer a geração. E por isso que a gente fala sobre RAG, que é Retrieval. A gente pegou Augmented, onde a gente aumentou o contexto. Generation, onde a gente gerou a resposta aumentada, mas não necessariamente vindo do treinamento do modelo, mas sim... Injetada dentro do prompt do cara. Então, isso aqui é o nosso primeiro reg, assim, o mais simples, mas isso aqui, vamos dizer, já é um reg. Beleza?

---

← [Montagem do contexto e prompt final](../m06-rag/fc11-m06-a17-montagem-do-contexto-e-prompt-final.md) · [Resposta com fontes, recusa e debug](../m06-rag/fc11-m06-a19-resposta-com-fontes-recusa-e-debug.md) →
