---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 9
titulo: "Enviar mensagem para exchange"
duracao: "03:38"
status: transcrita
conteudo_id: 9361
video_id: "09a56cde-5d89-4c5a-9da7-9bae75de8d6b"
temas: []
---

# Enviar mensagem para exchange

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Testar o producer](../m37-rabbitmq/f338-m37-a08-testar-o-producer.md) · [Bônus criar exchange e queue e fazer o bind automaticamente](../m37-rabbitmq/f338-m37-a10-bonus-criar-exchange-e-queue-e-fazer-o-bind.md) →

## Transcrição

**[00:00]** E conferindo aqui a documentação, finalmente eu encontrei o que tinha faltado e realmente é um detalhe muito simples, as vezes a gente acaba passando batido simplesmente fazendo assim. É o seguinte, o que faltou aqui ó, se você olhar a própria documentação, os exemplos que ele dá lá do próprio GitHub, quando a gente passa aqui o nosso basic publish, além de passar a mensagem, que aqui tá certinho, eu comparei tudo isso aqui pra verificar linha por linha, pra validar, deletei o microserviço de encoder, subi novamente, limpei cache, fiz tudo o que podia fazer e depois de comparar o código, analisar, o problema é justamente por conta disso aqui ó, nosso basic publish, eu passei o message e o segundo problema que eu preciso passar é qual é a exchange, embora eu tenha declarado aqui a exchange, que a questão é simplesmente pra criar a exchange, caso ela não exista, enfim, eu preciso passar a exchange aqui, então tenho que passar a exchange, que a gente recebeu, que no caso vai ser aquela que a gente declarou o nosso .env, não no .env, mas aqui em microservice, .dlx.

**[01:04]** Então beleza, vamos ver se isso aqui vai dar certo, pra ficar mais fácil testar aqui eu limpei tudo aqui no Google Drive, veja que tá zeradinho, importante, em WebMQ, não dei nenhum processo aqui, legal ver também, e, vem aqui no meu postman, vou mandar de novo, importante ele aqui ó, o .srg, veja que vai ter o nosso arquivo, o vídeo, ele vai ser processado e daqui a pouco vai ter o outro arquivo, já tem os dois, foi bem rápido, porque é um arquivo bem leve, aqui veja que foi processado, veja que já deu tudo certo, então esse aqui é o nosso arquivo que acabou de ser criado, deixa eu ver aqui ó, na realidade é o contrário, esse aqui é o que acabou de ser criado, aqui, e este daqui é o processado, veja que o processado, ele cria esse streaming.mpd, aí tem que usar arquivo de vídeo, onde ele cria vários pedacinhos dele, você pode entrar aqui depois, por curiosidade, e aqui o áudio.

**[02:04]** Beleza, então esse que é o resultado final, veja que já deu certo a comunicação entre os dois microserviços, um detalhezinho pequeno pegou a gente aqui, no caso me pegou. Deixa eu ver aqui no banco, esse banco aqui é até interessante, a gente vê antes e depois, você vê o mídia, antes de processar esse cara daqui e depois de processar, deixa eu ver aqui então, aqui a nossa tabela de mídias, tem várias mídias aqui, e por enquanto a gente ainda não vai conseguir ver, no caso o encoder test, porque a gente não criou o nosso consumer, mas veja que o nosso producer, ou seja, quem manda a mensagem, tá feito, tá perfeito, tá criadinho, bonitinho, exatamente como tem que ser.

**[02:54]** Então é isso, com isso a gente finalizou então a nossa comunicação, onde a gente criou o nosso producer, do tipo fanout, onde ele manda a mensagem para o nosso exchange, justamente esse exchange, veja que ele não mandou para uma fila específica, mas justamente para o exchange, e a gente já tem lá a exchange, essa é a exchange dls, dlx, e nós temos uma fila, chamada video, que está combined nessa nossa exchange, por isso deu certo, então todas as filas que estiverem combined nessa exchange, vai receber essa mensagem aqui, porque a gente trabalhou com o formato fanout, então ele não manda para todo mundo. Então com isso, a gente criou o nosso producer, producer do tipo fanout. Então é isso, até o próximo vídeo, um abraço, tchau tchau.

---

← [Testar o producer](../m37-rabbitmq/f338-m37-a08-testar-o-producer.md) · [Bônus criar exchange e queue e fazer o bind automaticamente](../m37-rabbitmq/f338-m37-a10-bonus-criar-exchange-e-queue-e-fazer-o-bind.md) →
