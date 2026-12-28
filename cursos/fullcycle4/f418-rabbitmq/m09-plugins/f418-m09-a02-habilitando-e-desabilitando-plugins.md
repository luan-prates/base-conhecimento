---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 2
titulo: "Habilitando e desabilitando plugins"
duracao: "06:52"
status: transcrita
conteudo_id: 16338
video_id: "1b302907-e2f8-415c-812e-58841efd4401"
temas: []
---

# Habilitando e desabilitando plugins

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Introdução aos plugins](../m09-plugins/f418-m09-a01-introducao-aos-plugins.md) · [Plugin Management](../m09-plugins/f418-m09-a03-plugin-management.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos aprender como habilitar plugins no RabbitMQ. Existem plugins que já vêm com o RabbitMQ, na verdade tem vários. Existem plugins nativos do RabbitMQ, que fazem parte do ecossistema, mantidos pela equipe, que não vêm por padrão e você pode baixar e colocá-los em uma pasta apropriada e depois habilitá-los. E plugins de terceiros. Então, eu posso ter uma série de plugins dentro do meu container, ou ali em uma pasta específica, mas se eles não estiverem habilitados, eles não vão estar em funcionamento. Então, existe o comando reptmqplugins para poder administrá-los. Aqui eu estou rodando o Docker Desktop com uma configuração bem simples, depois eu vou acabar passando nas aulas seguintes.

**[00:52]** Eu apenas fiz uma configuração simples, desabilitando streams ou qualquer outra coisa também mais nova, para que a gente possa brincar. Você não precisa ter o Docker desktop como eu já falei. Você pode rodar o comando apontando para o seu docker-compose, se você tem um docker-compose separado com "-f", exec o nome do container do ReptMQ e depois o bash. Se eu quiser saber quais diretórios estão disponíveis para os plugins, eu posso rodar o comando raptmq plugins directories menos s. Vou tentar descrever errado. raptmq plugins directories directories, escrever directions.

**[01:48]** Pronto. Aqui está o resultado. O ponto é que dependendo da versão do Reptmq, isso que está sendo mostrado aqui vai ser diferente. Então, nós temos que tomar cuidado. Isso não é necessariamente um padrão. Aqui eu estou rodando um container de um tipo, se eu pegar um container de um outro tipo de Linux, o diretório pode ser totalmente diferente. Esse primeiro plugin Archives Directory é onde que nós colocamos os nossos plugins e onde vai estar todos os plugins nativos no caso dessa versão que nós estamos utilizando que é a 4.1. Então se eu fizer um ls em barra opt, raptmq, barra plugins, nós vamos ver aqui um monte de plugins. Aí tem sempre o nome do plugin e a versão. Nós podemos ver, por exemplo, a parte dos strings, aí tem o stomp, enfim. Então se eu tiver algum plugin específico, é só colocar dentro dessa pasta.

**[02:49]** A outra pasta, que é o plugin Expansion Directory, é que às vezes eu posso colocar aqui um plugin que ele precisa fazer uma expansão, descompactar, então ele acaba movendo para essa pasta. Então, se eu fizer um ls aqui, não vai mostrar nada, porque eu não tenho nenhum plugin desse tipo. E o último é o enabledPluginsFile, que são os plugins habilitados. Eu posso ter aqui mil plugins, mas somente três habilitados. Vamos dar uma olhada nesse arquivo. É um arquivo de texto que vai ter ali os plugins que estão habilitados. Então tem o ReptMQ Management, parte do Prometheus, para poder fazer integração e para poder realizar monitoramento, e a parte do próprio Stream.

**[03:38]** Inclusive, o macete com o próprio Docker, eu posso já colocar ali no meu docker file esse arquivo modificado já com os plugins entre vírgula sem precisar fazer um comando para poder habilitar. Então uma vez que você está com o plugin aqui na pasta adequada, para poder habilitá-lo é necessário fazer raptmq plugins enable vamos pegar aqui o raptmq mqtt que é muito famoso permite que esse protocolo seja habilitado então, aqui ele está falando que o plugin foi habilitado nesse nó que eu estou rodando e que esse plugin acabou configurando toda essa galera aqui junto, então o plugin pode ter interferência em outros, e agora está habilitado.

**[04:30]** Então, eu posso fazer aqui um reptmq plugins list. Melhor. reptmq plugins list, escrevi errado. ReptMQ plugins list escrever at. Aí ele vai mostrar aqui todos os plugins existentes e aonde que tem o E, como o caso do management, significa que são os plugins que estão habilitados. Esse MQTT que nós acabamos de ver aqui. Caso você queira desabilitar um plugin, basta fazer ReptMQ plugins, disable ReptMQ MQTT. Pronto, aí vai desabilitar e acaba influindo também em outros plugins. No caso do management, às vezes pode adicionar uma aba nova, mudar algum comportamento. E nós temos que ficar ligados exatamente no impacto que o plugin vai ter no sistema. Porque às vezes eu posso habilitar um plugin e não é necessário fazer o restart do servidor.

**[05:40]** Às vezes é um plugin que só vai adicionar uma aba no management, só vai adicionar alguma coisa que não vai ter uma grande alteração, então você pode continuar utilizando. Agora caso contrário, aí você tem que forçar sim o restart. Também nós podemos fazer uma configuração para o AppChamp que eu entender que ele tem que buscar esses plugins em outro lugar. Essa configuração eu não vou mostrar, isso está descrito na documentação, mas eu quero mostrar aqui a lista padrão de plugins existentes no ReptMQ, que já é interessante, eu tenho o Management, o Shovel, Stomp, WebStomp, MQTT, WebMQTT, plugin do String que nós vimos, e plugin de terceiro que ele vai acabar falando de algumas outras coisas também.

**[06:38]** Então, nós já temos aqui alguns plugins interessantes para poder tunar o nosso trabalho com o WebMQ. O Management já está devidamente habilitado. Então, funciona assim a dinâmica de habilitar ou desabilitar plugins com o AppMQ.

---

← [Introdução aos plugins](../m09-plugins/f418-m09-a01-introducao-aos-plugins.md) · [Plugin Management](../m09-plugins/f418-m09-a03-plugin-management.md) →
