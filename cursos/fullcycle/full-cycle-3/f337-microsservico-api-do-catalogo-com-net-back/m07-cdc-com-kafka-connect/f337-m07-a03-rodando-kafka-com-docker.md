---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC com Kafka Connect"
aula: 3
titulo: "Rodando kafka com docker"
duracao: "08:18"
status: transcrita
conteudo_id: 11827
video_id: "4e13fe99-a9e2-4282-81d2-8e36b950054d"
temas: []
---

# Rodando kafka com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC com Kafka Connect](f337-m07-cdc-com-kafka-connect.md)

← [Conceitos básicos do Kafka](../m07-cdc-com-kafka-connect/f337-m07-a02-conceitos-basicos-do-kafka.md) · [Conceitos básico do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a04-conceitos-basico-do-kafka-connect.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso e bom, na aula de hoje nós vamos criar o Docker Compose File para rodar o Kafka, tá? Mas antes disso eu gostaria simplesmente de fazer um ajuste aqui na estrutura de pastas do nosso projeto. Na verdade eu vou criar uma pasta chamada Sandbox. Hoje nós vamos colocar ali tudo relacionado ao nosso ambiente de Sandbox, tá? Os arquivos Docker Compose que nós iremos criar, uma vez que nós criaremos mais de um Docker Compose para a gente conseguir manter um pouco mais organizado o nosso projeto, tá? Então vamos lá! Vamos criar primeiro aqui um diretório, e esse diretório será o diretório Sandbox. Vamos manter dessa forma, Sandbox. E aqui eu vou só abrir a solution, tá? Já estou com a solution aberta aqui na verdade, no Hider.

**[00:46]** É a nova IDE que eu estou utilizando aqui, estou testando o Hider, estou gostando bastante, tá? Primeira vez que eu estou utilizando, então como tinha muita gente utilizando, eu estava ouvindo bastante falar, estava ouvindo falar bastante na verdade, né, do Hider, eu resolvi utilizar e testar essa IDE aqui. Então a partir de agora nós estaremos utilizando, tá? O Hider, porém, você pode continuar aí utilizando o Visual Studio, caso seja esse o caso, ou mesmo o Visual Studio Code, tá? O editor aqui é indiferente. Porém antes, eu gostaria simplesmente de remover esse arquivo daqui, eu vou excluir esse arquivo categoria index do projeto que nós colocamos dentro de uma solution folder chamada env. Vou excluir simplesmente da solution, tá? Não vou excluir esse arquivo lá do diretório, vou dar um exclude aqui.

**[01:32]** Agora eu vou renomear esse diretório env para Sandbox, tá? Beleza? Lembrando que, novamente, esse daqui é simplesmente uma solution folder, esse diretório não é criado aqui no projeto, apesar que nós criamos ele aqui para a gente manter uma compatibilidade entre as pastas da nossa solution e as nossas solution folders, beleza? Vamos mover aqui esses dois arquivos, categoria index e docker-compose, eu vou cortar eles aqui, vou recortar eles, vou mover eles para Sandbox, porém antes eu vou adicionar uma nova pasta que será ELK, melhor dizendo, que é referente ao Elasticsearch, tá? Vou colocar aqui, uma vez que esse categoria index é a definição do mapping do índice de categoria, e esse docker-compose é a definição do nosso container do Elasticsearch, tá?

**[02:28]** Então, beleza? Eu tenho aqui já ELK, eu vou criar um novo diretório, e esse diretório será chamado Kafka, onde nós iremos ter um docker-compose para o Kafka, tá? Então eu vou copiar esse docker-compose file aqui para dentro dessa pasta Kafka, tá? Beleza? Agora eu vou voltar na solution e eu vou adicionar esses itens aqui na nossa solution, tá? Então vamos lá, aqui existem item, e aqui eu vou selecionar, na verdade eu vou cancelar aqui, vou criar uma nova solution folder, chamada ELK, para a gente ter a mesma estrutura de pastas, vou adicionar agora uma outra, uma outra solution folder, Kafka, e vou adicionar aqui os arquivos para cada uma dessas pastas, tá? Primeiro ELK, beleza?

**[03:17]** Então eu tenho os dois arquivos aqui, deixa eu só adicionar eles ao git, beleza? E eu vou também adicionar aqui o docker-compose que nós criamos para o Kafka, existem item, Kafka, beleza? Vou adicionar esse cara também ao git, add, e perfeito. Bom, agora o nosso próximo passo é alterar o docker-compose que nós acabamos de adicionar na pasta Kafka. Então eu vou abrir o arquivo docker-compose e eu vou substituir o conteúdo desse arquivo por essa definição aqui, tá? Os serviços que nós estamos definindo aqui são os seguintes, zookeeper, que é um serviço responsável por fazer a coordenação dos nós em um cluster, tá? Então o Kafka depende do zookeeper para funcionar como um sistema distribuído, então nós precisamos adicionar ele aqui, porém em breve o Kafka vai lançar uma versão em que não será necessário mais obrigatoriamente utilizar o zookeeper, tá?

**[04:13]** Porém por enquanto nós vamos utilizar o zookeeper aqui, ainda é necessário. Nós temos também a definição do Kafka, tá? Onde nós fazemos o mapeamento das portas 9092 e 9094, fazemos um byte para as mesmas portas aqui de dentro do container, nós definimos aqui um ID para o Kafka broker, um replication factor de 1, dessa forma nós não teremos aí replicação, né, replicação das nossas partições. Nós temos aqui a conexão com o zookeeper que roda na porta 2181, temos também a definição de portas internas e externas, temos o mapeamento do host para a porta 172.17.01 e temos aqui a definição da nossa network, referenciando a network catalog API, que nós utilizamos aqui também no nosso Elasticsearch, tá?

**[05:03]** Inclusive eu alterei ele aqui, ele estava definido de uma outra forma, ele estava definido como network default, eu coloquei a definição agora como catalog API e deixei external true, beleza? Então, vamos voltar aqui, temos essa dependência, né, com essa network e temos também o mapeamento de volumes, tá? Volume Kafka01 mapeado para varlib KafkaData e eu defino esse volume aqui embaixo também no nosso Docker Compose. E eu tenho também a definição do Control Center, tá? Esse Control Center aqui, ele nos fornece uma interface gráfica através da qual nós conseguimos fazer o gerenciamento do nosso cluster Kafka, nós conseguimos criar tópicos, gerenciar essas partições e assim por diante, então é uma ferramenta bastante interessante.

**[05:49]** E aqui de novo eu reforço, tá? Toda essa explicação aqui, todo esse conteúdo que eu estou passando, o Wesley passa em muito mais detalhes, mostra isso em muito mais detalhes lá no curso sobre Kafka, tá? Então a ideia aqui é simplesmente dar o Overview, criar o arquivo e deixar ele aqui pronto para você utilizar, então não precisa pausar aí, tentar copiar e gerar isso na mão, não. Vai lá no repositório da nossa aplicação e simplesmente faça o download desse arquivo do Docker Compose, tá? Vamos somente testar, eu vou rodar aqui todos esses services. Beleza, todos eles já se iniciaram, eu já havia rodado anteriormente, então é por isso que iniciou bem rápido, tá? Então as imagens já haviam sido baixadas e é por isso que não demorou. Agora eu vou acessar o Control Center aqui no navegador, tá?

**[06:38]** Deixa eu só conferir a porta, porta 9021. Então deixa eu voltar aqui no navegador, eu vou acessar aqui localhost, localhost 9021. Bom, ainda não subiu, né? Vamos esperar um pouquinho, o Kafka demora um pouquinho para subir, tá? Nós podemos ver aqui que estão sendo gerados vários logs, ainda está subindo, está rebalanceando aqui o Control Center. Beleza, vamos verificar se agora já subiu, ainda não. Deixa eu voltar aqui, vamos verificar se não tem nenhum erro, tá? Temos aqui uma série de logs relacionados ao Control Center, relacionados a rebalanceamento.

**[07:27]** Vamos voltar. Bom, eu vou aguardar um pouquinho, tá? Esse processo ele sempre demora. Eu vou pausar aqui e logo em seguida eu volto para a gente dar uma olhada no Control Center. Depois de alguns segundos o nosso Control Center já está disponível aqui e nós já podemos visualizar o cluster aqui no nosso dashboard, tá? Podemos ver que existem 53 tópicos, sendo que 50 desses tópicos são criados aqui automaticamente pelo Control Center e 3 deles são do Kafka Connect, que eu já havia configurado anteriormente e criado anteriormente, tá? Uma vez que nós temos, eu tenho mapeado aqui o volume do Kafka, eu não perdi esses tópicos. Mas nós vamos falar sobre o Kafka Connect na próxima aula. O que importa é que agora o Kafka está rodando aqui no nosso Docker e a gente já tem o nosso ambiente quase todo preparado, tá?

**[08:14]** Espero que você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Conceitos básicos do Kafka](../m07-cdc-com-kafka-connect/f337-m07-a02-conceitos-basicos-do-kafka.md) · [Conceitos básico do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a04-conceitos-basico-do-kafka-connect.md) →
