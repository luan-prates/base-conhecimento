---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 5
titulo: "Instalando o Kafka"
duracao: "06:19"
status: transcrita
conteudo_id: 17305
video_id: "f1581d51-83e1-419e-815b-7b690a2c0fbc"
temas: []
---

# Instalando o Kafka

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Introdução](f419-m02-introducao.md)

← [Kafka vs Brokers tradicionais](../m02-introducao/f419-m02-a04-kafka-vs-brokers-tradicionais.md) · [Principais conceitos](../m03-visao-geral-apache-kafka/f419-m03-a01-principais-conceitos.md) →

## Transcrição

**[00:00]** Pessoal, o Kafka foi desenvolvido em Java, portanto, se você tiver aí o runtime do Java na sua máquina, independente do sistema operacional, você vai conseguir instalar o Kafka sem nenhum problema. Mas, nessa aula, eu quero mostrar aqui para vocês como nós conseguimos instalar o Kafka utilizando o Docker, já que nós queremos o Kafka só para o nosso ambiente de desenvolvimento, só para o nosso desenvolvimento local. Para isso, eu estou aqui com um artigo da própria Confluent aberto, onde ele mostra justamente isso de uma forma bem simples, bem direta, como nós conseguimos ter um broker do Kafka rodando, utilizando o Docker. E aqui ele traz um Docker Compose File, nós vamos simplesmente copiar esse Docker Compose File, eu vou voltar aqui no meu editor, já estou com o editor aberto, é o Visual Studio Code, e já criei aqui também um docker-compose.yml. Se você não gostar do Visual Studio Code, você pode utilizar a IDE ou o editor aí de sua preferência.

**[00:53]** Bom, colando aqui, nós já temos o nosso broker, já temos a configuração inicial desse broker. Vou salvar esse arquivo. Não vamos entrar em detalhes aqui nas configurações, tá bom? A nossa ideia é focar mais na parte de desenvolvimento e muitas dessas configurações, elas vão fazer sentido à medida que nós entendermos quais são os componentes que formam esse ecossistema do Kafka. Tudo isso daqui vai ficar bem mais claro, tá? Depois nós inclusive podemos voltar nesse arquivo e repassar essas configurações. O que eu gostaria de mostrar aqui pra vocês no primeiro momento é esse Kafka Listeners aqui, tá? Nós temos três protocolos, nós temos o plaintext, que é para comunicação entre os containers ali dentro do Docker, então se eu tenho uma aplicação que ela deseja se comunicar Com esse container do Docker, ela vai se comunicar utilizando o hostname broker e utilizando a porta 29092. Agora, para se comunicar com o controlador, nós vamos utilizar a porta 29093 e o hostname broker.

**[01:56]** E aí você me pergunta, o que é esse controller? Esse controller aqui, o controlador, como o próprio nome sugere, ele serve para coordenar o nosso cluster, porque nós estamos falando de uma aplicação distribuída. O Kafka é um sistema distribuído com vários brokers, com vários nós. Então, nós precisamos ali de um componente que coordene, que armazene, por exemplo, as informações de metadata, desse cluster e assim por diante. Antes nós tínhamos o ZooKeeper. Então, se você já teve contato com o Kafka no passado, talvez você se lembre desse componente, que era, no caso, o ZooKeeper. Agora nós podemos utilizar o próprio kreft, que é um coordenador, um controlador aqui, criado aí pela própria equipe do Kafka, tá? Então é algo já interno, nós não precisamos instalar um outro componente para ter o Kafka funcionando. E para nós nos comunicarmos de fora da nossa máquina, por exemplo, com esse container aqui do Kafka, nós vamos utilizar a porta 9092, que nós inclusive estamos expondo aqui. Bom, então por enquanto é isso que nós veremos aqui nesse Docker Compose, porém eu gostaria também de instalar aqui o Kafka UI, que é um front-end para que a gente consiga gerenciar o nosso cluster, criar tópicos, monitorar e assim por diante. Nesse primeiro momento, eu acho bem interessante, nós temos uma ferramenta de UI, até para facilitar aqui o nosso primeiro contato com o Kafka, beleza? Então, eu estou utilizando aqui o CaffePatch Kafka UI, você pode procurar aí Outros front-ends existem também, mas para o nosso curso aqui nós utilizaremos essa UI. E aqui ele traz algumas informações que é bem interessante nós lermos, tá? Mas eu deixo isso aí como tarefa de casa para você. Ele mostra como nós conseguimos rodar aqui de uma forma bem simplificada. Porém, eu gostaria de dar uma olhada aqui com vocês nas partes de configuração, tá? Vamos dar uma olhada aqui em Configuration.

**[04:00]** Aqui nós temos a explicação de todos os parâmetros do arquivo de configurações e ele mostra aqui que esse arquivo de configurações depois pode ser referenciado dentro do Docker Compose, tá? Porém, nós temos aqui exemplos de configuração. Nós conseguimos aqui acessar esse Docker Compose MD que ele traz aqui no setup.examples.config Beleza? E aqui ele traz vários emails, né? Vários Dockerfiles com configurações diversas do Kafka UI. Eu vou pegar a primeira configuração. Observe que nós temos muitas coisas aqui. O que ele está fazendo é configurando essa UI para gerenciar dois brokers, né? Dois nós aqui do Kafka, dois nós também do esquema registry, sobre o qual nós falaremos mais adiante, e também um nó do Kafka Connect.

**[04:54]** sobre o qual também nós falaremos mais adiante. Bom, nesse primeiro momento nós estamos trabalhando com um único broker do Kafka, então eu vou copiar só até essa parte aqui, só até a segunda variável de ambiente configurado. Então eu vou copiar, vou voltar aqui, beleza, e vou colar aqui dentro, tá? Nós vamos deixar aqui as próprias configurações padrões. Nós precisamos alterar esse Kafka aqui para broker, tá? Então vamos colocar aqui broker. Beleza, broker, e nós podemos apagar todos esses outros aqui, dependence on, já que nós vamos ter somente esse broker. E ele está expondo a porta 8080. Vamos salvar e agora nós vamos executar para verificar se nós temos toda a nossa configuração ok, se nós não temos nenhum problema, tá? Docker compose up-d.

**[05:45]** Se for a primeira vez que vocês estiverem aqui subindo ou baixando essas imagens, vai demorar um pouquinho, porém não é o caso aqui para mim. Então, os meus containers já estão executando. Para nós verificarmos se tudo está ok, nós faremos o seguinte, nós vamos executar aqui localhost 8080. E nós já temos a nossa UI funcionando ok e nós já temos o nosso cluster online. Observe que nós conseguimos visualizar todos os brokers que nós tivermos aqui configurado. Nós conseguimos visualizar os tópicos, inclusive criar tópicos e também monitorar os nossos consumidores.

---

← [Kafka vs Brokers tradicionais](../m02-introducao/f419-m02-a04-kafka-vs-brokers-tradicionais.md) · [Principais conceitos](../m03-visao-geral-apache-kafka/f419-m03-a01-principais-conceitos.md) →
