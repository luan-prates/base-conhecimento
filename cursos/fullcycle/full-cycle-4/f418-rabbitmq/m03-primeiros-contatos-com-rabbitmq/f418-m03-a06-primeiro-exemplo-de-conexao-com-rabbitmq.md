---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 6
titulo: "Primeiro exemplo de conexão com RabbitMQ"
duracao: "05:30"
status: transcrita
conteudo_id: 15882
video_id: "f6d28d8d-3d4a-4968-a588-ae7cab8dfab7"
temas: []
---

# Primeiro exemplo de conexão com RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Instalação do amqplib](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a05-instalacao-do-amqplib.md) · [Primeiro exemplo de producer e consumer](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a07-primeiro-exemplo-de-producer-e-consumer.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos fazer pela primeira vez a conexão do programa Node.js com o RabbitMQ. Para isso eu criei aqui dentro do projeto da pasta source, onde nós vamos ter vários exemplos, a pasta 01.connection com o connection.ts. E aqui está um exemplo de como fazer a conexão. Esse arquivo só faz a conexão para que a gente possa ter esse primeiro contato. Então, faça a importação do amqplib e essa função connect está sendo chamada aqui embaixo. Toda vez que você vê esse async, significa que nós estamos lidando aqui com operações assíncronas utilizando um tipo do JavaScript que é o promise. Então, em vários lugares vão ter um await, porque eu quero esperar que aquela chamada aconteça, porque se eu não coloco isso, eu não tenho garantia que essa linha foi devidamente executada antes que o próximo processamento aconteça.

**[01:01]** Então, isso aqui garante a sincronicidade de execução de uma linha por linha, mesmo que aquela linha tenha uma execução assíncrona. Então, quando eu faço uma chamada http ou alguma coisa de leitura de arquivo, acaba sempre sendo uma chamada assíncrona que é desencadeada no Node.js. Então quando esse connect aqui é chamado vai ser chamado amqp.connect que é a função que vai fazer a conexão com o RabbitMQ. Aí aqui é a string de conexão que utiliza o protocolo amqp, mas no final das contas vai ser o tcp usuário e senha admin, admin arroba localhost na porta 5672 porque o docker expôs o RabbitMQ nessa porta na nossa máquina então tem um console.log apenas para poder mostrar que foi conectado com sucesso aí a criação do canal, o canal é o agente que vai permitir qualquer manipulação dentro do RabbitMQ.

**[02:06]** Posso criar múltiplos canais se forem necessários. Nós já conversamos disso nas aulas anteriores. Aí tem o canal criado com sucesso e deu tudo certo. E aqui eu coloquei um sleep, porque eu não tenho nada que mantenha a minha aplicação, só para que ele mantenha 30 segundos essa execução funcionando. E nós vamos lá na plataforma web para ver o que aconteceu depois. Ele vai fechar o canal e fechar a conexão e mostrar essa conexão fechada aqui. É importante esse fechamento do canal e da conexão. Muitas vezes nós não prestamos atenção, negligenciamos isso, mas esse programa vai ser fechado. Por que eu deveria fechar a conexão ou o canal?

**[02:52]** Porque eu estou utilizando recursos de rede e outros recursos. E quando eu não fecho, eu posso ter vazamento de memória. Então, quando eu tenho um programa que está rodando, seja a sua aplicação web, ou seja um command line que foi criado, lembre-se de pegar um evento do sig kill, que quando você faz um comando lá para o processo do sistema operacional, ele recebe esse evento de kill, de desencadear esse close, ou fazer com que o seu framework force ali o close, às vezes ele faz isso de forma automática, porque senão você pode ter problemas depois. Se caso der erro aqui, ele vai mostrar esse erro. Então, para poder fazer essa execução, nós vamos executar esse comando npx lá do Node com a ferramenta NodeMon, que fica olhando o código e ela restarta esse código quando tem modificações, é muito útil para desenvolvimento, inclusive o Node.MOM é usado por muitas outras stacks também, e aí o arquivo TypeScript.

**[03:52]** Aí o que vai acontecer? Ele vai mostrar ali, conectado com sucesso, canal criado. Então agora aqui, nós vamos poder ver que há uma conexão e um canal. Então tem a conexão, o IP de quem está se conectando, não temos um ID ali para quem se conectou, tem o nome do usuário que foi usado, está running, que é o status dela, não foi usado o TLS, o protocolo, porque o ReptimeQ suporta mais protocolos essa conexão tem um canal, pode ter vários e aí a network que é usada do cliente para o cliente o que o ReptMQ recebe e o que ele envia ela vai ser fechada porque eu coloquei 30 segundos então ela foi fechada que o NodeMon fica esperando mas é só dar aqui um save novamente que ela vai ser criada e aí eu vou atualizar aqui novamente para que a gente veja a conexão. Então eu tenho aqui novamente a minha conexão e o canal. Então tem aqui a configuração desse canal e mais várias outras informações que nós vamos entendendo ao longo do processo. Então a partir desse canal nós vamos vamos fazer publicações nos exchanges e fazer consumo das filas.

**[05:08]** Tudo parte aqui a partir desse canal. Uma conexão pode ter vários canais. É assim que se dá, então, o manuseio do Reptime Queue. Todo o nosso código ficaria nesse meio termo para poder criar consumidores, fazer publicações, etc. Aí o início da comunicação com o Repteam que é muito simples, não precisa fazer nada, chamou o connect, passou o string de conexão, já está funcionando.

---

← [Instalação do amqplib](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a05-instalacao-do-amqplib.md) · [Primeiro exemplo de producer e consumer](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a07-primeiro-exemplo-de-producer-e-consumer.md) →
