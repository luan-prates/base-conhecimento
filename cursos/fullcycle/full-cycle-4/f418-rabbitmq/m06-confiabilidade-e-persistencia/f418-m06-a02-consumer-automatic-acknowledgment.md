---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 2
titulo: "Consumer Automatic Acknowledgment"
duracao: "10:02"
status: transcrita
conteudo_id: 15984
video_id: "00fa581d-e19e-42e2-842a-ace54fe9c047"
temas: []
---

# Consumer Automatic Acknowledgment

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Introdução a confirmação de publicação e leitura de mensagens](../m06-confiabilidade-e-persistencia/f418-m06-a01-introducao-a-confirmacao-de-publicacao-e-leitura.md) · [Consumer Manual Acknowledgment - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a03-consumer-manual-acknowledgment-teoria.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o modo automático de leitura, que na verdade até já usamos durante a aula, foi lá no primeiro exemplo, com o 02 ConsumerProducer. Aqui no Consumer nós utilizamos o noEc igual a true na criação do consumidor. Cuidado que em outras stacks isso tende a ser chamado de auto-hacking, é a mesma coisa. No hack é que nós não queremos trabalhar com essa confirmação com a qual nós conversamos na última aula. Nós podemos chamar isso aqui também de forma oficial, de Consumer Automatic Acknowledgement, que é o reconhecimento automático do consumidor.

**[00:57]** Ele não vai, na verdade, precisar fazer esse reconhecimento. A partir da última aula, a gente pode pensar que isso aqui é errado. Por que eu vou fazer um reconhecimento automático, sendo que eu tenho um reconhecimento manual que é muito mais seguro? Na verdade, não é assim que funciona. A gente tem que entender que não existe certo ou errado, mas vão existir consequências a partir do modelo que você está escolhendo. Nesse modelo de confirmação automática, o que vai acontecer? Quando o ReptMQ envia a mensagem, ele pode enviar um bloco de mensagens também, ele já marca a mensagem como lida.

**[01:47]** É assim que o ReptimeQ vai descartando as mensagens, dando chance para as próximas serem enviadas para o consumidor. Mas vamos entender que esse envio aqui pode não acontecer, porque aconteceu uma falha de rede, não tem nada a ver com o Optimikill, não tem nada a ver com o consumidor, a gente está fazendo uma selva. Então não chegou. Então eu perdi essas mensagens. Também pode acontecer que no momento que o consumidor deu tudo certo, ia chegar lá, mas o consumidor falhou, ele teve que reiniciar. Então naquele momento ali as mensagens foram perdidas também. Então com esse modelo eu posso perder mensagens. Além disso, quando eu trabalho dessa forma, eu não tenho controle sobre quantas mensagens o AppChame Q está enviando para os outros consumidores que eu tenho.

**[02:58]** Então ele pode enviar para cá, pode enviar para cá, mas para esse aqui ele escolheu enviar 500 cá, pode enviar para cá, mas para esse aqui ele escolheu enviar 500 mensagens. No modo manual nós conseguimos fazer um prefetch de 100 para não sobrecarregar o consumidor, nós podemos ter um out of memory dele. Então não tem esse controle. A gente chama esse controle aqui de Back Pressure. É para justamente proteger o consumidor para que a ferramenta broker não afogue ela. Vai enviando, vai enviando, vai enviando mensagem até o consumidor não aguentar mais.

**[03:46]** Ele está consumindo ali, está chegando mais mensagens, ele não está fazendo uma distribuição mais eficiente. Esse modelo que o ReptimeQ trabalha, a gente chama de Fire, na verdade esse modelo automático, de Fire and Forget, que é atire e esqueça, ou seja, enviei e não é problema meu. Aí eu posso pensar assim, justamente isso aqui vale em algum caso? Sim, não tem nada de errado em você usar, a questão são as consequências. Vamos ver aqui vantagens e desvantagens? Eu acho que é interessante ver esses dois cenários para ver aonde a gente poderia encaixar.

**[04:42]** E até mesmo olhando para vantagens e desvantagens, isso aqui é um ponto de vista. Já parou para pensar? Porque vantagem e desm, você tem que olhar em determinado contexto. Mas vamos conversar aqui, olhando assim, o que seria a desvantagem disso? Perda de mensagens. Que, obviamente, não tem garantia que essas mensagens foram lidas. Essas mensagens são perdidas eu não tenho o backpressure que nós falamos ali em cima apesar que algumas libs acabam dando algumas opções você pode fazer as vezes que o consumidor se desconecte do ReptimeQ por um tempo para ele não receber o ReptimeQ não ficar enviando muitas mensagens.

**[05:28]** A princípio, nós temos essas desvantagens. Na verdade, dá até para acrescentar uma outra aqui, que é o retry ou tolerância a falhas. Porque como eu não consigo garantir que o ReptimiQ armazene as mensagens, caso eu não consiga lê-las, se ela não chegou no consumidor, pronto, eu perdi. Mas se acontecer uma falha aqui no consumidor, ele está lá com um buffer de 100, então ele não consegue reprocessar aquela mensagem novamente para tentar fazer acontecer. Então não tenho. Agora, em questão de vantagens, eu tenho um desempenho maior do ReptMQ, porque ele não vai precisar ficar esperando receber essa confirmação. Ele enviou, pronto, já passa para o próximo.

**[06:24]** Então, estou utilizando menos recursos. Eu tenho também maior processamento, vou colocar, pode-se colocar um throughput, ou um processamento das mensagens, processamento de mensagens por segundo, de mensagens por segundo porque já que também eu não preciso fazer essa confirmação que ela tem um certo atraso então eu consigo processar muito mais mensagens, acabei de pegar essa aqui, já pego a próxima, vou pegando a próxima vou pegando a próxima então nós temos esses dois lados aqui da moeda, né a próxima. Então nós temos esses dois lados aqui da moeda.

**[07:10]** Aonde que nós poderíamos implementar casos de uso? Sistemas de logs ou dashboards. Se a gente tiver recebendo informações ali de CPU, memória, se nós não recebermos algumas informações, vai ter problema? Não. É aceitável. Não vou precisar ficar fazendo retry ou algo do tipo. Eventualmente, alguns sistemas de geoprocessamento que ficam mandando ali as posições, no caso, por exemplo, de um Uber da vida, se estiver pegando as posições ali em tempo real do motorista para poder enviar para uma outra aplicação, se um trecho ali não foi capturado, seria problema?

**[08:01]** Também não. Então, vão existir cenários em que eu aceito perder essas mensagens, eu não preciso ficar processando, talvez também a transmissão de eventos em tempo real. A gente consegue ficar mandando esses eventos para a fila e alguma outra aplicação, pegue. Agora, quando eu preciso de confiabilidade em cima do meu negócio, como pagamentos, financeiros e algo assim, eu vou precisar de fato de processar tudo. Eu vou precisar de resiliência, de confiança, de fazer retries.

**[08:50]** O desempenho é importante, mas o que mais importa é a confiabilidade. Então, esse contexto aqui não cabe. Eu posso ter no WebMQ consumidores que trabalham com automatic e outros com manual. Aí eu tenho um balanceamento. Então, a gente precisa entender esse cenário. Quando eu preciso de garantia de entrega, aí sim, eu não posso trabalhar de forma automática. Mais importante, na verdade, que fazer a implementação é você entender isso aqui. Entenda que muitas empresas cometem esses tipos de erros na hora de fazer a implementação com o ReptMQ ou com outras ferramentas.

**[09:41]** E você causa um dano enorme para o negócio e você não sabe o que está acontecendo, acha que o problema é no consumidor, acha que o problema é alguma coisa ali na programação, mas você está implementando o conceito com a ferramenta de forma errada, afetando totalmente o seu negócio.

---

← [Introdução a confirmação de publicação e leitura de mensagens](../m06-confiabilidade-e-persistencia/f418-m06-a01-introducao-a-confirmacao-de-publicacao-e-leitura.md) · [Consumer Manual Acknowledgment - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a03-consumer-manual-acknowledgment-teoria.md) →
