---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 7
titulo: "Criar um producer do tipo fanout"
duracao: "06:33"
status: transcrita
conteudo_id: 9359
video_id: "66a09913-3e85-4327-98b8-82e2ecf299e1"
temas: []
---

# Criar um producer do tipo fanout

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Conectar ao rabbitmq](../m37-rabbitmq/f338-m37-a06-conectar-ao-rabbitmq.md) · [Testar o producer](../m37-rabbitmq/f338-m37-a08-testar-o-producer.md) →

## Transcrição

**[00:00]** Então agora a gente vai criar o nosso producer, ou seja, nós vamos enviar a nossa mensagem, vamos efetivamente agora criar o nosso método que faz isso, mas antes de isso a gente precisa corrigir um bugzinho, não um bugzinho, mas uma falta de atenção. Quando a gente trabalha com a QA do tipo fanout, eu não preciso passar, ou seja, quando eu trabalho com um produtor do tipo fanout, eu não preciso passar qualquer QA, porque ele vai mandar pra todos. Se você olhar num simulador do Raptime QA, você vai entender essa dinâmica. Então eu não preciso desse QA, eu simplesmente vou mandar isso e todo mundo que estiver ouvindo, ele vai ouvir isso aqui. É essa a ideia. E é assim que o nosso microserviço de encoder lá do Golang tá trabalhando. Então primeiramente eu vou corrigir aqui, nesse producer fanout, que o nome é bem descritivo, eu removo aqui, tem que atualizar aqui também pra não dar erro, pronto.

**[00:50]** Então precisa apenas do payload e qualquer exchange. Então vamos agora pra prática. Nós temos já aqui as nossas variáveis com a conexão e com o channel. Então vamos pegar aqui o nosso producer fanout, que é o que nós vamos trabalhar, que é o mais simples. Eu faço dischannel. Aqui nós temos vários métodos, um dos métodos, quer ver, é este daqui, exchange, veja, eu posso usar o bind, eu posso declarar, eu posso seletar, eu posso usar o unbind, então veja que eu posso fazer qualquer coisa aqui e tudo isso tá muito bem documentado naqueles arquivos de exemplo. Vamos fazer aqui um exchange declare, declare.

**[01:36]** Aqui tá bem fácil, então veja, primeiro parâmetro é o exchange, posso passar com parâmetros nomeados, então vamos passar o exchange, se eu trabalhar com parâmetros nomeados fica mais fácil da gente entender, embora dá uma preguicinha de fazer assim. O próximo é o tipo, como ela é fanout, o nosso próximo já fala que é fanout, então a gente pode falar que ela é do tipo fanout, então para fazer esse tipo aqui, nós temos esse amqp, que é do próprio package, exchange, type, e lá tem todos os tipos, aqui no caso é o fanout, veja que tem aqui o value deste nosso fanout, o que mais a gente precisa passar neste channel, o próximo é passivo, o valor de full é falso, eu posso deixar com falso, eu vou deixar exatamente como eu copiei dos exemplos, que é algo que funcionou, algo que funciona, você pode testar com outras opções, turnable, turnable true, o valor de full também, auto delete, quando eu mando, ele vai auto se deletar para não ficar enviando de novo, veja que o valor de full é true, vou deixar com true, mas se eu quiser deixar falso, deixe falso, como você quiser, por exemplo, mandei, depois que eu mandei eu vou deletar? Depende, eu vou passar um auto delete falso. Beleza? Agora a gente vai passar uma

**[03:17]** mensagem, para passar essa mensagem, que é essa mensagem do nosso payload aqui, a gente vai fazer um amqp message, um new amqp message, vamos dar uma chamada message, aí esse amqp message, a gente passa o body, esse body aqui eu não posso simplesmente passar esse array de dados, eu tenho que converter eles, como é um array, então eu vou passar aqui um JSON encode, para converter esse array, nosso payload, e o segundo parâmetro, são as propriedades que eu posso passar, entre elas, eu vou passar aqui um array, um content-type, então eu vou passar aqui um content-type, e vou passar esses dados, com um setPlan, lembrando tudo isso tendo aqueles exemplos, vale reforçar isso. Então pronto, nossa mensagem já está configuradinha, através dessa classe aqui. Próximo passo então, já que a nossa classe está configuradinha, está bonitinha, pegar nosso channel e publicar, a gente já tem as configurações dele certinhas, agora eu faço um publish, basic publish, veja que nós temos várias opções aqui, e eu vou utilizar essa basic publish, passando a mensagem.

**[04:37]** Uma vez que eu fiz isso, a gente tem que fechar o canal, então eu posso fazer um dis-channel-close, eu preciso fechar ele, e eu preciso fechar a conexão, dis-connection-close. Como toda hora que eu publicar uma mensagem, ou consumir uma mensagem, eu preciso fechar o canal e a conexão, o que eu vou fazer? Eu vou gerar isso aqui por dentro de métodos, a gente respeita os princípios do SOLID também. Private, chamar de close-channel, e eu jogo isso aqui para o nosso close-channel, e vamos ter o nosso close-connection. Depois que eu publiquei a mensagem, eu chamo agora o nosso dis-close-channel, e agora eu vou fazer isso, dis-close-connection, para fechar a conexão. Pronto, então recapitulando, a gente setou as configurações aqui do nosso Exchange, passou o nome do Exchange, o tipo dela que é fan-out, para respeitar o tipo do método, lá que ela é passiva, durável, auto-delete falso, a gente pegou a nossa mensagem, o nosso payload ali, que é um array convertido

**[06:18]** para JSON, passou ele para um content-type text-plain, e aqui a gente publicou a mensagem no nosso Exchange. Por último, a gente fecha o canal, fecha a conexão, e agora é testar. Então é isso aí, e bora para a nossa próxima aula.

---

← [Conectar ao rabbitmq](../m37-rabbitmq/f338-m37-a06-conectar-ao-rabbitmq.md) · [Testar o producer](../m37-rabbitmq/f338-m37-a08-testar-o-producer.md) →
