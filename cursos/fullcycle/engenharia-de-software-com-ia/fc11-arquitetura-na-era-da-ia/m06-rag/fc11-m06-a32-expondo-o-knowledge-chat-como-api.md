---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "RAG"
aula: 32
titulo: "Expondo o Knowledge Chat como API"
duracao: "06:11"
status: transcrita
conteudo_id: 18452
video_id: "e4f134cc-29e3-4e68-b9e6-4ad493fa029a"
temas: []
---

# Expondo o Knowledge Chat como API

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [RAG](fc11-m06-rag.md)

← [Entendendo código de indexação](../m06-rag/fc11-m06-a31-entendendo-codigo-de-indexacao.md) · [Logs, tempos e resposta auditável](../m06-rag/fc11-m06-a33-logs-tempos-e-resposta-auditavel.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente está chegando meio que em um dos pontos que eu tinha falado logo no começo desse capítulo, né? Que a gente tem o nosso reg, obviamente, com todas as limitações, é um exemplo didático, mas eu também criei endpoints para que a gente consulte esse cara via API, tá? Então, eu vou mostrar isso aqui funcionando primeiro, e depois... eu mostro o código aqui para vocês que não tem nada demais. Só tem uma refatoração meio que grande que eu fiz para separar um pouquinho algumas responsabilidades. Mas vamos lá. Se eu for aqui, eu criei um arquivo chamado teste.http, que você usa o teste client aqui do VS Code. E o que acontece? Eu tenho um send request para um health check simples.

**[00:49]** Aí eu tenho chat with answer. Então, eu dou um request e ele vai perguntar. Qual é o SLA para incidentes P1 no plano Enterprise aqui para mim, tá? E nesse momento, o que acontece? Ele traz aqui a resposta, certo? SLA para incidentes no plano 1 é uma resposta de até uma hora com atendimento de 24 por 7. Tem a resposta? Sim. Needs clarification? Não. E os sources de onde veio cada uma das informações, beleza? Então é isso que eu tenho em relação a essa chamada. Agora, o que eu fiz aqui também? Eu fiz o mesmo esquema, mas pude passar um campo a mais chamado debug igual a true. Quando eu trago o debug igual a true, eu vou trazer mais respostas, mais dados ali para mim. Então, eu tenho as respostas que eu tinha antes, certo?

**[01:37]** Mas eu tenho meus objetos aqui de debug, que é o query plan. Aqui mostra a questão normalizada, os tipos de documento, o plano, os termos exatos, se need clarification, a query que foi utilizada para buscar, quais foram os filtros, como é que foi feito o filtro dentro do doc type do plano aqui, os chunks que foram resgatados. Então, ele traz todas essas opções aqui para mim na hora que eu faço essa busca. Também eu tenho uma opção que é use re-rank false. Então, se eu uso e executo aqui, ele vai fazer tudo, mas não vai usar o re-rank aqui para a gente. E eu tenho uma opção que eu vou mandar uma pergunta que é ambígua, como funciona o plano de suporte da empresa.

**[02:28]** E aí ele cai no needs clarification, porque ele pergunta, você precisa especificar qual é o plano. Então, basicamente aquilo que a gente tinha rodado, mas naquela pegada interessante. E agora, aqui, qual que é a capital da França, né? A gente tem que falar que ele não encontrou nada suficiente. Uma pergunta em branco também tem que retornar aqui o erro 400, que a pergunta não pode ser em branco. Então, se você olhar aqui, são endpoints bem simples que eu chamo e ele faz toda aquela busca ali por trás. Códigos, falando em código, tá? O que mais foi mudado aqui, de forma geral, é esse RAG pipeline. Antes, o meu reg chat, ele fazia tudo, né? Ele fazia, montava o prompt, chamava a parte do query de analisar, depois ele fazia o re-rank, depois ele chamava o modelo, ele fazia tudo. Mas como agora eu tenho, Eu posso usar ainda o chat, né? Via comando, mas ao mesmo tempo eu tenho um endpoint, então toda a parte de pipeline que faz todo esse processo, eu separei dentro de um arquivo e ele tem uma classe bem grandona aqui.

**[03:33]** Que chama o modelo, que tem o planejamento, o re-rank e a resposta. E daí ele tem um run aqui onde eu passo todos os parâmetros e basicamente tudo que a gente tinha, ele está aqui dentro de uma única classe para facilitar um pouco a nossa vida aqui. Então, tudo que a gente tinha naquele chat, RegChat, foi migrado para cá e o RegChat agora ele é pequenininho. Então, basicamente é a pergunta e ele chama o pipeline run. Passando tudo que a gente precisa e assim que funciona agora o RegChat, ele fica muito mais simples. Mesmo esquema agora aqui com a API. A API eu estou utilizando o FastAPI do Python e aqui basicamente eu tenho um módulo de chat request, que ele tem a pergunta que ele recebe, se está em debug ou se para utilizar o re-rank, tem o endpoint de health e aqui tem a chamada, então quando eu recebo a request, com as perguntas ele tem que retornar um result aqui do nosso pipeline e basicamente esse result ele vem do nosso objeto de pipeline então aqui basicamente o que ele vai fazer é pegar a pergunta e aí uma vez que ele pega a pergunta ele chama o pipeline igualzinho o nosso RegChat chamou o nosso pipeline Passando a pergunta, falando se vai usar re-rank ou não, incluindo as informações do debug caso ele queira ali.

**[05:00]** Daí ele vai retornar essa informação aqui para a gente. Então a API na realidade ficou bem simples aqui de forma geral para a gente acessar via HTTP. Funciona, mas ainda a gente tem o nosso RegChat que consegue funcionar no formato de chat e toda a nossa lógica, né? A lógica não, né? O nosso pipeline. Isso aqui é como se fosse um service que vai fazendo um monte de coisa. Ou seja, ele orquestra o processo inteiro. Ou seja, ele é a pipeline. Faz isso, faz isso, faz isso, faz isso. Então, planejar, re-rank e responder. Basicamente é isso que essa classe faz. Agora que eu tenho essa lógica, eu posso aplicar isso, sei lá, num protocolo HTTP, eu posso fazer isso com gRPC, não interessa, porque o meu pipeline está aqui dentro. Mas isso aqui era somente para a gente não ficar duplicando ali regra de negócio e tudo mais.

**[05:50]** Obviamente que a gente tem esses outros arquivos que a gente criou durante todo o processo, desde mostrar um context chat, etc. Mas isso aqui é somente para que você consiga ver uma API funcionando, chamando, utilizando. trazendo respostas ali de algo que foi feito utilizando RAG, beleza?

---

← [Entendendo código de indexação](../m06-rag/fc11-m06-a31-entendendo-codigo-de-indexacao.md) · [Logs, tempos e resposta auditável](../m06-rag/fc11-m06-a33-logs-tempos-e-resposta-auditavel.md) →
