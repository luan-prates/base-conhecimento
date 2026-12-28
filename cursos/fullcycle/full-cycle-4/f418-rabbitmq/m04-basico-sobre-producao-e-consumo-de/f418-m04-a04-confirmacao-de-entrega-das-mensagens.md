---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 4
titulo: "Confirmação de entrega das mensagens"
duracao: "05:53"
status: transcrita
conteudo_id: 15887
video_id: "4ab88de8-811b-4090-9150-575d8b6cbac1"
temas: []
---

# Confirmação de entrega das mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Trabalhando com múltiplos consumidores](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a03-trabalhando-com-multiplos-consumidores.md) · [Comunicação assíncrona](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a05-comunicacao-assincrona.md) →

## Transcrição

**[00:00]** Vamos falar nessa aula sobre a confirmação de processamento de mensagens. Usando a fila da aula anterior, em que eu posso usar ali o produtor e publicar 10 mil mensagens, agora eu tenho 20 mil mensagens à espera de serem processadas. A ideia do Revit MQ não é armazenar essas mensagens eternamente, mas se eu deixar aqui esse Revit MQ rodando por seis meses, um ano, essas mensagens vão continuar aqui? Vão. Mas a ideia é que consumidores vão lendo as mensagens e elas vão sendo descartadas. Mas como que eu confirmo, de fato, que essa mensagem foi lida? Ela foi processada pelo consumidor.

**[00:45]** Isso é uma responsabilidade do consumidor. O RabbitMQ não tem como saber. Então, para que o RabbitMQ vá descartando essa mensagem, sabendo que o consumidor, ou qualquer consumidor leu, o consumidor precisa enviar um sinal. Nós não vamos ver exatamente essa abordagem nessa aula, mas como que as mensagens elas foram sendo reduzidas a zero? Se a gente rodar aqui um consumidor ou vários pegando o exemplo da última aula aqui ele vai consumir as 20 mil mensagens, é algo muito rápido, né? Porque não tem nenhum processamento envolvido, a gente não está fazendo uma chamada para banco, para file system, ou HTTP, foi reduzida a zero.

**[01:38]** Como que o ReptMQ foi removendo essas mensagens daqui? Porque nós estamos trabalhando com esse modo aqui no consumidor chamado de noack. Então ele é um noacknowledgement. Ele não tem confirmação. Quando o ReptMQ entrega as mensagens para o consumidor, e nós já vimos que ele pode entregar um lote, ele já está considerando que essas mensagens estão lidas. Ou seja, nós não temos uma confiança que essa mensagem vai ser lida de fato. Por quê? Nós estamos entregando isso via rede, rede é falha.

**[02:25]** Podem existir cenários que você quer fazer essa entrega para o consumidor, mas se houver perda de mensagens, não tem problema. Obviamente, uma vantagem disso é a rapidez, porque sem ter que confirmar, então tudo acontece com muito mais performance. Pode ter um cenário que isso seja necessário ou até eficiente. Mas esse acknowledgement é uma confirmação do consumidor para o ReptMQ que aquela mensagem foi lida. Existem duas formas de fazer essa confirmação. Ela pode acontecer de forma manual. Aí é nós, programadores, fazendo essa chamada aqui de forma manual, ou de forma automática, que é quando essa função de recebimento da mensagem termina, aí é enviado esse sinal automaticamente pela biblioteca que você está manipulando. Esse comportamento existe em qualquer stack que você pegar.

**[03:30]** Mas esse sinal de acknowledgement é mais comum do que a gente imagina. Ele é algo que existe naturalmente em rede. Com o protocolo TCP, isso existe. Pegando uma comunicação HTTP, que utiliza o protocolo TCP, isso existe. Pegando uma comunicação HTTP, que utiliza o protocolo TCP, quando um cliente envia uma request para o servidor, quando o cliente sabe que aquela request chegou lá no servidor, o servidor faz um ACK para o cliente receber a sua mensagem. Então a gente sabe que pelo menos ele vai processar. Da mesma forma, quando o servidor devolve a resposta HTTP vai fazer um ACK pro servidor. O cliente vai dizer, recebi sua resposta.

**[04:26]** Então, há esse comportamento por trás que nós não vemos, mas é um comportamento que faz parte do protocolo TCP. Então, esse sinalzinho que acontece. Então, aqui não há sinal nenhum, mas ele existe. Somente com o acknowledgement que nós temos de fato uma confirmação que a mensagem foi lida, ou seja, nós temos confiança. Aí você escolhe o modo de trabalhar, se é manual ou automático, ou até sem o no acknowledgement. O ponto é que quando você trabalha com o EC, fazendo a abreviação, nós temos uma certeza que com o App Team Q, a gente fala muito isso, na verdade com as ferramentas de mensageria de modo geral, nós temos confirmação de entrega pelo menos uma vez dependendo do que você fizer a mensagem pode voltar para o consumidor ali porque aconteceu um erro mas nós temos essa garantia de entrega uma certeza é essa, que ela vai bater lá se você está trabalhando com confirmação o ReptMQ só vai tirar essa mensagem daqui de ser processada ela só vai tirar a mensagem da fila no momento que ela receber o sinal.

**[05:48]** Enquanto não receber o sinal, ela está aqui e ela vai ser lida por um consumidor.

---

← [Trabalhando com múltiplos consumidores](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a03-trabalhando-com-multiplos-consumidores.md) · [Comunicação assíncrona](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a05-comunicacao-assincrona.md) →
