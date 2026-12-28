---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 16
titulo: "ACK vs NACK vs UNACKED"
duracao: "10:31"
status: transcrita
conteudo_id: 12189
video_id: "d26c0a86-94f2-4f47-a450-a3b434fb7132"
temas: []
---

# ACK vs NACK vs UNACKED

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Validação de dados no consumidor](../m26-rabbitmq/f344-m26-a15-validacao-de-dados-no-consumidor.md) · [Terminando regra de negócio de completar o video](../m26-rabbitmq/f344-m26-a17-terminando-regra-de-negocio-de-completar-o-video.md) →

## Transcrição

**[00:00]** Salve das belezas, continuamos aqui no nosso CodeFix, nosso admin do catálogo. Depois de a gente ter feito ali o tratamento de erros, ter brincado aí com um pouquinho com o Revit MQ, eu queria esclarecer nessa aula o comportamento padrão que é feito ali com a mensagem na lib que nós estamos utilizando. E essa história de unnecked, neck, eck, enfim, tudo isso pode ser um pouco confuso e é importante que a gente entenda o que cada coisa significa para saber, de fato, manusear as mensagens corretamente. Então, vamos lá. Eu fiz até um comportamento absurdo aqui na minha aplicação, vou até parar, fazendo o ctrl-c, a gente pode até colocar aqui uma colinha, vamos colocar assim, Revit MQ.markdown.

**[00:57]** Então nós temos o ECK, o NECK, e o UNNECKED. Então nesse sistema de filas que nós temos, toda vez que um consumidor recebe ali a mensagem, ele vai lidar, vai fazer alguma coisa com ela e tudo mais, e aí ele tem que informar um desses dois. Porque, vamos colocar assim, não é obrigado, mas seria bom que ele fizesse isso. O Acknowledgement, que é um conceito inclusive usado em rede, que é uma resposta que você acaba dando lá para quem enviou, que está ok, você recebeu.

**[01:45]** Então nesse caso do nosso consumidor, é ele avisando para o Revit MQ que está tudo certo, ele recebeu, conseguiu processar a mensagem, então a mensagem é descartada. O Revit MQ não fica armazenando ela, ele remove ela da fila. Isso aqui é o normal, mas claro que nós vamos ter aqui o NOT Acknowledgement, que aí nós temos dois comportamentos, mas quando eu estou falando aqui que eu não consegui fazer o ECK, pode ser por vários motivos, mas eu estou falando lá para o Revit MQ que não deu certo.

**[02:36]** Isso que é importante, porque depois eu posso ter relatórios ali de quantas mensagens que estão tendo NEC, quantas estão tendo ECK, e isso muda, vamos supor que para um determinado contexto de projeto esteja tendo muitos NEC, isso pode ser muito ruim, então é muito importante saber quando você faz um ou quando você faz outro, mas quando eu faço um NEC eu tenho dois comportamentos, eu posso enfileirar a mensagem ou descartá-la, tenho dois modos de NEC.

**[03:23]** Então eu falo para o Revit MQ, olha, não deu certo, enfileira, então o Revit MQ pega a sua mensagem, coloca ela na fila de novo, ela vai ficar, ela é reenfileirada para ser consumida, dependendo do número de mensagens que você tem ali na fila, ela pode ser consumida instante depois, mas eu posso fazer o comportamento do NEC habitual que é o descarte, então fiz um NEC, o Revit MQ tá, beleza, vou remover essa mensagem da fila, nunca mais ela vai estar lá, tá, e esse unnecked, que é o que está aqui no painel do Revit MQ, significa que são mensagens que já estão lá sobre o domínio do consumidor, porque não é enviado só uma mensagem de cada vez, inclusive tem a configuração do prefetch, eu posso enviar 20, 30, 100, 500, 1000 mensagens de uma vez lá para o consumidor, tem esse buffer de mensagens lá, ele vai processando, então esse unnecked aqui significa, eu gosto de chamar que é o limbo, as mensagens foram para lá, elas podem ser muito bem processadas com o NEC ou com o NEC, mas enquanto elas estiverem presentes aqui, elas ficam ali no estado que não aconteceu nada com elas, elas estão presas, mas aí pode acontecer um comportamento com o consumidor, isso também é muito comum, que o consumidor vai processar aconteceu ali alguma coisa que ele não fez em um dos dois, e tá continuando a processar

