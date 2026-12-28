---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Confiabilidade e persistência"
aula: 16
titulo: "Publisher Confirms - Modo transacional"
duracao: "03:23"
status: transcrita
conteudo_id: 16006
video_id: "d42b79eb-8616-4a2a-9e30-c62dbd143b49"
temas: []
---

# Publisher Confirms - Modo transacional

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Confiabilidade e persistência](f418-m06-confiabilidade-e-persistencia.md)

← [Publisher Confirms - JavaScript e outras linguagens](../m06-confiabilidade-e-persistencia/f418-m06-a15-publisher-confirms-javascript-e-outras-linguagens.md) · [QoS e Prefetch - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a17-qos-e-prefetch-teoria.md) →

## Transcrição

**[00:00]** Eu queria mostrar a parte tradicional de publicar esse Publisher Confirms, mas no modo tradicional que não vai usar a forma assíncrona, em que o RabbitMQ vai enviando aqui o sinal de forma assíncrona sem onerar o canal, sem onerar a nossa aplicação. Esse código que está aqui na mesma pasta que eu coloquei, ele não funciona assim no JavaScript, tudo que está em vermelho aqui é porque esse método não existe em outros stacks. Tem esses métodos, mas no JavaScript dá para poder fazer, mas de outra forma. Mas os métodos é só para poder representar o conceito. O código fica até mais simples, mas não significa que isso não vai ter consequências para a nossa aplicação, porque uma vez que eu implemento dessa forma, o canal fica bloqueado até terminar e também onera a minha aplicação.

**[00:54]** Então você abre um canal normal, mas aí ativa o modo Select. Depois, faz as N publicações que você precisa e aí faz o tx-commit. O tx-commit só vai ser totalmente executado depois que for uma mensagem persistente, ela for armazenada no disco, for executado o fsync lá no sistema operacional para poder gravar tudo bonitinho. Aí sim, isso aqui é liberado. Depois nós temos as próximas execuções. Se não, eu faço o rollback e ele descarta as mensagens que ele já tinha mandado para o ReptMQ. Esse contexto aqui pode ser usado para quando você tem principalmente muitas mensagens, você está executando alguma coisa em background ali, você quer ter essa confiança e não quer trabalhar com o return, você pode demorar a chegar aqui.

**[02:03]** Esse tx-commit pode demorar para executar que não vai ter problema. Não é aconselhável fazer isso para aplicações web. Você pode até fazer. Conhecendo a rede, aonde está o seu Web Scheme Q, você sabe que é tudo rápido. Se a sua stack permitir, você pode trabalhar dessa forma aqui, mas justamente não se trabalha de forma assíncrona o canal não fica liberado pra poder fazer outras coisas, não, você tem que ele vai ter que terminar aquela transação pra continuar fazendo outras coisas depois, com o modo que nós usamos ali assíncrono ele envia ah, aconteceu o fsync, beleza, então o canal vai lá e ele envia um sinal, enquanto ele está fazendo recebendo outras coisas. Ele pode até estar consumindo alguma coisa do RabbitMQ se é necessário, mas é importante conhecer isso. Então, em outras stacks, essa implementação aqui acaba sendo mais fácil que com o próprio JavaScript.

**[03:05]** Dê uma olhada se a sua stack permite que você pode fazer uma configuração, criar um ambiente para poder brincar com isso também. Então, deixo o código aqui como referência. É muito parecido com bancos de dados tradicionais, com aquele begin, commit e o rollback.

---

← [Publisher Confirms - JavaScript e outras linguagens](../m06-confiabilidade-e-persistencia/f418-m06-a15-publisher-confirms-javascript-e-outras-linguagens.md) · [QoS e Prefetch - Teoria](../m06-confiabilidade-e-persistencia/f418-m06-a17-qos-e-prefetch-teoria.md) →
