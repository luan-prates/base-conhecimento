---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 6
titulo: "Partições"
duracao: "07:34"
status: transcrita
conteudo_id: 7186
video_id: "a4e1a631-6186-47d2-bc49-a8e51f55de6f"
temas: []
---

# Partições

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Tópicos](../m01-introducao/f327-m01-a05-topicos.md) · [Garantido ordem de entrega](../m01-introducao/f327-m01-a07-garantido-ordem-de-entrega.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente entendeu um pouco melhor essa história do log, do tópico do Kafka, vamos entender e dar um zoom a mais aí no registro mesmo que é armazenado ali para o camarada, no nosso tópico ali. Então vamos pensar o seguinte, todas as vezes que a gente está trabalhando com o Kafka, a gente tem ali o registro, a mensagem que foi enviada. Então nesse caso aqui, vamos imaginar que a gente tem ali o offset 0. Como que é composto esse offset 0? Ele é composto por quatro partes principais. A primeira parte é o seguinte, headers. O que isso significa? Na hora que eu mandar mensagem, eu posso passar alguns headers, isso pode trabalhar para mim como se fossem metadados que podem ser úteis ali durante todo o processo. Não são dados obrigatórios que a gente vai passar, mas são headers que você pode ter. Um outro ponto ali são as keys.

**[01:00]** Essas histórias aqui pode gerar uma certa confusão, inclusive eu gravei, gravei não, eu criei alguns slides específicos sobre as keys para deixar um pouco mais claro para que você entenda. Mas pense que aqui ela conta para a gente um contexto do tipo da mensagem, do agrupamento de mensagens que a gente precisa garantir a ordem da entrega. A gente já vai falar sobre isso, relaxa um pouquinho em relação com a key. A terceira parte é o payload, que é o conteúdo da mensagem em si. Você vai mandar um json, o conteúdo em json, você vai pegar aí nessa parte. E a última parte aqui é o timestamp. Então essa que é a ideia. Toda vez que você vai mexer com o registro do Kafka, a gente tem aí esses quatro elementos que a gente tem que ficar ligado.

**[01:49]** Wesley, quero entender um pouco melhor sobre a key. Antes de a gente falar sobre a key, eu preciso passar um conceito para você, que é extremamente importante, que é referente a partições. Wesley, o que são partições no final das contas? Para que serve isso aí? Vamos lá, acho que as coisas vão começar a fazer um pouco mais de sentido agora para você, como é que o Kafka consegue se organizar? O que que significa? Cada tópico pode ter uma ou mais partições para conseguir garantir a distribuição e resiliência dos seus dados. Como assim? Vamos imaginar que eu tenho um tópico X, legal? O que que acontece? Vamos imaginar, você já ouviu falar naquela história de botar todos os ovos na mesma cesta? Às vezes isso acaba ficando um pouco arriscado.

**[02:47]** Então, por que eu não divido essas responsabilidades? Vamos imaginar que eu tenho um tópico e quando eu vou mandar uma mensagem, esse tópico vai para uma partição, como se fosse uma gaveta. Mandei uma mensagem, ela fica na gaveta número 1 aqui para mim. E essa gaveta número 1 está no meu broker A, por exemplo, legal? Aí o que que acontece? Mandei outra mensagem, ela vai para a partição número 2. Essa partição número 2, ela pode estar no broker A ou pode estar no broker 10, por exemplo, ok? Mandei outra mensagem, ela foi para a outra partição. Então, eu não sei se você conseguiu se tocar, mas toda vez que a gente aumenta a quantidade de partição, as mensagens elas ficam mais separadas. Então, vamos pensar da seguinte forma, se a máquina, o broker A cair e as mensagens tiverem todas de um tópico nesse broker, ninguém consegue ler nada. Concorda comigo? Agora, se essas mensagens tiverem distribuídas entre mais brokers, se um cara cair, em tese, a gente deixa de ler as mensagens daquele cara, mas a gente consegue ler as outras. O que não é o caso do casca, tá? Porque ele tem outros mecanismos também para garantir resiliência. Mas a gente tem também uma outra situação.

**[04:24]** Vamos imaginar o seguinte, imagina que eu tenho um milhão de mensagens para eu ler. Ali eu tenho um computador. Eu pego esse computador e peço para esse computador ficar processando essas um milhão de mensagens. Já dá para perceber que esse computador vai ter que processar um milhão de mensagens. Agora, e se eu tivesse dois computadores tentando processar essas mensagens? Opa! É difícil esses dois computadores conseguirem ficar lendo do mesmo log aí naquele momento. Como que eu sei que esses caras vão conseguir, não vão ler a mesma mensagem? A coisa começa a ficar um pouco complexa. Então, o que eu posso fazer? Eu posso separar 500 mil mensagens num lugar para uma máquina 1 e as outras 500 mil mensagens para a máquina 2.

**[05:17]** Então, o que acontece no meio dessa história? Eu tenho o dobro da velocidade. Por quê? Porque o que uma máquina ia ter que demorar para ler um milhão de registros, eu tenho duas máquinas aí lendo 500 e 500. E o mais legal, se eu tiver três máquinas e tiver três partições, eu consigo fazer com que eu diminua esse tempo mais ainda. E se foram quatro partições de quatro máquinas, mais rapidamente ainda. Então, quando você perceber, eu tenho um benefício, que a informação fica mais distribuída, então eu diminuo o risco. Mas, ao mesmo tempo, eu permito que eu tenha mais consumidores consumindo o mesmo tópico, porque as mensagens desses tópicos estão separadas em partições.

**[06:06]** Então, espero que tenha feito sentido para você a necessidade e a estratégia que o Kafka tem para partições. Então, se eu tenho 10 máquinas, 10 permissões, 10 partições, cada máquina lê uma partição e a mensagem é processada em tese dez vezes mais rápido do que se eu tivesse uma única máquina lendo apenas de uma partição. Então, é dessa forma que você consegue escalar todo o processo no Kafka, porque você consegue mandar mais máquinas lerem o mesmo tópico, mas na hora que essas máquinas forem ler, essas máquinas podem, essas máquinas vão ler de brokers diferentes, de partições diferentes e aí você consegue fazer todo esse processo de escala que o Kafka acaba fazendo. Então, sempre pense que quando você está mandando uma mensagem, quando você for criar um tópico, a gente vai fazer isso na prática, inclusive, quando a gente for criar um tópico, a gente vai ter que falar quantas partições esse tópico vai ter. E aí, quando você fala três partições, conforme você mandar as mensagens, cada hora essa mensagem vai cair em uma partição diferente. Ele vai fazer um round robin ali e vai tentar mandar essas mensagens de forma um pouquinho mais igual. Porém, porém, porém, porém, a gente tem um probleminha e eu vou compartilhar com vocês esse problema no nosso próximo vídeo.

---

← [Tópicos](../m01-introducao/f327-m01-a05-topicos.md) · [Garantido ordem de entrega](../m01-introducao/f327-m01-a07-garantido-ordem-de-entrega.md) →