**[05:10]** outras mensagens, então essas mensagens que a gente não fez nem o ECK nem o NEC, elas ficam lá no limbo, não vai acontecer nada, não vai reconsumir elas novamente, aí nesse caso, para poder sair do limbo, eu mato meu consumidor e inicio ele de novo, que aí elas voltam para a ready, e aí elas vão ser consumidas novamente, por isso que a gente tem que sempre tentar ao máximo fazer um ECK ou um NEC, para ter mais essa assertividade, mas muitas vezes isso não é possível, nem é por culpa às vezes do consumidor ou do ReptiumEQ, é porque nós estamos utilizando o ready, ready é muito falho, o ReptiumEQ pode mandar essas mensagens para o consumidor, mas elas não chegaram lá, e aí elas são movidas aqui para o unnecked, e aí enfim, tem que sempre ter um monitoramento disso para saber mensagens que ainda não foram confirmadas, agora sobre o comportamento padrão aqui que a gente tem, eu peguei o que tinha na última aula que nós estávamos circulando isso aqui com o try catch, colocando um console erro para poder mostrar o erro, o comportamento padrão da Lib é fazer um ECK, sem fazer nada aqui, você fez um processamento que não resulte em uma exceção, ele vai lá e fala para o ReptiumEQ, opa está ok, então a mensagem é removida da fila, mas quando acontece um erro igual esse aqui, eu acabei

**[06:55]** colocando um console log lá no random message, só para a gente poder ter noção de onde que isso está, se você quiser brincar aí na sua máquina também, que é nest-reptiumq-connect1.js, esse método aqui que acaba recebendo ali a mensagem do channel consume, então eu fiz um random message, o que vai acontecer agora se eu não tiver o try catch e eu tentar consumir essa mensagem inválida, ele está aqui infinitamente, está vendo o meu scroll jogado lá para baixo, ele está infinitamente tentando consumir essa mensagem, porque a Lib por padrão está fazendo um NEC requeue, ou seja, ele nega e pede para o ReptiumEQ mandar a mensagem de volta para a fila, e ela está sendo consumida rápido porque não tem mais nada, mas aí que eu tenho que tomar o devido cuidado, porque quando eu olho para cá, esse comportamento muito rápido né, ela está sendo feito o requeue, mas ela não sai aqui do unnecked, porque toda hora ela nega, volta, nega, volta, então ela acaba ficando aqui nesse unnecked, eu consegui resolver isso como? Vamos ver o comportamento aqui, se eu faço um stop, estava sendo feito o unnecked, mas aqui no painel estava sendo, estava mostrando como preso, então às vezes a informação que está aqui no painel não significa que a mensagem ficou totalmente perdida lá, pode ser a sua aplicação dando NEC, NELO o tempo

**[08:36]** inteiro e é mostrado dessa forma aqui, olha só, ela voltou para ready, se eu rodar de novo aí ela vai ficar presa, porque eu não estou fazendo nada com ela, mas esse aqui é o comportamento padrão né, o requeue, inclusive eu acho que tem, vou tirar essa mensagem daqui, requeue, tem uma parte aqui, eu acho que é essa partezinha aqui, né, aqui ó, esse é o que a gente está usando o decorator do subscribe, o comportamento padrão é o requeue, essas aqui são configurações que a gente pode passar lá para o modo do ReptMQ da Lib, você pode colocar essa configuração lá como um não requeue, tá, tem esse tipo aqui que você acessa aí o N1 já com as informações, ele organiza ali na hora de fazer o ECH, o NEC, NEC com requeue, sem requeue e tudo mais, você pode fazer lá um comportamento para todos os consumidores, mas aqui também eu posso colocar o erro, tá, aqui ó, inclusive tem um método aqui como que eu vou definir o erro e tem também o outro que eu consigo fazer um tratamento mais específico, você pode dar uma olhada na documentação, tá, mas a ideia que a gente tem que ter é sempre vamos capturar todas as exceções que tiverem aqui e vamos fazer o possível para sempre ter esse ECH, o NEC e evitar que as nossas

**[10:19]** mensagens caiam ali no Lib, então acho que essa aula fica bem esclarecedora para a gente poder saber a diferença, então vamos evoluindo aqui na nossa saga, é isso aí e até a próxima.

---

← [Validação de dados no consumidor](../m26-rabbitmq/f344-m26-a15-validacao-de-dados-no-consumidor.md) · [Terminando regra de negócio de completar o video](../m26-rabbitmq/f344-m26-a17-terminando-regra-de-negocio-de-completar-o-video.md) →
