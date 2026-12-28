---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Observabilidade"
aula: 4
titulo: "Instrumentando o pipeline com OpenTelemetry"
duracao: "07:38"
status: transcrita
conteudo_id: 18751
video_id: "fa02167e-94c0-4709-8582-29c4c3f7416b"
temas: []
---

# Instrumentando o pipeline com OpenTelemetry

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Observabilidade](fc11-m07-observabilidade.md)

← [OpenTelemetry como padrão e não como destino](../m07-observabilidade/fc11-m07-a03-opentelemetry-como-padrao-e-nao-como-destino.md) · [Instrumentando o pipeline com OpenTelemetry - PT2](../m07-observabilidade/fc11-m07-a05-instrumentando-o-pipeline-com-opentelemetry-pt2.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos colocar aqui um pouco a mão na massa e eu quero mostrar para vocês essa implementação na realidade de trás para frente para a gente entender o que está acontecendo. Então o negócio é o seguinte, eu vou colocar aqui o nosso RegChat que a gente tinha aqui com o debug habilitado. E eu vou colocar uma pergunta igual nos dois exemplos no final das contas. Aqui é, qual é a SLA para incidentes P1 no plano Enterprise? Então, vou dar um Enter aqui. E aqui a gente tem que pegar todo o debug de tudo que aconteceu ali na aplicação, que é o que a gente já tinha antes, tá? Então, o que acontece aqui? Deixa eu voltar aqui para o debug para a gente entender até aqui em cima onde que as coisas aconteceram, né? Então, o que acontece é o seguinte, qual é o incidente?

**[00:46]** Então, ele mostra aqui que ele passou por algumas etapas, né? Ele teve aqui o query plan, ele teve o que ele recebeu aqui de retrieval, né? Dos chunks. Depois disso... ele teve, vamos lá, ele teve o que ele selecionou, depois ele tem aqui a parte do pipeline em si. Então, o pipeline ele teve planejamento, o retrieval, o re -ranking e o answer generation. Esses caras aqui para trazer o tempo todo que ele demorou para a utilização, qual foi o modelo utilizado e aqui a nossa resposta. Então, isso aqui é o que a gente tinha e esses dados aqui, no final das contas, são os dados que a gente estava trabalhando. Então, o que eu vou fazer agora aqui, tá? Deixa eu coisar. Eu tenho a variável de ambiente nova aqui no meio dessa história.

**[01:37]** Deixa eu aumentar aqui para você não ver a minha chave da OpenAI. Aqui. E se você perceber, eu tenho uma variável aqui que está escrito Observability Enabled, tá? E aqui eu vou colocar como True. Uma vez que eu coloque esse cara aqui como True, o que vai acontecer? Eu vou... executar o mesmo chat, a mesma aplicação, mas agora você vai perceber que a gente vai receber a resposta, na realidade, do que está acontecendo ali com o OpenTelemetry no terminal, no chat também, porque é o mecanismo que eu coloquei aqui para exportar. Então eu vou dar um Enter aqui. e agora a gente vai começar a ver outras informações que a gente não tinha, que são as informações ali de telemetria que a gente acabou colocando, tá? Então, vamos lá, deixa eu voltar aqui, tudo que a gente tinha lá pra cima, mas eu quero chegar nesse JSON gigante que a gente vai ter agora em cada parte, tá? E é aqui que eu quero mostrar aqui pra vocês, vamos lá. Então, o que que acontece? Qual é a SLA de incidente?

**[02:43]** Então, primeira coisa, ele tá pegando aqui, né, o pedaço, né, daquilo que ele vai transformar nesses nossos tracings. Então, olha só que interessante. Então, eu tenho aí .reg.queryplanning. Então, ele está pegando esse query planning e ele está gerando isso aqui dentro de um contexto, Gerando um Trace ID. O que isso significa? O Trace ID é o ID que, no final das contas, vai estar presente em todos os tracings. Ou seja, para eu saber que dentro daquela requisição, eu tenho os pedaços dela, que nesse caso são os nossos spans, né? E todos esses spans, eles fazem parte do mesmo Trace ID para a gente conseguir agrupar. Então, se você olhar aqui, eu tenho um span, aqui que ele foi gerado, né? E o Trace State aqui está em branco.

**[03:34]** Agora, se você olhar aqui, que é o que eu quero que você preste atenção, é o seguinte. Tem dados aqui de quem é o pai, o tempo de início, o tempo de final, mas eu acho que o ponto mais importante aqui que você olha é o seguinte. Lembra que a gente falou? A gente tem o Trace, a gente tem o Span, e dentro do Span tem atributos, que são as informações que vão nos ajudar a entender o que estava acontecendo para a gente conseguir rastrear. E nesse caso de atributos, ele colocou aqui, AppNormalizedQuestions66, AppDocs, que são informações que a gente tinha, Enterprise, os termos exatos, NeedClarificationFalse, e AppQuery aqui para a gente, em milissegundos, quanto tempo ele demorou. E aqui ele tem o resource, ou seja, outros atributos que vêm junto aqui no meio da história.

**[04:22]** Ou seja, quais são os recursos que foram utilizados para isso? Então, teve a telemetria, o SDK foi com Python, o nome do SDK foi do OpenTelemetry, a versão, o Service Instance ID e aqui o nome do Service Name aqui para a gente. Então, se você perceber, eu tenho um span, que é um pedaço criado de um Trace completo, tá? E esse aqui é uma etapa desse span, que é o Query Planning. Se eu continuar descendo, você vai ver agora que eu tenho outro cara, que é o Reg Retrieval, tá? E aqui, ó, ele vai ter o mesmo Trace ID, mas o Span ID é diferente. E agora você vai ver o quê? Que nós vamos ter aqui os atributos. Então, ó, quantos chunks teve, quais são os filtros que foram utilizados e quanto tempo ele demorou para o Retrieval.

**[05:13]** Os atributos, o resource, aqui praticamente ficou a mesma coisa. Então, se você perceber, o que está diferenciando uma etapa da outra aqui para a gente conseguir rastrear, no final das contas, são esses atributos e o nome do span, ou seja, o nome daquele momento que a gente estava no software. Lembrando que quem define isso somos nós. Então, quando a gente for olhar o código fonte, você vai perceber exatamente isso. Existem ferramentas com OpenTelemetry que você tem a instrumentação automática que ele tenta pegar coisas padrão que a linguagem coloca. No nosso caso, a gente está fazendo isso de forma intencional. Então, vamos lá. Eu tenho aqui ai .reg .reranking. E aí, quando eu olhar aqui, ele gerou o mesmo Trace ID, o Span. E aqui, a gente olha atributos de re-ranking. Eu tive quatro chunks e aqui o tempo que ele demorou aqui pra mim.

**[06:02]** E aqui, por fim, eu tenho o Span de Answer Generation. Ou seja, aquele momento onde ele vai gerar a resposta. E aqui eu tenho alguns atributos. E esses atributos aqui são importantes, inclusive. GeneAI... response model, request model, etc. Eles acabam entrando já num padrão semântico que já está sendo utilizado pelo mercado. Então, esses nomes GenAI já são nomes meio que padrões, padrão para que você utilize e trabalhe no dia a dia. Então, tem request model, model usage, input tokens, output tokens, total. Teve uma resposta? Sim. Quanto tempo demorou para a geração dessa resposta? E aqui embaixo, a mesma coisa. E aí, por fim, Se você perceber, eu tenho o meu trace ID, mas agora é da minha pipeline inteira, se você perceber.

**[06:52]** E o que isso significa no final das contas? Quando eu rodo a minha pipeline, o que acontece? Eu tenho os atributos, a feature, o tenant, qual foi o produto, se teve re-ranking, se teve resposta, se precisou de clarificação, quantas sources, ele trouxe e o total de milissegundos. Então, se você perceber, ele pegou desde os pedaços pequenos até agora uma visão completa do que aconteceu. E aqui embaixo, no final das contas, é o que a gente já tinha. Mas o importante aqui é você entender que essas informações que foram geradas ali por aquele JSON foram utilizando o SDK do OpenTelemetry e a gente vai ver isso logo em seguida.

---

← [OpenTelemetry como padrão e não como destino](../m07-observabilidade/fc11-m07-a03-opentelemetry-como-padrao-e-nao-como-destino.md) · [Instrumentando o pipeline com OpenTelemetry - PT2](../m07-observabilidade/fc11-m07-a05-instrumentando-o-pipeline-com-opentelemetry-pt2.md) →
