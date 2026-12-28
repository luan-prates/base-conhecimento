---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 18
titulo: "Corrigir a conexão com o rabbitmq em cli"
duracao: "05:04"
status: transcrita
conteudo_id: 10006
video_id: "56290b26-9f4e-4447-a339-14fa19d10d40"
temas: []
---

# Corrigir a conexão com o rabbitmq em cli

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Remover testes de upload da media do video no teste e2e](../m37-rabbitmq/f338-m37-a17-remover-testes-de-upload-da-media-do-video-no.md) · [Conectar no rabbitmq no listener de producer](../m37-rabbitmq/f338-m37-a19-conectar-no-rabbitmq-no-listener-de-producer.md) →

## Transcrição

**[00:00]** mais uma vez de volta ao futuro para corrigir algo que passou batido aqui é o seguinte, a gente fez uma melhoria neste módulo, uma correção mas essa correção ela trouxe outros problemas que na hora acabei não pensando depois só quando eu fui testar de novo que eu acabei pegando este erro que é o seguinte, se a gente olhar aqui nossos eventos então vemos aqui dentro de comandos, soli, comand, temos nosso comando aqui tudo aqui está funcionando certinho, porém o que acontece, a gente está trabalhando com o nosso bind, então a gente trabalhou com a versão de dependência, algo muito bom algo que ajuda bastante, porque como a gente trabalhou em versão de dependência eu simplesmente joguei a nossa interface, então se um dia eu precisar mudar o package que está utilizando o nosso serviço mqp no caso ali, eu pego a mqp basta simplesmente, eu simplesmente trocar o serviço e continua tudo ok aqui porém, a gente está fazendo um bind disso daqui, se não me engano com singleton enfim, não importa, como a gente está fazendo um bind disso, então o que acontece como o gti, essa interface aqui nesse nosso comando e por debaixo dos panos, ele está criando uma instância do nosso mqp interface service, ele está chamando nosso método construtor, que é este daqui, nosso construct, beleza, e aqui a gente aplicou aquela correção que quando estiver rodando em console, ele faz um return, beleza, você já resolveu vários problemas que a gente tinha, só que isso trouxe outros problemas, se a gente parar para pensar este comando, que é o que a gente roda aqui, a gente roda ele com o reptmq consumer, logo ele está rodando via callie, então ele está rodando via console

**[01:40]** então ele vai dar um return aqui e não vai conectar no banco, então ele nunca vai conectar aqui no banco, não no banco desculpa, não vai conectar no serviço do reptmq, desse nosso serviço, então isso aqui traz um problema gigantesco para a gente o que eu posso fazer? eu posso mudar totalmente minha estratégia, poderia não utilizar o construtor, enfim, tem várias estratégias que poderia utilizar, eu vou trabalhar da forma que eu acho mais simples aqui para a gente, para evitar dor de cabeça, o que eu poderia fazer? eu poderia vir em cada método aqui, verificar se ele fez aqui dentro da nossa instância, se não cria uma instância, você pode fazer um troll ou fazer tentar conexão utilizando o singleton, o que a gente fez aqui, seria uma alternativa uma alternativa interessante, de qualquer forma não posso utilizar mais esse construtor, então o que eu vou mudar para, por exemplo, connexion vou usar esse método de connexion, deixei ele como private, para ser chamado apenas internamente, poderia ser também não vou recomeçar a tornar em console, vou continuar utilizando o conceito de singleton é importante para a gente, beleza, maravilha, então eu resolvo isso porém agora, igual a gente está chamando aqui, vamos ver aqui, o que eu faço?

**[02:53]** eu estou pegando aqui o nosso MQP e chamo o nosso consumer, porém quando eu chamo o consumer, que é o que a gente tem aqui, eu não estou conectado ainda, porque não passou no construtor, eu podia vir aqui e mudar a dinâmica deste método, ou eu posso simplesmente fazer o seguinte, existem estratégias que a gente podia adotar aqui, eu posso forçar a chamar aqui o connect antes, vem aqui e chamo o connect, mas para fazer isso é importante mudar a nossa interface mandar conectar, então por exemplo, quando eu for utilizar esse serviço de MQP, então primeiramente eu chamo o nosso connect, que vai conectar vai conectar, não precisa passar parâmetro nenhum deixando aqui com void, para ficar bem explícito o retorno, então vai conectar no nosso MQP, ou seja, no nosso serviço, no streaming, uma vez que conectou, aí você pode chamar o producer, o produtor fanout ou o consumer, que é o que a gente está fazendo então estou utilizando isso aqui, agora antes de chamar o nosso consumer, eu chamo o método connect só isso e nada mais, deixa eu ver o que estou dando erro aqui, agora estou dando erro porque eu não implementei o nosso método connect, que retorna um void, vamos ver se retorna um void mesmo retorna um channel, então eu não vou especificar um retorno, vou deixar assim sem retornar nada e aqui eu deixo livre, beleza, já vai parar o erro acredita eu, aqui é connect

**[04:37]** pronto, agora sim, vamos andar com os nossos testes continua funcionando da mesma forma, os nossos testes aqui continuam passando, porém agora se eu realmente tentar fazer a conexão com os dois microserviços, vai continuar funcionando da mesma forma porque agora a gente criou essa nova dinâmica, onde a gente conecta antes de efetivamente utilizar então é isso aí, e bora para as nossas próximas aulas

---

← [Remover testes de upload da media do video no teste e2e](../m37-rabbitmq/f338-m37-a17-remover-testes-de-upload-da-media-do-video-no.md) · [Conectar no rabbitmq no listener de producer](../m37-rabbitmq/f338-m37-a19-conectar-no-rabbitmq-no-listener-de-producer.md) →
