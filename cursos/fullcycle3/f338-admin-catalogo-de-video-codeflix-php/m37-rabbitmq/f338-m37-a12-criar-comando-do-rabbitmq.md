---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 12
titulo: "Criar comando do rabbitmq"
duracao: "09:40"
status: transcrita
conteudo_id: 9364
video_id: "cfffc324-0526-4c1f-987e-19643449028c"
temas: []
---

# Criar comando do rabbitmq

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Criar consumer](../m37-rabbitmq/f338-m37-a11-criar-consumer.md) · [Passando a função de callback no consumer](../m37-rabbitmq/f338-m37-a13-passando-a-funcao-de-callback-no-consumer.md) →

## Transcrição

**[00:00]** Agora que a gente já fez a toda a nossa configuração do nosso consumer, ou seja, a gente já tem a nossa classic, o método que faz o consumer, tudo bonitinho, exatamente como nós precisamos. O que a gente faz agora para conseguir pegar aquela mensagem que, no caso, o microserviço de encoder, manda para a gente de volta. Ele já está mandando para aquela nossa fila, que é justamente aquela fila que tem aquela barret key, em microencoder, e agora o que a gente precisa fazer é fazer esse nosso microserviço aqui, ter um consumer nele, para escutar isso. E a forma de fazer isso é através de comandos, mas antes de fazer um comando, o que a gente precisa entender? Exatamente o que ele retorna para a gente. Vamos olhar na própria documentação aqui, veja o que o encoder retorna. No caso de sucesso, ele retorna o ID, o ID que a gente mandou, no caso, o ID que ele mandou isso daqui, ele retorna um ID, um ID interno de lá, enfim, que importa para a gente essa questão do vídeo.

**[00:54]** Aí ele retorna aqui o encoder vídeo folder, qual for o folder que ele armazenou o vídeo encoder? Então veja aqui, nesse caso, o que seria o encoder vídeo folder? Seria esse path aqui, ele manda isso, o resource ID é o mesmo resource ID que a gente mandou, que é o ID do vídeo, e o file path é este nomezinho daqui, que no caso é o próprio resource ID, enfim. Então o que a gente precisa é essas informações. Então vamos lá, uma vez que a gente já sabe o que tem de retorno, aliás, faltava algo importante falar, no caso de falha, ele retorna o message, o resource ID, o file path e o erro com o motivo do erro, ele não retorna status code, nada do tipo, então a gente tem que tratar dessa forma, é bem comum a gente trabalhar com coisas que der errado e mesmo assim mandar status code 200, é bem interessante essa dinâmica aqui.

**[01:46]** Então eu vou criar um comando, para a gente conseguir testar isso, vou dar um CTRL J aqui, vou criar o nosso comando, PHP item break response comment, vou chamar ele de por exemplo, amqp comment, pode ser do jeito que você quiser, rept-meq-comment, vou deixar bem acoplado nesse caso aqui, vou criar o nosso comando, beleza, então aqui é a assinatura do nosso comando, vou chamar ele de kiwi, kiwi é do próprio árvore, então vou chamar ele de rept-meq-consumer, fica um nome bem legal, é um consumer do rept-meq, e aqui no handler onde que vai bater, então a gente tem que ele retorna lá, aquele fallback que ele dá pra gente, então, o que que eu vou fazer aqui, eu vou criar um construtor, public function struct, aqui no construtor eu vou precisar de duas coisas, eu vou precisar da nossa interface do amqp, então amqp interface, vou chamar aqui de amqp, e eu vou precisar do nosso use case,

