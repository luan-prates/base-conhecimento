---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 18
titulo: "QoS e Prefetch - Prática"
duracao: "14:29"
status: transcrita
conteudo_id: 16086
video_id: "75125731-2393-4f10-9d89-77cd18ce474e"
temas: []
---

# QoS e Prefetch - Prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [QoS e Prefetch - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a17-qos-e-prefetch-teoria.md) · [Introdução ao capítulo de quorum queue](../m07-quorum-queue/f418-m07-a01-introducao-ao-capitulo-de-quorum-queue.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos trabalhar no exemplo de prefet usando a pasta 16 prefet. Tem um arquivo de producer e um de consumer. Esse é um exemplo bem interessante. Durante a aula, porque o producer vai publicar 10 mil mensagens. Na verdade, as duas filas que eu tenho aqui já tem muitas mensagens, mas a cada vez que roda esse producer é publicado 10 mil mensagens. Aí vocês podem pegar esse exemplo e publicar uma gama muito grande de mensagens para poder entender como ele está tratando o prefet. Eu coloquei um JSON considerável para que a gente simule uma mensagem mais próxima do real e tem duas filas que vão receber essas mensagens. simule uma mensagem mais próxima do real, e tem duas filas que vão receber essas mensagens, a fila 1 e a fila 2, receber esse JSON.

**[01:00]** Eu estou usando, na verdade, não só o ReptMQ aqui como container Docker, mas o Node.js também, porque nós vamos poder ver os recursos que são consumidos. Mas se você quiser rodar esse exemplo sem o Docker, não tem problema nenhum. Mas a partir de agora já fica um container Node.js, que pega aqui uma imagem simples do Node, que é a mesma versão que eu passei lá no começo do curso. Então, tanto no arquivo de producer quanto no de consumer, aqui não é localhost, é ReptMQ. Então, se você for fazer o teste local, mude para localhost aqui. No caso do consumer, é o mesmo código que nós já vimos, mas eu só coloquei um consumer com o modo manual EC sem fazer nada, porque aí as mensagens vão ficar presas com o consumidor e nós vamos conseguir ver lá com o ReptMQ Management.

**[01:49]** Eu até tenho já um outro código aqui para criar um outro consumidor, se eu quiser. Por enquanto ele está consumindo somente da fila 1. Então, pronto. Vamos pegar aqui o ReptMQ Management. Eu já rodei isso algumas vezes, então tem 76 mil mensagens. Se eu rodar aqui mais uma vez, primeiro, rodar o docker-compose-d, ele vai subir os containers, como eu já estava com o Wrapped MQ de pé, ao rodar isso aqui ele subiria o Node.js. ele subiria o Node.js. Então, posso entrar com exec nodejs bash e fazer mpx node-mon source16-prefetch publisher. Aí os dois ali vão para 86 mil.

**[02:52]** Então eu tenho 86 mil mensagens para ser lidas, que é um cenário muito comum no dia a dia das empresas. No Docker Desktop eu tenho o tanto de consumo de recursos que o container está utilizando. Então, de memória, o container está utilizando apenas 2.48. Isso aqui vai ser um teste viciado, porque vai ter o NodeMon rodando por trás diretamente o TypeScript, não tem um node.js, index.js, não está compilado, aí a gente conseguiria ver o uso de memória do programa de fato, mas a gente vai ver aqui a diferença de um para o outro. Então tem esses 2,48, está usando quase nada porque não tem nada rodando no container. Vamos rodar aqui o consumidor. Então, vou apontar para o exemplo 16, prefet, consumer.ts.

**[03:47]** Pronto, o consumidor está rodando E eu não coloquei nenhum prefet Ao não colocar nenhum prefet, olha só o que a gente tem aqui na fila 1 86 mil mensagens unnecked Significa que essas 86 mil mensagens foram enviadas somente para aquele consumidor Porque não há limitação. Então, o ReptimeQ está guardando a confirmação delas. Em Channel também eu consigo ver isso. Quando eu tenho o prefet aqui vazio ou igual a zero, representa essa... sem limites para poder enviar as mensagens para não só os consumidores, mas para os outros consumidores também. Aqui eu consigo ver no consumidor em si, aqui é o consumer tag, aqui a identificação dele, o prefetch count igual a zero.

**[04:37]** Então, vamos dar uma olhada aqui no quanto de memória que tem. Não dá para a gente poder saber aqui exatamente o tanto de memória, isso nem é tão relevante assim, mas o ponto é que essas 86 mil mensagens estão para o consumidor. E isso é um dos problemas, porque se você não tem limites, a questão não é nem você estar somente com essas 86 mil mensagens. Se mais 5 mil mensagens forem publicadas naquela fila, o ReptimeQ pega e envia mais essas 5 mil para o consumidor. Tem uma hora que o consumidor não vai aguentar, porque você vai colocar recursos limitados, que seja X megas de memória. Então, o consumidor vai acabar crashando.

**[05:23]** Então, esse comportamento é perigoso. E aqui eu quero apontar uma maldade, vamos dizer assim, que prefete alto ou sem prefete não representa necessariamente throughput alto. Imagina um caixa de supermercado. Adianta você colocar 10 mil pessoas na fila para que ele ande mais rápido? Não, ele não anda mais rápido, ele tem ali um tempo para poder passar todas as compras, o cliente fazer o pagamento e depois ainda o próximo vai ter que colocar os produtos na esteira para começar a passar de novo.

