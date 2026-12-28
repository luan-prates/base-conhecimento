---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Apache Kafka"
modulo: "Serviços gerenciados"
aula: 2
titulo: "Kafka gerenciado na AWS"
duracao: "05:41"
status: transcrita
conteudo_id: 7225
video_id: "adc7dc56-bcf9-45c1-9219-31f5fb1515b2"
temas: []
---

# Kafka gerenciado na AWS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Apache Kafka](../f327-apache-kafka.md) › [Serviços gerenciados](f327-m05-servicos-gerenciados.md)

← [Confluent Cloud](../m05-servicos-gerenciados/f327-m05-a01-confluent-cloud.md) · [Encerramento](../m05-servicos-gerenciados/f327-m05-a03-encerramento.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente falou sobre a Confluent Cloud e como que ela consegue te ajudar no dia a dia e os serviços gerenciados com Apache Kafka. Um outro serviço também que muita gente está começando a utilizar, principalmente porque já tem todo um ambiente setado com esse vendor, é a AWS, Amazon Web Services. Vamos dar uma olhadinha aqui como é que funciona toda essa parada aqui com o Apache Kafka na AWS. Só vou navegar aqui pela página para que você consiga ter uma ideia geral. Fechou? Então vamos lá. Seguinte, meu povo. AWS, tá? Amazon MSK, ok? Amazon MSK. Amazon Managed Streaming for Apache Kafka. Pessoal, é muito interessante que a Amazon tenha criado um serviço como esse. E o porquê que eu estou dizendo isso?

**[00:57]** Porque isso só mostra a relevância do Apache Kafka nos dias de hoje. E como que é tão importante você conseguir, com a AWS, ter toda aquela infraestrutura e ao mesmo tempo ter um serviço gerenciado de Kafka ali com eles. Principalmente se você já tem uma empresa, que você trabalha na empresa que já utiliza serviços da AWS. Então, basicamente, o MSK é um serviço gerenciado de Kafka e ele fica mais naquela parte de também data analytics. Você consegue processar streams e ele tem o Amazon Kinesis Data Analytics, que consegue trabalhar de forma integrada aí também.

**[01:42]** Então, grande sacada, compatibilidade máxima com Apache Kafka, 100% gerenciada, processamento de streaming, alta disponibilidade, alta segurança e eles têm casos de estudo aqui com clientes e tudo mais. E é bem interessante aqui que ele mostra como que a Amazon trabalha com isso aqui. Basicamente, o MSK, no final das contas, é um cluster baseado nas máquinas EC2 da Amazon, que eles vão gerenciar ali pra vocês. Então, você vai conectar os produtos e os consumidores nessas máquinas e esse serviço gerenciado vai fazer tudo isso aqui pra você. Tem alguns pontos aqui importantes que eu queria que você olhasse, que é o seguinte, ele fala aqui em lowest cost e o porquê que eles estão colocando isso? Porque no final das contas, se você trabalhar com o MSK, você tem um custo mais baixo, principalmente, se eu não me engano, se você comparar com a Confluent Cloud.

**[02:49]** Agora, lembrando, esse cara é o processamento de streaming para o Kafka e só, ok? No Confluent Cloud, você tem todo aquele ecossistema em torno do Kafka. Então, aqui ele fala que você consegue começar com Kafka pagando R$2,50 por dia. A gente olhou aqui no Confluent Cloud que, dependendo do plano, você paga R$2,50, R$2,60 por hora. Então, é uma diferença bem grande e a parte de dados paga entre R$0,05 a R$0,07 por giga. Então, o ponto que eu quero dizer aqui pra vocês é o seguinte, eu não ganho nada pra vender nem Confluent, nem Amazon e etc.

**[03:39]** Eu estou falando isso porque eu já criei clusters, tanto na Amazon, quanto na Confluent e o que eu posso dizer é que o serviço da Confluent está num outro nível da Amazon. Porque o serviço da Confluent tem todo aquele aparato, que é o 5DB, o schema registry, você tem o Kafka, você tem o command-line interface. É uma coisa muito tranquila de você trabalhar. Aqui você vai ter o Kafka hardcore, você vai conseguir utilizar, vai funcionar, vai ser uma maravilha e está tudo bem, mas saiba essas principais diferenças. Sobre pricing, aqui eles têm... é duro, né? A gente normalmente brinca que pra você conseguir precificar qualquer coisa na Amazon, você tem que ter um MBA, mas pelo menos no momento que eu estou mostrando, ele mostra aqui, baseado na quantidade de memórias e de CPU, o preço por hora que você consegue pagar aqui pelo Kafka.

**[04:40]** Então eles dão aqui diversos exemplos, se eu tiver isso nesse formato e usar assim, assim, assado, eles conseguem colocar os exemplos pelo menos pra ficar um pouco mais tangível o quanto que você vai gastar. Eu acho que de uma forma ou de outra, dá uma entrada, cria um cluster, dá uma brincada, veja como é que funciona, faz a comparação, veja principalmente o que você precisa do Apache Kafka. Se você precisa de streaming mesmo, ou se você vai querer começar a incluir coisas externas. E aí nesse caso, você pode pensar na Confluence, ou você pode você mesmo fazer todas essas configurações. Então vai depender do que você precisa.

**[05:25]** Só queria dar uma pincelada realmente aqui pra vocês, pra vocês terem noção de onde você consegue encontrar serviços gerenciados do Apache Kafka. Fechadíssimo, meu povo! Então, um grande abraço e até mais!

---

← [Confluent Cloud](../m05-servicos-gerenciados/f327-m05-a01-confluent-cloud.md) · [Encerramento](../m05-servicos-gerenciados/f327-m05-a03-encerramento.md) →
