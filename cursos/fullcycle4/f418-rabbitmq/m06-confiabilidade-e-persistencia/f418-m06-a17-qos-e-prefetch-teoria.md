---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 17
titulo: "QoS e Prefetch - Teoria"
duracao: "11:30"
status: transcrita
conteudo_id: 16085
video_id: "4373b462-81f0-4bb9-b914-0f4332131fce"
temas: []
---

# QoS e Prefetch - Teoria

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Publisher Confirms - Modo transacional](../m06-confiabilidade-e-persistencia/f418-m06-a16-publisher-confirms-modo-transacional.md) · [QoS e Prefetch - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a18-qos-e-prefetch-pratica.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o prefet, que é um assunto inclusive que já foi abordado muitas vezes durante o curso, mas agora nós vamos falar especificamente dele. O prefet faz parte de um assunto do ReptMQ que é o QoS, ou Quality of Service, que é a qualidade que o ReptMQ tem que fornecer para que os consumidores possam receber as mensagens e processá-las de forma eficiente. O objetivo é esse, a gente está armazenando as mensagens em filas para que os consumidores possam receber essas mensagens e cuidado na hora de falar isso, porque é diferente falar que os consumidores pegam as mensagens ou eles recebem.

**[00:48]** Porque dependendo de como você fala, muda o modelo e muda completamente como que é o funcionamento no manuseio dessas mensagens. Quando eu falo que os consumidores pegam, a gente fala que o modelo é um modelo de pull, que eles estão puxando as mensagens do broker. Quando eu falo que eles recebem, que é o modelo tradicional do Rapture MQ, é o modelo pushing. O Rapture MQ, na verdade, trabalha das duas formas hoje. Antes era somente com o modelo Pushing. Então, com o modelo Pushing, que é o que nós já vimos aqui durante o curso, o ReptMQ tem o controle sobre o ritmo da entrega.

**[01:39]** Então, ele acaba tendo controle também sobre o ritmo do consumo das mensagens. Fica sobre a carga dele, fica centralizado nele. Enquanto no pool o controle fica no consumidor. Nós vamos falar depois do modelo pool lá na parte de streams, mas eu não quero me concentrar nisso agora. Mas quando nós estamos falando de prefet, agora sobre o prefet, temos que ter em mente que tem que ter um manual EC envolvido. Eu não posso ter AutoEC de forma alguma, porque com AutoEC não dá para poder delimitar quantas mensagens vão para os consumidores. E qual é que no momento que ele já está entregando a mensagem, nem chegou no consumidor, está saindo da fila, ele já vai e remove essas mensagens. Ele não tem controle sobre quanto que vai para cada consumidor.

**[02:45]** Então, se eu quiser ter controle sobre quanto que vai para cada consumidor. Então, se eu quiser ter controle sobre o quanto que os consumidores vão receber de mensagens, tem que trabalhar com esse modo. Então, nós temos esses três cenários do prefet. Eu tenho um cenário que o prefet é igual a zero, que eu posso limitar ele de forma explícita ou é a forma default, se eu não faço nenhuma configuração, o prefet igual a 1 ou prefet igual a n, que eu coloquei igual a 5, mas poderia ser qualquer valor. Então, o prefet vai definir justamente quantas mensagens vão ser entregues, mas quando eu tenho esse prefet igual a zero significa que mesmo com o modo manual não temos um limite de quantas mensagens vão ser entregues aos consumidores. Se nós tivermos dois consumidores e mil mensagens, então a ideia é que ele trabalhe com o algoritmo do Raudel-Robin, fazendo uma distribuição qualitária entre os dois, mas não temos necessariamente como ter esse controle, tudo depende de como os consumidores vão consumindo, porque esse consumidor 2 pode estar mais rápido, então ele vai recebendo mais mensagens que o consumidor 1, então ele vai recebendo mais mensagens que o consumidor 1.

**[04:07]** Então acaba que ele recebe mais mensagens que o outro consumidor. Se eu tiver apenas um consumidor e mil mensagens, o ReptimeQ vai entregar as mil. Então o que acontece é que eu tenho um buffer de mensagens que representa essas bolinhas amarelas e essa azulzinha que é a mensagem que está sendo consumida no momento. Então o consumidor mantém lá um buffer, isso fica na memória RAM, de todas as próximas mensagens que ele vai consumir. Então o Reptime Cano fica entregando sempre as mensagens, então ele vai, ele entrega um bloco e você vai consumindo, vai chegando outras e ele vai entregando, mas nesse Prefet Zero eu não tenho controle.

**[05:04]** muito alto, porque se ele entrega um volume alto aqui de mensagens e os consumidores conseguem consumir, então eu consigo processar muito mais mensagens por segundo, mas em contrapartida o consumidor pode ficar sobrecarregado e eu não tenho necessariamente uma distribuição mais igualitária podendo sobrecarregar algum ou um consumidor ou alguns dos consumidores. Tem o cenário do prefet igual a 1, que nós já vimos aqui no curso, que trabalha com o modelo WorkKey. Se eu quero fazer um balanceamento para poder evitar esse carregamento, então com prefet igual a 1, nós conseguimos fazer com que os consumidores recebam uma mensagem por vez. Claro que se tiver um consumidor mais rápido, ele acaba recebendo ali numa janela de tempo mais mensagens, mas não tem um sobrecarregamento, ele não fica estrangulado, é porque ele vai ter apenas uma mensagem, eu não tenho buffer aqui não temos buffer de mensagens então nós podemos trabalhar dessa forma também e claro que a desvantagem é ter um throughput mais baixo mas para um determinado contexto pode valer a pena. Então nós temos que entender muito bem qual modelo a se trabalhar.

**[06:33]** Agora nós temos um modelo que delimita o número de mensagens. Se eu colocar um prefet igual a 5, então ele faz a distribuição, ele usa mais uma vez o round robin, na verdade ele usa sempre. Está usando aqui também no work queue, mas é que é muito simples, distribuição de 1 para cada 1. Se eu coloco 5, então ele vai distribuir 5 para o consumidor 1, 5 para o consumidor 2. Se eu tiver mais consumidores, se eu tivesse um número ímpar, um número ímpar, aí ele faria a distribuição de 2 para o consumidor 1, 2 para o consumidor 2 e 1 para o consumidor 3. É porque eu tenho um número ímpar. Mas, nesse caso, eu tenho um buffer menor, que acaba sendo ajustado de acordo com as limitações do próprio consumidor e eu tenho um throughput sob medida.

**[07:30]** Você delimita isso aqui conforme os consumidores aguentam e conforme você precisa também. Ah, eu preciso de um throughput mais alto, eu quero colocar 10, 20, a gente pode colocar valores altos aqui, pode ser 100, pode ser 200, pode ser 500, pode ser 1000, tudo vai de acordo com o que o seu consumidor suporta. Valores mais altos vai fazer com que o seu consumidor tenha que puxar mais memória. E aí você tem que fazer a observação do quanto que o seu consumidor consome de recursos mais esse buffer de mil mensagens quanto que isso agrega, tem que colocar 500 megas, tem que colocar 1 giga de memória, então você vai fazer essas configurações nos seus consumidores o prefet pode ser configurado de duas formas, por canal e por consumidor.

**[08:31]** Um canal pode consumir de várias filas, não somente de uma. Então, quando a gente está abrindo lá o channel, eu posso ter múltiplos consumidores consumindo de uma fila ou de várias filas. Se se define um prefet 10 para o canal, então independente se eu tenho esses dois consumidores atachados, plugados numa fila só. Ou se esse consumidor 2 está numa outra fila, então o prefet 10 vai limitar sempre a capturar 10 mensagens.

**[09:20]** E aí ele faz a distribuição para os consumidores. Se for da mesma fila, ele faz o Rod Robin, mas vamos supor que eu tenha aqui o consumidor 2, que está consumindo de outra fila, e esse consumidor ainda tem aqui 4 mensagens com ele, ele está consumindo uma e tem quatro mensagens. Então ele só vai pegar mais seis para o consumer 1, vai que ele consumiu todas as mensagens, então ele recebe mais seis. Então ele sempre limita compartilhado entre os consumidores. Mas o que é mais comum é configurarmos por consumidor. Então se eu tenho um prefetch de 10, não importando ali no canal, se eu tenho dois consumidores taxados em uma fila, ou se eu tenho um consumidor plugado em outra fila.

**[10:17]** Quando eu estou falando aqui no caso desses consumidores, são os consumidores que podem rodar em uma mesma instância de programa. Posso ter lá o meu consumer.js e, na verdade, ter quatro consumidores aqui. Isso aqui seria uma forma de trabalhar, mas nós podemos ter quatro consumer.js rodando, que seriam 4 consumidores. Eu poderia colocar 1 consumidor por arquivo. Mas o que eu estou dizendo do canal, quando eu crio esse canal, ele vai ser compartilhado ali pelos consumidores que estão dentro daquele programa. Então, com prefet igual a 10, ele vai buscar 10 para o consumidor 1 e 10 para o consumidor 1 e 10 para o consumidor 2.

**[11:09]** É independente. Não importa se os consumidores estão na mesma fila ou estão em filas diferentes. Na próxima aula nós vamos fazer as definições do prefet das duas formas e ver isso funcionando na prática, tanto na programação quanto ali no ReptMeQ Management.

---

← [Publisher Confirms - Modo transacional](../m06-confiabilidade-e-persistencia/f418-m06-a16-publisher-confirms-modo-transacional.md) · [QoS e Prefetch - Prática](../m06-confiabilidade-e-persistencia/f418-m06-a18-qos-e-prefetch-pratica.md) →
