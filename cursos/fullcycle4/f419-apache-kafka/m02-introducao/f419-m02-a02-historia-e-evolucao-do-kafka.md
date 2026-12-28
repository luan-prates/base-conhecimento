---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 2
titulo: "História e evolução do Kafka"
duracao: "06:26"
status: transcrita
conteudo_id: 17302
video_id: "11bd97be-56e6-4187-ad5b-9a19ff5515c8"
temas: []
---

# História e evolução do Kafka

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Introdução](f419-m02-introducao.md)

← [O que é o Apache Kafka](../m02-introducao/f419-m02-a01-o-que-e-o-apache-kafka.md) · [Casos de Uso](../m02-introducao/f419-m02-a03-casos-de-uso.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai falar sobre a origem do Kafka, até para que a gente consiga entender um pouco da necessidade que levou à criação desse ecossistema que nós conhecemos como Kafka hoje. Certo? Nós vamos começar aqui, então, em 2010, lá no LinkedIn, que estava ali em crescimento, estava se expandindo, e nessa empresa eles tinham basicamente dois sistemas que precisavam de algumas melhorias. Ele tinha um sistema que era responsável por coletar métricas de diversas fontes, de diversos servidores, e essa coleta de métricas funcionava da seguinte forma. Periodicamente, esse sistema se conectava aos outros servidores, aos servidores que estavam de fato rodando as aplicações do LinkedIn, e pedia para esses servidores as métricas e agregava todas essas métricas.

**[00:48]** Porém, você já pode imaginar que esse tipo de arquitetura é um pouquinho complicado, porque eu tenho um acoplamento entre o coletor de métricas e as demais aplicações. Esse sistema que coleta as métricas precisa conhecer as demais aplicações. Então, é um pouquinho difícil de escalar à medida que a empresa cresce, que o número de sistemas cresce, esse coletor de métricas começa a ficar um pouco mais complexo e começa a gerar um pouco de gargalo. E um outro problema que eles tinham também era relacionado a um sistema que fazia o tracking da atividade dos usuários. Então, à medida que os usuários iam interagindo lá na página do LinkedIn, o front-end coletava diversas métricas e diversas informações relacionadas à atividade do usuário ali na página e de tempos em tempos publicava todas essas informações, esse batch de atividades do usuário para os servidores do back-end. Tudo isso, então, acontecia nos servidores do front-end e de tempos em tempos, não dava para fazer isso em tempo real por questões de performance e mesmo fazendo em batches isso também já era problemático, já estava gerando um pouco de gargalo aí nas aplicações do LinkedIn.

**[02:01]** Bom, eles pensaram, então, num esquema, numa arquitetura baseada em PubSub, Publish Subscribe, e eles até fizeram uma avaliação do ActiveMQ, que era um dos sistemas mais conhecidos na época quando nós falávamos em brokers de mensageria. Porém, eles verificaram que aquele sistema, naquela época, não atenderia à necessidade deles, até por questões de performance e de volumetria de informações que o LinkedIn precisava manipular, precisava processar. Por isso, eles resolveram criar a própria versão deles e com objetivos bem específicos, que nortearam o desenvolvimento do Kafka e que tornaram o que ele é hoje. Bom, eles queriam primeiro desacoplar produtores e consumidores usando push e pull. O que isso significa? Os produtores fariam o push, ou seja, eles enviariam as mensagens, os eventos para um broker, para um sistema central. E os consumidores fariam o pull, ou seja, eles pediriam para o broker as mensagens que eles gostariam de receber, os eventos que eles gostariam de receber. Então, nós temos um desacoplamento. Agora, o produtor não precisa conhecer o consumidor e o consumidor não precisa conhecer o produtor. Nós temos esse broker que centraliza tudo.

**[03:21]** Bom, nós temos aqui também a persistência de mensagens no broker e esse ponto é muito importante porque difere da maioria dos sistemas que nós conhecemos hoje de mensageria. Porque geralmente quando nós falamos de um sistema de filas, por exemplo, nós produzimos um evento ou uma mensagem em uma fila, nós temos um consumidor que recebe essa mensagem. Quando ele recebe essa mensagem e processa, ele exclui a mensagem da fila para que ela não seja processada de forma duplicada. Essa mensagem, ela geralmente não fica persistida no broker. Ela é processada pelo consumidor. Se o consumidor quiser persistir a mensagem ou processar e persistir ali algumas informações relacionadas àquela mensagem, isso é por conta do consumidor. Mas a mensagem não fica ali no broker após o consumo. Se ela não for excluída, ela será processada de maneira duplicada.

**[04:11]** Agora, aqui no Kafka, nós temos a necessidade de persistir no broker. Bom, nós temos a necessidade também de ter um auto-throwput. Afinal de contas, nós estamos falando de muitas informações. Então, imagina vários sistemas enviando métricas o tempo todo ou coletando todas as atividades que todos os usuários da plataforma estão realizando ali no seu front-end. Então, é realmente algo que precisa atender a uma grande quantidade de dados, um auto-throwput. nós temos também a necessidade de escalabilidade horizontal. Então agora eu estou falando ali de adicionar instâncias do meu broker ao invés de simplesmente fazer uma escalabilidade vertical, que é simplesmente aumentar os recursos computacionais de uma única máquina. Agora eu estou falando de escalabilidade horizontal, que adiciona um certo nível de complexidade, mas que traz vários benefícios.

**[05:05]** Bom, já no final de 2010, houve a publicação do Kafka no GitHub como um projeto open source. Então, eles desenvolveram lá dentro do LinkedIn, começaram a utilizar, viram o potencial que tinha esse projeto e publicaram no GitHub como projeto open source para a comunidade. Em 2011, o projeto foi aceito pelo Apache Software Foundation, o ASF, e já em 2012, no ano seguinte, ele já se tornou um projeto de nível superior da ASF pelo potencial que tinha. Em 2014, os desenvolvedores do Kafka fundaram a Confluent, que oferece suporte e treinamento às empresas que querem utilizar o Kafka. Então, aqueles desenvolvedores que trabalharam ali na criação do Kafka saíram do LinkedIn e fundaram a Confluent, que provavelmente você já conhece, já ouviu falar. Hoje em dia, inclusive, ele já tem um serviço de cloud que oferece o Kafka como um serviço na nuvem e oferece também vários outros serviços. É toda uma plataforma oferecida como serviço, o que é bem interessante, pode ser bem interessante em algum cenário, já que você não precisa gerenciar a infraestrutura. Tudo isso é feito lá pela equipe do Confluent. Basta você utilizar o Kafka e não se preocupar com infraestrutura. Beleza? Então, essa aqui foi a história e um pouco da evolução do Kafka através do tempo.

---

← [O que é o Apache Kafka](../m02-introducao/f419-m02-a01-o-que-e-o-apache-kafka.md) · [Casos de Uso](../m02-introducao/f419-m02-a03-casos-de-uso.md) →
