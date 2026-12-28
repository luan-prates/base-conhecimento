---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "RabbitMQ"
aula: 28
titulo: "Teste de unidade para o filter de reprocessamento de mensagens"
duracao: "09:14"
status: transcrita
conteudo_id: 12201
video_id: "51ae3a49-027f-4677-bfb1-b62f5fb85621"
temas: []
---

# Teste de unidade para o filter de reprocessamento de mensagens

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [RabbitMQ](f344-m26-rabbitmq.md)

← [Corrigindo erro de criação da dead letter queue](../m26-rabbitmq/f344-m26-a27-corrigindo-erro-de-criacao-da-dead-letter-queue.md) · [Teste de integração para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a29-teste-de-integracao-para-o-filter-de.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui no nosso CodeFlix, assistindo o catálogo. Agora, vamos testar aquele exception filter, né? É muito importante que ele esteja, de fato, funcionando. Então, a gente pode criar ali o teste de unidade, o teste de integração. Eu já fiz aqui o teste de unidade. E o teste de integração nós vamos fazer juntos. Eu vou até colocar aqui, unit test. Eu coloquei ele dentro da pastinha, já tem uma pastinha ali para ele, então está ali. Para poder fazer o teste de unidade nesse cara, não preciso me importar com decorator, com injeção de dependência, eu poderia fazer apenas um nil e passar ali uma instância de um amq pelido e, obviamente, mockado.

**[00:49]** Mas eu acabei fazendo aqui, isso que eu gosto de fazer às vezes nos testes, eu crio um módulo fake, passando o exception filter como serviço e aqui provendo o que eu quero mockar, fazendo o use value ali do publish.fn, que a única coisa que a gente está usando dele aqui embaixo é o publish, né? Beleza. Então, posso ter ali um teste se ele está definido. Aí vem o teste do nosso cat e a primeira coisa que eu quero ver é se ele não deveria fazer o retry se eu não tenho, se o erro is not, is non-retryable.

**[01:38]** Ele não deveria reprocessar o erro se ele não é um retryable, que é essa palavra que a gente acabou criando aqui para poder ficar fácil de entender. Então, olha só o arco desse teste. Está sendo feito o mock aqui do host, porque o host é um parâmetro importante, logo aqui no começo, verifica-se se o type é rmq. Então, estou fazendo aqui... Na verdade, isso aqui a gente nem... Poderia até fazer um expect dele aqui, né? É bom colocar um fn aqui embaixo.

**[02:27]** Poderia até... A primeira coisa que eu vou fazer é se host.gettype foi chamado. Se a gente está colocando aqui o mock, ou se não, coloca o valor padrão, uma função que retorna o rmq. Quando a gente quer ver se esse switch aqui, na verdade, está sendo utilizado... Estou fazendo um shouldRetry. Na verdade, essa partezinha aqui não deveria nem ter, nem precisa, porque ela não é necessária.

**[03:19]** É bom que ela não esteja presente, porque aí, se acontecer alguma coisa e ela ser executada, deveria dar um erro, né? Então, eu delimito aqui um erro, que é um erro que é não recuperável, não reprocessável, e passo o erro para o cat com o host dessa maneira. Então, o gettype tem que ser chamado, o result tem que ser um NEC com req e false, e o switch.grpc... Na verdade, eu deixei ele aqui em cima, porque ele não pode ter sido chamado, né? Poderia colocar só um getfn mesmo? Não precisa nem de fazer mais nada, pode ficar mais simples. É importante ver se ele não passou daqui, porque se ele passar, ele vai chamar o switch.grpc.

**[04:05]** Então, esse aqui é o nosso primeiro teste. Agora, eu deveria retentar se o erro isRetryable e o retryCount é menor que o máximo de retentativas. Então, vai ser o mesmo arco aqui. Eu tenho o gettype que retorna o rmq. Inclusive, eu posso chegar aqui e fazer um expect do host gettype que foi chamado. E aí, nós vamos pegar o switch.grpc e retornar o objeto, porque ele vai ter que acessar aqui o contexto. E aí, do contexto, eu estou fazendo um mock da mensagem, das informações, porque a mensagem tem muita coisa.

**[04:56]** Eu quero colocar dentro dela as propriedades com os headers, e eu disse porque vai ter a routing key e o conteúdo da mensagem ao buffer, que é o que a gente acaba trabalhando. E, obviamente, esse host não é totalmente um arguments.host, então, a gente está colocando aqui justamente para poder fazer a conversão. Então, eu passo para cá, eu tenho que ver se o gettype foi chamado. Aí, como eu estou passando o xretrycount igual a 1, ele vai tentar republicar novamente. Então, o meu objetivo é ver se ele vai chegar aqui, se ele faz o publish, se o publish é chamado.

**[05:45]** Inclusive, eu posso até abstrair essa linha, porque isso já é feito aqui. Se ele vai ser chamado com a exchange em questão, passando a routing key que foi definida aqui como test, se é um buffer frontest também, que é o conteúdo da mensagem, o correlationId que eu não coloquei aqui, que vai ser um defined, e aí, se o retrycount é igual a 2, e se o xdelay é igual a 5000, que é os 5 segundos, que é definido aqui. Então, ao chegar aqui no publish e ver se os parâmetros estão sendo passados corretos, já é o suficiente. Eu até poderia, uma coisa que eu não fiz aqui, que seria mais um teste, mais uma alternativa para poder fazer uma boa verificação, testar de forma separada, o shouldRetry, o retry também, que a gente garante, de fato, que o comportamento está mais correto ainda.

**[06:50]** Aí eu fiz aqui um outro teste, que ele não deveria retentar se o erro retryable e o retrycount é maior que o número de retentativas. Na verdade, ele pode ser maior ou igual, não necessariamente maior. Então, aqui a gente faz o mesmo arco, com o xretrycount, eu tenho que ter retornado aqui um NEC falso. E até seria interessante, antes, verificar se ele acabou de, se ele executou o switch, o gRPC, o haveBeCount, porque se ele fez essa execução, significa que ele passou aqui dos erros que não são retentáveis.

**[07:41]** Então, ele chegou aqui e ele acabou fazendo, na verdade, até o retry, seria interessante a gente fazer uma avaliação. Então, vamos colocar aqui um retrySpy. Vou pegar o próprio filter aqui e vamos colocar um SM para ele não chiar. Então, eu tenho que ter executado também o retry. Na verdade, ele tem que ter executado o retry. Ou melhor, não, né? Ao contrário, aqui, ele não tem que ter executado o retry. É, tá certo, ele tem que ter executado o show do retry e o retry não.

**[08:29]** Então, o teste estava correto. Eu estou errado, porque se o tryCount é 3 ou maior que 3, ele vai parar aqui no if e vai vir para cá. Então, a gente viu que ele não veio para cá. Então, esses comportamentos nossos são essenciais. Se eu não tiver isso aqui devidamente garantido, o meu reprocessamento não vai acontecer. Inclusive, aqui vai virar uma zona que a gente depois vai perder totalmente o controle. Então, testes de unidade são muito importantes aqui. Show de bola, pessoal. Então, criamos isso aqui e na próxima aula a gente fecha com o teste de integração. Então, é isso aí e até a próxima.

---

← [Corrigindo erro de criação da dead letter queue](../m26-rabbitmq/f344-m26-a27-corrigindo-erro-de-criacao-da-dead-letter-queue.md) · [Teste de integração para o filter de reprocessamento de mensagens](../m26-rabbitmq/f344-m26-a29-teste-de-integracao-para-o-filter-de.md) →
