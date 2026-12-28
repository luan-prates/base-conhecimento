---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Introdução"
aula: 4
titulo: "Dinâmica de funcionamento"
duracao: "06:52"
status: transcrita
conteudo_id: 7184
video_id: "c3835062-cce9-4275-b45c-6a4167950e99"
temas: []
---

# Dinâmica de funcionamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Introdução](f327-m01-introducao.md)

← [Os super poderes do Kafka](../m01-introducao/f327-m01-a03-os-super-poderes-do-kafka.md) · [Tópicos](../m01-introducao/f327-m01-a05-topicos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou um pouco dos superpoderes do Kafka e também entendeu um pouco melhor quais são as empresas que estão utilizando essa solução. E agora eu quero falar com você sobre a dinâmica básica de funcionamento que o Kafka tem aqui pra gente. Então vamos entender porque de forma geral a ideia é simples. O grande ponto é que tem muitos detalhes durante todo esse ciclo e é isso que você tem que começar a entender como que isso funciona. Como que a ideia funciona do Kafka? Eu tenho um produtor. O produtor é o que? É o cara que está produzindo o evento. Então vamos partir do princípio que a gente tem o exemplo claro de um e-commerce. Então o cara faz o processo de checkout, faz o pagamento e eu tenho que emitir a nota fiscal.

**[00:57]** Então vamos imaginar que saiu o evento do pagamento e esse evento vai ter que ser guardado no local. E o sistema da nota fiscal vai ficar acessando esse local para ver todas as compras e quando tiver uma nova compra ele emite a nota fiscal. Esse que é o grande ponto. Tem dois sistemas completamente diferentes. Então o que o Kafka consegue fazer? Ele consegue ser o sistema intermediário, ele consegue pegar os eventos e disponibilizar esses eventos para pessoas que queiram ler esse evento. Então por conta disso a gente tem um camarada que é o produtor, que é o cara que está produzindo o evento ou seja nesse caso o checkout, o sistema que faz o pagamento. E eu tenho um consumer que é o cara que quer estar interessado naquela mensagem ou seja o consumidor da mensagem. Então eu tenho o produtor de um lado, o consumidor do outro e ao invés desses caras falarem diretamente eles falam para o intermediário que é o Kafka. O que você tem que entender é que o Kafka não é simplesmente o Kafka. O Kafka é um conjunto de máquinas.

**[02:11]** Ele é um cluster. E esse cluster é formado de nós. Esses nós do cluster a gente chama de broker. Então quando eu estou falando em Kafka, eu estou falando nos Kafkas brokers, ou seja, eu tenho essas máquinas e essas máquinas são as máquinas que processam e conseguem armazenar e conseguem fazer tudo aí com os nossos eventos. Então o que acontece? O produtor pega a mensagem, manda a mensagem para o Kafka e obviamente essa mensagem ela vai cair em um broker e vai ficar guardado em um banco de dados. O mais louco de tudo é que cada broker desse também tem o seu banco de dados. Então eventualmente quando eu mando uma mensagem, essa mensagem pode ficar no broker A, às vezes pode ficar no broker B, às vezes fica no broker C, mas o grande ponto é que cada broker é uma máquina.

**[03:02]** Aí o que acontece? O consumidor ele vai lá e acessa esse broker. Então olha só, a gente tem que tomar cuidado e entender alguns aspectos. Tem algumas pessoas que ficam com dúvida em relação a isso. O Kafka não envia nenhuma mensagem para ninguém. Às vezes a gente fica ali naquela pegada tipo pub-sub, alguém ficar notificando, qualquer coisa desse tipo. Não. O que acontece é o seguinte, o producer manda a mensagem e a mensagem fica guardada no banco de dados. O consumer acessa o Kafka e lê esse banco de dados e pega essa informação. Então o Kafka não fica distribuindo mensagem, nada disso. Ele guarda a mensagem e o consumidor vai ler essa mensagem.

**[03:51]** Então essa que é a ideia básica dos conceitos quando a gente está falando aí do Kafka. Se você entendeu bem o que é producer, o que é consumer, que o producer manda a mensagem, o consumer lê essa mensagem, não é que o Kafka envia mensagem, mas o consumer vai lá e lê essa mensagem. Eu acho que esse vídeo já caiu muito bem aqui pra gente. Agora um aspecto que eu tenho que deixar bem claro aqui pra você é o seguinte, normalmente quando você for colocar um cluster em produção no Kafka, a recomendação mínima pra você botar em produção são três máquinas, três brokers. Então isso aí é extremamente importante a gente colocar. Um outro ponto importante também, só pra que você consiga ter um contexto.

**[04:40]** Esses brokers se comunicam o tempo inteiro. Como que eu vou saber em qual broker a mensagem vai parar? Qual broker que fica armazenando isso aqui? Como que esses caras se comunicam? Como é que funciona toda essa história? Como tem o endereçamento? Se eu colocar mais uma máquina, como que sabe que essa máquina entrou no cluster? Então o que acontece? O Kafka ele precisa de um sistema que ajude a gerenciar todo esse processo. Como que esses brokers se comunicam, como que é feita as prioridades, como ele sabe se uma máquina está online ou não. Se não está, ele já tem que tirar essa máquina pra ninguém tentar mandar a mensagem pra ela. E o que que a gente tem? A gente tem um cara que é um outro projeto da PAH chamada de Zookeeper. O Zookeeper é um sistema de service discovery, ele faz uma porrada de coisa e ele auxilia o Kafka nessa história.

**[05:35]** Wesley, mas por que você não colocou o Zookeeper aqui nessa imagem? Por quê? Porque o Zookeeper ele está, vamos dizer, de saída. O Kafka está querendo a sua independência e fazer todo esse processo por ele mesmo. Então não estou colocando o Zookeeper aqui, mas é muito comum que você vá pegar sistemas com Kafka que vai ter o Zookeeper rodando, vai ser muito comum você pegar, por exemplo, docker-compose, por exemplo, a gente vai subir, vai ter ali instâncias do Zookeeper, mas você saiba que esse cara ele está ali para fazer um meio de campo ali para os brokers se comunicarem e tudo mais, mas esse cara aí, conforme o tempo vai passando, vai ficar mais comum esse cara aí desaparecer. Então se você vê um tal Zookeeper, saiba aí do que eu estou falando. Show de bola? Então essa foi a dinâmica básica de como o Kafka funciona e agora a gente vai começar a dar um zoom em toda essa situação para começar a entender esses pormenores. E são nesses detalhes que realmente vão fazer a diferença para você usar o Kafka com mais ou com menos eficiência.

**[06:48]** Maravilha? Um grande abraço, então vamos lá para o nosso próximo vídeo.

---

← [Os super poderes do Kafka](../m01-introducao/f327-m01-a03-os-super-poderes-do-kafka.md) · [Tópicos](../m01-introducao/f327-m01-a05-topicos.md) →