**[06:11]** Então, o próprio consumidor tem a sua limitação de tempo, ainda mais se você está fazendo operações de HTTP, qualquer coisa de rede que aconteça, IO qualquer, vai demorar. Ainda mais o próprio manual EC, que o manual EC faz com que você faça também operação em rede. Então, só depois de um channel.acknowledgement passando a mensagem, é que o consumidor vai pegar a próxima mensagem que está no buffer local, dessas 86 mil. Então aqui também é operação em rede. Se estiver lento, então aqui ele pode estar demorando alguns segundos até, travando a próxima mensagem de ser consumida.

**[06:59]** Aí seria o caso de fazer um up to all, que eu não quero focar nisso agora, seria o caso de fazer um up to all que eu não quero focar nisso agora que eu posso fazer um acknowledgement em grupo pra poder porque se eu faço, se eu tenho muitas mensagens pra serem consumidas, eu quero que esse throughput seja alto, ficar fazendo um hack pra cada mensagem faz com que eu faça operação de rede pra cada mensagem então tome cuidado também, né de colocar um channel Ah, eu quero colocar uma limitação, mas aí você vê que não está muito, o throughput não está alto aí você coloca aqui 2 mil, 5 mil. Inclusive a recomendação da documentação é você colocar 100 e 500. Você já está recebendo uma leva bem grande de mensagens.

**[07:46]** Então, o foco está mais no próprio consumidor. Claro que um prefet alto faz com que você tenha um throughput maior, porque ele não fica recebendo mensagens toda hora. O App Team não tem que ficar enviando mensagens toda hora. Ele vai estar enviando mensagens para vários consumidores. Mas vamos colocar aqui então esse caso de 500. Eu nem sei se eu salvei ali. Ah, eu não coloquei o ECHO, então as mensagens voltam. Agora, se eu coloco 500, então eu tenho 500 apenas em UNNECKED, aí eu vou ver que tem esse valor aqui. Agora ele está definido, inclusive ele mostra se você tiver zero é ilimitado, mas se não tiver nada também representa a mesma coisa.

**[08:36]** Quando eu coloco esse prefet da forma que está, vamos ativar aqui um outro consumidor para a mesma fila. Então eu já atualizei, vamos ver como ele está se comportando aqui. Então agora eu tenho 1000 mensagens unnecked. Em channel, no channel em si, eu tenho dois consumidores, cada um com seu prefet de 500. Então, esse aqui é o comportamento que nós já falamos de prefet por consuma, independente é interessante que a medida que um consumidor vai lá toda vez que eu salvo aqui ele vai criar um novo canal toda vez que o consumidor vai lá e consome as suas mensagens, por exemplo, esse primeiro consumiu mais 10 então se tiverem mais 10 novas o R ReptMQ vai e envia mais essas 10, porque ele sabe exatamente quantas mensagens estão com os consumidores, porque se ele consumiu mais duas, o consumidor enviou o sinal aqui de acknowledgement. Então ele vai controlando, esse modelo push, o ReptMQ, que faz toda essa coordenação de consumo dos consumidores.

**[10:12]** Mas aqui no prefetch tem o segundo parâmetro que é o global, que significa se o prefetch vai ser por channel. Então vai ser interessante porque agora... voltar aqui para as filas... aqui vai ter apenas 500. Então aqui ele tem 500 como unnecked e até ele não mostra o prefet aqui de 500 e para cada consumidor está como zero. Então nós temos que tomar cuidado com o que o Reptimate Management mostra, né? Então ele limita, nesse caso dos dois consumidores aqui da fila, ele acaba diluindo utilizando o round robin.

**[11:05]** E não importa se o consumer, vamos colocar aqui o Kiwi test 2, por isso que eu coloquei essa outra fila. Então, olha só o que ele acabou fazendo nesse caso, ele limita os 500 por canal, mandou 450 para um e 50 para outro. São dois consumidores de duas filas diferentes, então eu posso às vezes querer fazer esse cenário também. Mas vamos voltar aqui para... Como que eu coloquei kiwi. Pronto. E eu tenho também outro comportamento que eu posso querer um prefet específico para cada consumo.

**[11:58]** Também isso é possível. Quando eu coloco o prefet logo em seguida o consume, ele usa esse prefet. Então, se eu repetir esse prefet aqui e colocar 100. Vamos ver que interessante. Coloquei 500 e aqui 100. Ah, ele demora um pouquinho para atualizar, estava achando estranho os mil. Então aqui agora em Channels, ele acaba mostrando somente o último prefet que foi definido, mas nós podemos ver que um consumidor está como 100 e outros está como 500. Então cada consumidor pode ter o seu prefet também independente se for necessário.

**[12:53]** Mas falando nesse caso aqui o que seria mais recomendado seria um consumer por processo porque é melhor para poder gerenciar os recursos, os recursos, ter mais independência, porque aí você está rodando dentro de um container, ou somente aquele consumidor ali, você sabe o que está acontecendo, eu só tenho vários consumidores dentro de um processo, então um pode impactar no outro, um pode consumir muitos recursos impactando no consumo dos outros que eu tenho dentro do mesmo processo.

**[13:43]** Então, colocar um processo torna até o throughput mais alto também. Então, isso é possível, mas aí você tem que analisar justamente o seu caso. Às vezes você quer consumir de duas filas diferentes dentro do mesmo processo, o que é mais conveniente, mas tudo isso tem que ser analisado. Mas o prefet é justamente essa questão de fazer essa limitação, mas fica sempre a lição. Coloque 30 mil de prefet ou algo assim, lembre-se sempre da fila dos comercados. Não adianta você ter um prefet muito alto, sendo que o gargalo está justamente aqui.

---

← [QoS e Prefetch - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a17-qos-e-prefetch-teoria.md) · [Introdução ao capítulo de quorum queue](../m07-quorum-queue/f418-m07-a01-introducao-ao-capitulo-de-quorum-queue.md) →
