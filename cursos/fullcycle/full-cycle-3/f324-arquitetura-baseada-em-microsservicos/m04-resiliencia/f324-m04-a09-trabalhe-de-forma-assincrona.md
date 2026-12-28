---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 9
titulo: "Trabalhe de forma assíncrona"
duracao: "04:51"
status: transcrita
conteudo_id: 9079
video_id: "21360459-405c-47c5-bc54-2acf0c109ae9"
temas: []
---

# Trabalhe de forma assíncrona

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Service Mesh](../m04-resiliencia/f324-m04-a08-service-mesh.md) · [Retry](../m04-resiliencia/f324-m04-a10-retry.md) →

## Transcrição

**[00:00]** Agora a gente vai falar de um assunto muito importante e que normalmente desenvolvedores acabam já conhecendo, mas muitos negligenciam, que é trabalhar de forma assíncrona. Então o que acontece galera, trabalhar de forma assíncrona basicamente é enviar a informação normalmente para um message broker, para um sistema apropriado de mensagens, garantir que essa mensagem chegou, para que quando um outro sistema que tenha interesse nessa mensagem estiver disponível, ele vai consumir essa mensagem.

**[00:48]** A grande sacada de a gente conseguir trabalhar de forma assíncrona é que você consegue trabalhar e receber muito, mas muito mais informações, porque se eu tiver que trabalhar totalmente de forma assíncrona, ou seja, mandando requisições diretas de A para B, e se forem muitas requisições, muitas vezes esses sistemas não podem aguentar, mas quando eu trabalho de forma assíncrona, eu consigo simplesmente receber todas as mensagens e mandar para um terceiro que vai armazenar essas mensagens, e conforme esse outro sistema, ou seja, o sistema B conseguir consumir, ele vai consumindo no tempo dele.

**[01:41]** Então trabalhar de forma assíncrona é extremamente importante, eu sei que nós desenvolvedores a gente adora fazer uma chamadinha direta, adora ali trabalhar com REST de um sistema A para B, mas chamadas assíncronas elas são interessantes, assíncronas são importantes. Aqui eu coloquei a imagem do Kafka, mas a gente tem N sistemas que trabalham como message workers, como RabbitMQ, ZeroMQ, Amazon SQS, a gente tem até mesmo o Redis que consegue trabalhar ali com PubSub, então a gente tem muita ferramenta hoje em dia que nos ajuda a trabalhar dessa forma. E uma dica para vocês, sempre, sempre, na medida do possível, trabalhe de forma assíncrona em uma arquitetura baseada em micro serviços, legal?

**[02:41]** Uma coisa interessante sempre você vai garantir, você vai evitar a perda de dados, lembra que quando a gente está falando em resiliência, a gente está falando em mitigação de riscos, a gente quer evitar perder dados, evitar perder transações, então quando você está trabalhando de forma assíncrona, você consegue mitigar muitos desses riscos, porque se um sistema estiver fora do ar, a gente vai perder informação, já de forma assíncrona, essa informação ela não é perdida, legal? Então o que acontece, sempre quando um servidor estiver online ele consegue processar, se ele reiniciar, se ele ficar fora, se ele está fazendo um deploy ou qualquer coisa desse tipo, você, ele vai poder ler depois essas informações, legal?

**[03:31]** Uma dica muito importante aqui galera, do fundo do meu coração, muitos desenvolvedores, talvez você hoje em dia já trabalhe com message broker, já trabalhe com sistema de stream de dados, mas o que eu vejo muito, vejo muito mesmo, são devs fazendo o seguinte, eles pegam um tutorial na internet de como mandar uma mensagem, aplicam e mandam a mensagem, aí outros pegam outro tutorial na internet de ver como consumir uma mensagem, vão lá e consomem, mas não entendem com profundidade o message broker, e aí você vai perceber que às vezes um único parâmetro muda completamente a forma de como o message broker vai trabalhar, e mesmo você trabalhando de forma assíncrona com o message broker, você pode perder as suas mensagens.

**[04:33]** Então uma dica que eu dou aqui do fundo do coração para vocês, entenda com maior profundidade o seu message broker, e isso vai trazer uma diferença muito, mas muito grande aí para você. Beleza? Então é isso aí.

---

← [Service Mesh](../m04-resiliencia/f324-m04-a08-service-mesh.md) · [Retry](../m04-resiliencia/f324-m04-a10-retry.md) →
