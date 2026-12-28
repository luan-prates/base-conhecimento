---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "CDC com Kakfa Connect"
aula: 3
titulo: "Rodando kafka com docker"
duracao: "10:16"
status: transcrita
conteudo_id: 11219
video_id: "b2adc1f6-0d29-4c73-9c4b-1395132e6e25"
temas: []
---

# Rodando kafka com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [CDC com Kakfa Connect](f334-m08-cdc-com-kakfa-connect.md)

← [Conceitos básicos do kafka](../m08-cdc-com-kakfa-connect/f334-m08-a02-conceitos-basicos-do-kafka.md) · [Conceitos básicos do kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a04-conceitos-basicos-do-kafka-connect.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai rodar o Kafka via Docker aqui na nossa máquina e dar uma olhadinha nele, né. Então bora lá, o que a gente vai fazer? A gente tem aqui o nosso esquema em Ascend Box, a gente tem aqui o LK, a gente não vai mexer nele, vamos continuar assim, deixando isolado igual a gente já estava fazendo, e o que a gente vai fazer então é criar um novo diretório aqui chamado Kafka. Dentro desse diretório a gente vai criar um arquivo chamado docker-compose.yaml. Legal, aí o que eu vou fazer aqui? Eu vou trazer já, né, bonitinho, toda a configuração, né, pra evitar typos, tá?

**[00:54]** Eu recomendo que você faça o mesmo, entra aqui no repositório do módulo, procure por este arquivo e copie, mas se você quiser fazer na mão também tá tudo bem. Então o que a gente está declarando aqui? A gente está declarando três services, né, o primeiro é o Zookeeper, que eu não entrei muito nele na aula de conceitos, né, porque ele já está de saída, mas por enquanto a gente vai usar ele ainda, né, então ele é o cara que armazena as configurações do Kafka e ajuda no algoritmo de conceitos distribuído. Depois disso a gente vai declarar o Kafka, propriamente dito, né, então ele fala que ele depende do Zookeeper, a gente vai expor duas portas, que é a 9092, a porta interna, e a 9094, que é a porta externa, né, de acesso externo. E aí algumas configurações, né, então Kafka Broker ID, Office Set Topic de Replication Factor, em Replication Factor, no caso.

**[01:55]** A gente tem aqui o URL de conexão para o Zookeeper, né, então host Zookeeper, que é o host interno aqui da network do Docker Compose, apontando para esse serviço. A gente define os listeners, né, então internal é basicamente porta 9092 e outside 9094. A gente configura também aqui, ó, qual que é a URL, né, que é para eles se comunicar, então quando for se comunicar via internal, é Kafka 9092, quando for se comunicar de fora, é host.docker.interno 9094. E aqui a gente configura justamente quem que é esse host.docker.interno, que é para apontar para esse IPzinho aqui, que é o IP da engine.

**[02:44]** E a gente está falando que esse cara funciona na network do Kafka, né, então justamente já vamos aqui no nosso run e já vamos configurar aqui a network do Kafka, para a gente não esquecer. E aí depois disso a gente declara também o Control Center, que é basicamente uma aplicaçãozinha helper aí para a gente poder visualizar aí os tópicos, poder manipular tópicos, poder visualizar mensagens sendo produzidas, né, de uma maneira muito mais simples, é só um ajudante, né, como se fosse um workbench aí da vida para ver um banco de dados, né, o Control Center está para o Kafka. Então é isso e ele roda 9021, tá, isso aqui é importante para a gente ir no browser depois e lembrar, 9021.

**[03:31]** O RAM aqui a gente vai, já criamos o volume, né, a gente está usando o Kafka sem persistência, né, então se ele cair, blau blau, depois a gente até pode fazer um volume para o nosso Kafka, é, a gente até pode fazer um volume agora, né, vamos ali, ó, vamos pegar aqui, ó, volume Kafka Docker, né, não lembro de cabeça qual é a pasta, então a gente vê, normalmente eu gosto de ver aqui no Docker Hub mesmo, não, mas não no Chess Kafka, espera aí, esse aqui, ó, CP Kafka, é, esse cara aqui, no QuickStart, exemplos, vamos ver os exemplos aqui com volume, vamos procurar aqui por volume, opa, volume, pá pá pá, aqui, ó, volumes, vamos ver se esse aqui tem certinho, ksql, Kafka, ele não declara volume aqui, vamos ver, volume, pronto, cheguei aqui num link de configuração, aonde ele basicamente, ó, faz aqui os volumes, tanto para o Zookeeper, quanto para o nosso querido Kafka, né, então vamos ver aqui, vamos copiar esse carinha aqui, a gente vai abrir até

**[05:19]** aqui o Kafka, embaixo, volumes, e a gente vai usar, é, Kafka, data, dois pontos, esse aqui, é, vamos colocar aqui, ó, 01, né, e aqui também a gente vai declarar, ó, volumes, Kafka, external, true, e aqui a gente vai, ó, Kafka, na verdade, ó, vamos colocar só Kafka 01 mesmo, para ficar igual ele lá, né, e aí também fala aqui para fazer do Zookeeper, mas a vida, a vida é muito curta, né, então o Zookeeper vai ficar sem, eu não sei que causa ou consequência isso tem, é, mas vai ficar sem. Então, beleza, já configuramos o nosso Kafka, temos o nosso volumezinho aqui, temos a nossa network, só falta aqui, ó, Kafka, Docker, compose, up, menos D, e eu quero subir tudo, então vamos até o nosso terminal, cd sandbox, e run, é, Kafka, define, Kafka 01, opa, Kafka 01, eu não mudei lá embaixo, não mudei lá embaixo, beleza, agora sim, criando, já tinha os containers baixados, vamos até o nosso Docker Desktop, está tudo rodando aparentemente, a gente tem aqui, ó, os volumes, né, está em uso

**[07:01]** inclusive, se a gente vier aqui, está tudo rodando, se a gente for lá no nosso navegador, vamos fechar, vamos fechar, vamos fechar, localhost é 9021, a gente, opa, ainda não está de pé, vamos ver o que está acontecendo aqui, usou o keeper, agora sim, agora está de pé, beleza, demorou só um pouquinho, então, o que a gente tem aqui, né, a gente tem o overview, né, a gente tem brokers, topics, connect, kfql, então é um resumo, se a gente entrar em brokers, a gente só tem um único broker ativo, né, que é o trade1, que é um único nó do nosso cluster, ele tem 50 tópicos aqui, está vendo, mas se você entrar em tópicos, ele não tem nenhum, porque aqui o confluent, né, o control center está excluindo os tópicos que ele mesmo criou para poder, para poder ter essa tela aqui para a gente, né, então só ele precisa de 50 tópicos, então é impressionante, né, a gente não tem nenhum tópico, connection, a gente não tem nada, kfql não tem nada, consumers, temos só os consumidores do próprio control center, replicators e configurações de cluster aqui, então a gente basicamente não tem nada, né, a gente poderia criar um tópico aqui, ok, vamos criar um tópicozinho aqui, test, número de partições, vamos colocar aqui, duas partições, customize, balanceado, availability e durabilidade,

**[08:48]** desoption, provides a balance between availability and durability, enforces high replication and strict sync requirements, tem as configurações aqui, você pode usar customizado, né, então eu quero replication factor de 2, mínimo sync 2, enfim, vamos deixar ali por padrão mesmo, políticas de deleção, né, de cleanup, aqui ele está rendendo por uma semana, blá, blá, blá, save and create, there are no replication factors, tree large and unavailable brokers 1, ah, claro, né, como a gente tem só um broker, fica difícil de a gente ter vários fatores de replicação, porque, né, só tem um cara, está tudo ali do mesmo cara, não faz muito sentido, beleza, então, ó, nosso tópico aqui está criado, a gente consegue vir nele, messages e ficar observando aqui por novas mensagens, que obviamente não vai vir, mas já está pronto para o envio de mensagens, e aqui ó, tem 51, e aqui no tópicos tem esse que a gente acabou de criar.

**[10:03]** É isso, espero que vocês tenham gostado, vejo vocês nas próximas aulas, onde a gente vai configurar agora o CAS Caponete e o Debisium, tá bom? Então, abraço, até já.

---

← [Conceitos básicos do kafka](../m08-cdc-com-kakfa-connect/f334-m08-a02-conceitos-basicos-do-kafka.md) · [Conceitos básicos do kafka connect](../m08-cdc-com-kakfa-connect/f334-m08-a04-conceitos-basicos-do-kafka-connect.md) →
