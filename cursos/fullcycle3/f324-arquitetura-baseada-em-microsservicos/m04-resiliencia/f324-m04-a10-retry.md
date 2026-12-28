---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Resiliência"
aula: 10
titulo: "Retry"
duracao: "06:34"
status: transcrita
conteudo_id: 9080
video_id: "26e56aa1-d049-4ceb-a762-26f5ae7344f2"
temas: []
---

# Retry

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Resiliência](f324-m04-resiliencia.md)

← [Trabalhe de forma assíncrona](../m04-resiliencia/f324-m04-a09-trabalhe-de-forma-assincrona.md) · [Garantias de entrega](../m04-resiliencia/f324-m04-a11-garantias-de-entrega.md) →

## Transcrição

**[00:00]** E agora, meu povo, a gente vai falar sobre garantias de entrega, ou seja, retries. O que acontece, meu povo, é o seguinte, normalmente para garantir resiliência, para garantir que a gente consegue, por exemplo, concluir uma requisição, então vamos imaginar que eu tenho um sistema mandando uma mensagem de A para B, e o B não responde, normalmente o que a gente faz, a gente faz um retry, ou seja, a gente tenta novamente essa requisição. Muitos DEVs, o que eles acabam fazendo, tem bibliotecas que implementam o retry automaticamente, então quando eles fazem um GET, um POST, se ele não consegue receber a requisição, o sistema vai tentando novamente.

**[00:54]** E o que acontece, eu queria que vocês pensassem bem, aqui a gente tem um gráfico, esse gráfico aqui tem no eixo Y a quantidade de chamadas, e no eixo X a quantidade de clients que vão trabalhar mandando mensagem. Agora eu queria que você pensasse em uma coisa aqui comigo, vou imaginar que eu mandei uma requisição para o servidor A, aí o que acontece, o servidor A não me responde, aí eu faço um retry daqui um segundo, novamente para o servidor A, e o A não responde, porém eu não sou o único tentando mandar mensagem para o sistema A, tem o Pedrinho, o Zezinho, o Luizinho, e o que acontece, esses caras, eles estão fazendo igualzinho a mim, eles mandam uma mensagem, não dá certo, daqui um segundo eles mandam outra mensagem.

**[02:05]** Então se você perceber, esse retry que a gente está fazendo, ele praticamente não resolve muito a vida, porque se nesse momento o servidor está fora, e eu faço um retry, e todo mundo faz um retry junto, ele vai continuar fora, esse aí é um grande ponto, e isso aí a gente chama de chamadas lineares sem backoff. Agora olha só que interessante, muitos caras eles falam o seguinte, vamos trabalhar com algo chamado de Exponential Backoff, basicamente esse retry que a gente faz, a gente faz ele de forma exponencial, como assim, eu mando uma mensagem, e aí o servidor não responde, aí passa um segundo, eu mando outra mensagem e o servidor não responde, quantas mensagens eu já mandei, duas, então agora a minha próxima mensagem vai ser daqui dois segundos, e depois daqui oito, ou dezesseis, ou seja, exponencialmente, ou seja, eu já não mando de forma linear, eu vou mandando de forma exponencial, para dar mais tempo ainda do servidor se recuperar.

**[03:33]** Aqui se você perceber, ele vai conseguir responder mais requisições para mais clientes com menos chamadas, somente pelo fato de a gente trabalhar de forma exponencial nas chamadas. Mas novamente pessoal, o lance é o seguinte, você não é o único que pensou em trabalhar de forma exponencial, apesar de melhorar um pouco, ainda a gente tem um problema bem grande, então é por conta disso que a gente tem uma terceira opção, e essa terceira opção normalmente é bem utilizada hoje em dia, e eu queria que vocês verificassem nas bibliotecas que vocês trabalham para fazer o retry, que é o retry exponencial com jitter, o que isso significa?

**[04:36]** O jitter é um ruído, basicamente, para mudar um pouco essa informação, então vamos imaginar o seguinte, eu mando uma requisição, quando eu mando novamente, daqui um segundo, eu mando um segundo mais um número randômico, então eu mandei um número randômico agora, e outra pessoa quando mandou, mandou outro número randômico, então a chance de a gente mandar a requisição exatamente no mesmo tempo é muito menor, então essa aí é uma saída de você dar uma embaralhada nos tempos de chamada, para evitar que esses tempos de chamada sejam exatamente iguais na hora que diversas pessoas estão fazendo as solicitações, então isso aí é muito mais bacana, olha só, se você perceber, existem algumas variações aqui de jitter, mas se você perceber, deixa eu pegar até meu mouse aqui, aqui é linear, aqui é somente exponencial, e aqui é a gente trabalhando com jitter, ou seja, a gente teve que fazer muito menos chamadas, para responder muito mais clientes, sendo que aqui a gente teve que fazer muitas chamadas, simplesmente por um embaralhamento ali, então todas as vezes que você for pensar em políticas de retry, pensem em retry exponencial com jitter, isso aí vai te ajudar muito mais, e normalmente vai evitar que você faça chamadas exatamente

**[06:24]** em instantes que os outros devs estão fazendo em outros sistemas, beleza? Um grande abraço e até o nosso próximo vídeo.

---

← [Trabalhe de forma assíncrona](../m04-resiliencia/f324-m04-a09-trabalhe-de-forma-assincrona.md) · [Garantias de entrega](../m04-resiliencia/f324-m04-a11-garantias-de-entrega.md) →
