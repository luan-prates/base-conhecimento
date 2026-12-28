---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 3
titulo: "Casos de Uso"
duracao: "05:26"
status: transcrita
conteudo_id: 17303
video_id: "dafc16df-136b-4eb2-9aec-752c947c6b55"
temas: []
---

# Casos de Uso

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Introdução](f419-m02-introducao.md)

← [História e evolução do Kafka](../m02-introducao/f419-m02-a02-historia-e-evolucao-do-kafka.md) · [Kafka vs Brokers tradicionais](../m02-introducao/f419-m02-a04-kafka-vs-brokers-tradicionais.md) →

## Transcrição

**[00:00]** Pessoal, no próprio site do Kafka, kafka.apache.org, nós temos vários casos de uso que eu achei bem interessantes e eu gostaria de trazer aqui para vocês nessa aula. O primeiro caso de uso é o de troca de mensagens, o tradicional, um sistema de mensageria. O Kafka pode ser utilizado como um sistema de mensageria tradicional sem nenhum problema. Então ele compara o Kafka ao ActiveMQ e ao ReptMQ. É claro que o mecanismo interno de funcionamento do Kafka é diferente desses outros sistemas, porém você consegue atingir os mesmos resultados. Você consegue trabalhar com o Kafka, assim como você trabalha com o ActiveMQ ou o ReptMQ, para que você consiga desacoplar produtor do consumidor. Agora eles não precisam mais conversar diretamente um com o outro, e eles conversam, na verdade, com esse broker centralizador, que é o Kafka. Você também pode utilizar o Kafka para rastrear atividades do usuário na sua aplicação e para coletar métricas. Esses daqui são os dois casos de uso que nós mencionamos na aula anterior, que foram justamente os cenários ali que originaram, que deram o pontapé inicial para a criação do Kafka, que aconteceu lá no LinkedIn. Nós temos também a possibilidade de utilizar o Kafka para agregar logs. Então, imagina várias aplicações, vários sistemas sendo executados em um datacenter. Você precisa processar os logs de todas essas aplicações, Mas é muito difícil você criar ali um coletor de logs que se conecta a todas essas aplicações. O ideal, então, é você utilizar um sistema centralizador, um broker, que nesse caso é o Kafka. O Kafka vai receber os logs de todos esses sistemas, ele tem suporte para isso, afinal de contas ele é um sistema distribuído muito poderoso.

**[01:42]** O Kafka agrega todas essas informações de diferentes fontes e você então pode criar aplicações que vão consumir, que vão processar, que vão analisar todos esses logs. Você também consegue utilizar o Kafka de uma forma geral para processamento de stream. Eu utilizei aqui o Google Translate para traduzir e ele acabou traduzindo o stream para fluxo, ok? Mas às vezes fica um pouco estranho, né? Fluxo. Mas a ideia aqui é processamento de stream de forma geral. Ele dá a ideia aqui, por exemplo, de... um pipeline de processamento para recomendação de artigos, de notícia, então ele precisa ali processar uma grande quantidade de artigos para que ele crie as recomendações e nesse cenário a utilização do Kafka é bem interessante. Nós podemos utilizar o Kafka também quando nós estamos aplicando event sourcing na nossa aplicação, talvez você não conheça, mas event sourcing É um estilo arquitetural, podemos dizer assim, onde cada mudança de estado da nossa aplicação, nós registramos essa mudança de estado, tá? Então, tudo que acontece na aplicação, ela fica registrada, fica salvo, de tal forma que você consegue, inclusive, restaurar o estado da aplicação, simplesmente lendo esses logs, essas alterações de trás para frente, e o Kafka, ele pode servir para agregar todos esses logs, todas essas mudanças de estado e você conseguir fazer esse replay ou essa restauração de estado no seu sistema, caso necessário. E ele serve também para registrar commits. Ele pode servir ali como ferramenta de lock commit. Então, aqui ele dá o exemplo de uma aplicação distribuída, onde você tem vários nós processando determinadas atividades. Se um desses nós falha, O próximo nó que vai assumir aquela atividade precisa saber de onde ele deve recomeçar aquela atividade. Então, esse cluster de nós pode utilizar o Kafka para armazenar ali aquilo que já foi completado, para registrar os logs das atividades que já foram completadas, de tal forma que eles conseguem depois recomeçar uma determinada atividade de onde ela parou, de onde ela foi interrompida.

**[03:46]** Bom, esses daqui são alguns cenários, tá? Aqui no site da Confluent, ele também traz alguns cenários, só que aqui ele traz por setores. Então, ele mostra aqui, por exemplo, que o Kafka é utilizado no setor bancário para detecção de fraude em tempo real, no setor do varejo para gerenciamento de estoque. Ele pode ser utilizado também no setor de seguros, no setor aqui da saúde, para monitoramento em tempo real. Então, em sistema de monitoramento em tempo real, o Kafka, ele realmente é bem interessante. Observe que esse real-time aqui ele aparece várias vezes nos use cases do Kafka. Nós temos a parte de IoT, então nós sabemos que dispositivos de IoT coletam muitas informações, transmitem aí muitas informações em tempo real e às vezes você utiliza vários dispositivos e todos eles precisam ser Todos eles enviam essas informações, então essas informações precisam ser coletadas e processadas. O Kafka também é excelente para esse caso de uso. E nós temos aqui também na área de telecomunicações. E ele também mostra algumas empresas que utilizam o Kafka, né? Uber, Lyft.

**[04:54]** Temos o Twitter, temos o Splunk, temos Netflix, temos o Walmart e Tesla. Então são empresas realmente bem grandes que confiam no Kafka para o processamento dos seus dados, para os seus pipelines de dados. Então, esses daqui são alguns use cases. Talvez ainda esteja um pouco abstrato como o Kafka pode ajudar a solucionar esse problema, mas à medida que nós passarmos aqui as aulas e eu explicando para vocês como o Kafka funciona, isso provavelmente vai se tornar um pouco mais claro.

---

← [História e evolução do Kafka](../m02-introducao/f419-m02-a02-historia-e-evolucao-do-kafka.md) · [Kafka vs Brokers tradicionais](../m02-introducao/f419-m02-a04-kafka-vs-brokers-tradicionais.md) →
