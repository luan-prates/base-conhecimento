---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Monitoramento & Observabilidade"
aula: 2
titulo: "Four Golden Signals"
duracao: "09:23"
status: transcrita
conteudo_id: 18534
video_id: "077670ea-a7a7-4d3e-80bd-920be21076e4"
temas: []
---

# Four Golden Signals

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Monitoramento & Observabilidade](fc15-m04-monitoramento-observabilidade.md)

← [Introdução](../m04-monitoramento-observabilidade/fc15-m04-a01-introducao.md) · [Reutilização de Skill](../m04-monitoramento-observabilidade/fc15-m04-a03-reutilizacao-de-skill.md) →

## Transcrição

**[00:00]** A gente vai falar agora do For Guided Signals, que é definido pelo Google SRE. Bacana? Então, o Google SRE, ele define quatro sinais fundamentais para que todo serviço deve ser monitorado. Então, a gente tem esses quatro sinais. Então, basicamente, eu digo, todo serviço, sem exceção, tem que ter os quatro sinais. Latência, Traffic, Errors e Saturation. Ok? O que é a latência? Tempo de resposta. Então, é um tempo de resposta do serviço. A média é mais ou menos ali mentirosa, né? Porque se 99 % dos requests respondem em 10 milissegundos, 1 % responde em 1 milissegundo, a média parece ok. Por isso, precisamos de percentis, tá?

**[00:49]** Então, não necessariamente a gente vai medir sempre desse jeito. Então, a gente vai ter percentis. Então, a gente vai ter uma mediana. que é a P50, a gente vai ter a principalidade, que é a P99, que captura os 1 % mais lento ali, que vai conseguir mostrar para a gente onde está lento, justamente onde os problemas estão escondidos. E se alguém falar em latência, pergunta -se latência em que percentil. Então a gente vai definir ali por percentil. O tráfego. que é a demanda sobre o sistema. Então vai falar quanto request por segunda, quantas conexões estão ativas, qual o troubleshoot e assim por diante. Então isso vai dizer quanto o sistema está sendo usado e nos ajudar a planejar a capacidade, ou seja, escala de serviço, escala de infraestrutura e assim por diante.

**[01:38]** Se o tráfego dobrou de uma hora para outra, a latência e a saturação provavelmente vão ser afetadas. Então imagine uma empresa que mexe com e -commerce. Está no período de alguma festa, alguma coisa que vai receber uma quantidade de conexão maior do que o normal. Então, provavelmente o tráfego que vai receber esse serviço vai aumentar bastante. Então, a gente vai conseguir pegar nesse cara. Legal? Então, o tráfego a gente mede assim. Quantidade de demanda no sistema. Aí a gente consegue planejar a escala e etc. Beleza? Os erros. que é simplesmente a taxa de request que falhou, tá? Então, a gente tem uma SLI ali de 500 rate e um SLO de errors rate, que é de 0 ,01%, ou seja, as minhas requisições só podem falar em 0 ,1 % das vezes que elas forem chamadas.

**[02:37]** Claro que a gente ainda entra lá na parte de... De definição ali do percentil, tá? Também cabe aqui. Ok? Então, por essa taxa corresponder a erros 500, taxa de timeout, taxa de erro de negócio e assim por diante. Você consegue colocar vários tipos aí. Aqui a pergunta é simples. A cada 100 requests, quantos falharam? Aí a gente tem que olhar isso. Se a taxa de erro está em 0 ,1%, nosso SLO é de 99 ,9 % de sucesso. Está em risco. Então aqui a gente vai definir essa parte de erros. A saturação é o quão cheio o sistema está. CPU está em 80%, memória em 90%, connection pool 95%. Então são os sinais que o sistema está perto do limite.

**[03:29]** Então é a saturation, onde a gente vai olhar se o sistema está no limite da operação dele. Então a saturação é o sinal... mais importante. Então, a gente consegue ver quando o sistema está para falhar a infraestrutura. Então, a saturação ali que ajuda a gente. Então, antecipar problemas antes dos incidentes virem de fato. Se a saturação está subindo, você pode agir com antecedência, aumentando a infraestrutura, aumentando a capacidade do sistema e assim por diante para evitar um erro. A gente vai evitar de cair em um erro aqui. Tá bom? Então, cada um desses sinais vira um SLI, que vira um SLO com target, o target nosso aqui é o nosso limite de falha, ok?