**[03:32]** eu já vou declarar aqui, embora eu não vou utilizar por enquanto, vou declarar aqui, então, aqui é o nosso use case, change encoded path video, chamar aqui de use case, beleza, então já temos aqui os dois enxatados aqui pra mim, então agora que o nosso é amqp, eu posso usar aquele consumer, então faço um disso, amqp, consumer, o que que no consumer eu preciso passar, qual que é a kiwi, qual que é a exchange e uma clouser, ou seja, uma função de callback, qual que é a kiwi, vamos passar aqui, qual que é a kiwi que a gente está lidando, é justamente a nossa kiwi, que está aqui no microservice, eu peguei microcatálogo, ficou errado esse cara aqui, bom que eu já corrijo, vou abrir aqui o que a gente deixou o nome aqui, o nome da kiwi e o nome da kiwi é microcatálogo, vou erger aqui, pegar aqui o nosso ename, config microservice.kiwiName, que no final vai ser microcatálogo, só pra gente não pegar o valor direto, exchange, vamos pegar um fig, é exchange, sai lá no microserviço de, no caso é exchange eu posso, vamos engenhar um arquivo aqui, qual que é

**[05:30]** exchange, no caso, consumer, ou producer, ele está utilizando aquela amqp direct, ele está utilizando, por default, ele está utilizando essa daqui, amqp direct, vou declarar aqui, só de declarar mesmo, poderia passar ali direto, vai ser interessante a gente declarar, o nosso aqui é microservices.microencoder.exchangeProducer, e aqui eu preciso passar uma função callback, callback, e aqui eu vou passar uma função de callback, na clauser, vai de clauser, ok, vamos criar essa função de callback, poderia passar ela direto, mas vai ficar ruim de ver, posso criar essa função até fora aqui, aí aqui eu vou receber uma message, que é o próprio conteúdo em si, que o microserviço retorna pra gente, aqui, beleza, e aqui dentro a gente tem todas as informações daquele retorno, ou seja, aquele retorno lá, o response, eu estou chamando de message, pode chamar de response, vou deixar message, porque nos exemplos lá do site está de jeito, ou seja, no exemplo do GitHub foi dessa forma, então

**[07:14]** que eu posso pegar o body, o body, eu pego aqui a parte de JSON, decode, pego nossa message, pode, perfeito, e por enquanto eu vou simplesmente dar um print aqui, só pra gente ver, eu vou dar um var dump, nisso, no body, só pra gente ver o que chegou aqui, e vamos ver agora o que vai acontecer, como que a gente testa então esse nosso comando que a gente acabou de criar, ele é bem simples na realidade, porque as vezes fica confuso, quando a gente acabou de criar ele, então registramos ele com este comando aqui, então agora vai entrar no meu terminal, eu poderia ter um container, se eu olhar aqui, um docker compose, eu poderia ter um container aqui, que simplesmente rodaria esse comando pra mim, mas aí o treino inicia toda hora, enfim, então como a ideia é simplesmente testar, eu vou vir aqui rodar agora o artisan, PHP, artisan, e o nome do comando que eu acabei de testar, rept-mq-consumer, ver se tem algum erro, não foi inicializado corretamente, um erro no nosso construtor, na foto eu chamo nosso parent constructor, eu sempre esqueço isso, vamos vir aqui no nosso construtor, vamos reescrever o construtor, eu vou usar um parent, e chamo constructor, coloca de novo o comando, beleza, deixa eu ver o que aconteceu, vou dar um db aqui no nosso handler, só pra saber

**[08:59]** se está chegando aqui, está chegando ali, beleza, por que o nosso consumer soltou, porque se eu olhar aqui no nosso fabric, esse consumer que a gente tem aqui, o metaconsumer, enquanto estiver consumindo algo, ele segura o processo, se não tiver nada, ele solta, então aqui está ok, até não tem nada chegando aqui pra gente, e pra essa aula não ficar tão mais longa, que ela já está bem longa, o que eu vou fazer, eu vou pausar aqui e a gente continua testando isso aqui na próxima aula.

---

← [Criar consumer](../m37-rabbitmq/f338-m37-a11-criar-consumer.md) · [Passando a função de callback no consumer](../m37-rabbitmq/f338-m37-a13-passando-a-funcao-de-callback-no-consumer.md) →