**[04:17]** Então, por exemplo, latência de P99 menor que 500 milissegundos, taxa de erros menor que 0,1%, a saturação do CPU abaixo de 80%, ok? A skill do módulo 2, a skill 2, desculpa, do módulo 1, faz essa tradução automaticamente. Legal? Então a gente vai tentar usar a skill aqui de novo para mostrar para vocês. Que é a descrição do serviço para SLI mapeado em golden signals até o SLO com target. Ok? Então esses são os forgotten signals aí para a gente fazer o monitoramento efetivo dos nossos serviços. Ok? Está até escrito aqui que as skills, mapeamento e SLO do módulo 1 automatizam essa tradução.

**[05:06]** Combinado? Então, façam um estudo também sobre, se aprofundem mais sobre esse assunto, que é bastante interessante para a parte de SRE. Vamos para o próximo aqui, que é o Error Budget, derivado do SLO. Legal? Então, o Error Budget é um conceito simples, mas é transformador para a forma de como um time opera. Então, ele é muito importante como um time vai operar. Então, vamos calcular aqui o nosso Error Budget. 9%, ok? De disponibilidade em um mês, 30 dias. E o error budget é de 0,1%, ou seja, 43,2 minutos por mês eu posso ficar indisponível, tá bom? Então basicamente é, a gente tem 43 minutos ali pra gente ficar disponível e se violar isso, a gente viola essa ali, ok?

**[06:01]** Se a gente olhar no dia a dia, a gente, são apenas 8, 64 segundos por dia que o sistema pode ficar indisponível. É um SLO bem agressivo. Então, é uma definição bem agressiva esse SLO. Então, o sistema tem que ter muita resiliência para operar. E para que serve o budget na prática? O erro budget na prática? Então, a gente consegue tomar três decisões fundamentais para ele. Primeiro, decidir se podemos fazer um deploy. Se o erro budget está ok, beleza. Podemos fazer um deploy, podemos arriscar um deploy no ambiente de produção, porque a gente está com um budget sobrando.

**[06:47]** Legal? O budget quase gasto. Então, a gente ali já, desse tempo de 43 minutos, A gente já gastou, imagina, 30 minutos desse tempo e a gente já ficou indisponível dentro do mês. Então, beleza. Entre freezing. Não faz nenhum deploy dentro desse mês. Porque o nosso SLO já está quase sendo atingido. E a gente pode perder meta com isso aí. Legal? Então a gente consegue definir. Então a gente consegue, através do SLO, do erro budget com o SLO, a gente consegue planejar o que a gente vai fazer ali de deploy. Beleza. Essa parte de deploy eu acho que ficou entendida. O segundo, para alertar. Se a gente tem 50% do erro budget gasto, ou seja, Ali a gente tem 43 minutos, se a gente tem 21, 22 minutos gastos do erro budget, a gente pode gerar um alerta com isso e começar a investigar onde está falhando.

**[07:51]** Então, o que está acontecendo aqui para gerar tanta falha? Legal? Então, atingiu 100%? Incidente. Bater o SLO ali, você gera um incidente, prioridade máxima para resolver o problema. Legal? E o terceiro é a gente conseguir equilibrar a inovação versus a estabilidade. Então, queremos colocar coisas novas, etc., inovar um aplicativo, inovar uma API e assim por diante, vamos sempre olhar a parte do erro budget ali. Por quê, tá? Porque se você vai lá, inova e derruba a sua aplicação, aí já está contando o tempo ali que você tem de 43 minutos, tá? Lembrando que esse 43 minutos é um exemplo, tá? Seu erro, e aí que está bem agressivo. Então, essa ali é de 99,9%.

**[08:39]** Você poderia colocar 99, você teria 1%. Teria um tempo a mais ali, pensando na quantidade de tempo disponível para você ficar indisponível ali, tá? O tempo disponível para ficar indisponível. Então, basicamente, com o erro budget ali, você consegue calcular como que você vai fazer todas essas partes. E com a AI, a gente consegue mapear SLI e SLO e calcular o erro budget em segundos, tá? Então, o que antes levava reuniões, planilhas, etc., para fazer a cálculo, a gente pode conseguir criar um prompt bem estruturado que vai ajudar a gente a definir esse erro budget. Ok?

---

← [Introdução](../m04-monitoramento-observabilidade/fc15-m04-a01-introducao.md) · [Reutilização de Skill](../m04-monitoramento-observabilidade/fc15-m04-a03-reutilizacao-de-skill.md) →
