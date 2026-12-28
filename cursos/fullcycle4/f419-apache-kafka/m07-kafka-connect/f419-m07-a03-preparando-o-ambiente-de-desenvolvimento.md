---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 3
titulo: "Preparando o ambiente de desenvolvimento"
duracao: "05:48"
status: transcrita
conteudo_id: 17507
video_id: "621d2c78-5605-4347-8883-1826c6506b36"
temas: []
---

# Preparando o ambiente de desenvolvimento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Kafka Connect](f419-m07-kafka-connect.md)

← [Tipos de Conectores](../m07-kafka-connect/f419-m07-a02-tipos-de-conectores.md) · [Criando um source connector](../m07-kafka-connect/f419-m07-a04-criando-um-source-connector.md) →

## Transcrição

**[00:00]** Pessoal, agora nós iremos preparar o nosso ambiente de testes e desenvolvimento. Bom, para o nosso exemplo prático, nós utilizaremos os conectores do Debian. Tanto o Source Connector quanto o Sync Connector nós iremos obter aqui a partir do Debian. Então, na aula anterior, eu mostrei para vocês um slide onde eu citei o Debezium como um exemplo de source connector, mas, na verdade, o Debezium vai além disso. Ele oferece vários source connectors e alguns sync connectors. Então, eu recomendo que você dê uma olhada aqui na documentação do Debezium. Acesse debezium.io e deu uma lida aqui nessa documentação que é muito importante, tá? Você pode observar que nós temos várias configurações, inclusive serialização em Avro. Então, nós conseguimos juntar aquilo que nós aprendemos ali sobre esquema Registry e Avro aqui também com o Dbizio. Agora, o mais importante mesmo são os source connectors. Então, observe que nós temos uma lista bem extensa aqui de conectores MySQL, MariaDB, MongoDB, Postgre e assim por diante. E cada um desses conectores tem as suas particularidades, tem ali uma forma específica de trabalhar com eles. Então, não tem como nós passarmos por todos eles, obviamente. A ideia aqui é nós criarmos um exemplo para que vocês entendam a lógica e depois quando vocês precisarem de criar o próprio conector aí, utilizar um source connector específico, basta que vocês acessem aqui a documentação e entendam como funciona. Além disso, nós temos também alguns sync connectors, na verdade, atualmente nós temos somente dois, JDBC e MongoDB sync. Nós iremos utilizar o MongoDB.

**[01:35]** E para source nós vamos utilizar o Postgre. Então, nós temos aqui toda a documentação relativa ao Postgre. Observe que é uma documentação bastante extensa, tá? Então, tem muito conteúdo aqui, muita coisa para customizar e para entender, beleza? Mas a ideia não é nós entrarmos aqui em detalhes sobre Debisium, até porque nós teríamos que falar um pouco mais especificamente sobre CDC de uma forma mais geral, entender aqui quais são os e-mails transmitidos e assim por diante. Então, nós não entraremos em muitos detalhes. Bom, para nós prepararmos o nosso ambiente, é claro que nós iremos utilizar o Docker, então você já está acostumado aí, sempre que você precisa de utilizar algum serviço externo, nós vamos utilizar o Docker para isso. Bom, eu preparei aqui um outro Docker Compose, Docker Compose Connect, onde nós teremos um único broker, já que nós vamos precisar de vários containers. Eu economizei aqui no Kafka, então criei somente um broker, mas a configuração é basicamente a mesma que nós tínhamos no outro Docker Compose.

**[02:38]** Nós teremos aqui também o Postgres. Observe que eu estou utilizando a versão 16 e a diferença está aqui em Command. Se você já trabalhou com Postgres, essa definição aqui é uma definição comum para você, mas talvez você não tenha visto essa parte aqui, que é a parte de Write Ahead Log. Então, antes de qualquer persistência, de fato, nas tabelas do banco de dados, o post ele escreve num arquivo de log. Então, ele escreve ali as transações em um arquivo de log. E é esse arquivo de log que é utilizado pelo Debian. Porém, existem níveis de escrita que são aplicadas. Existe ali o nível mínimo, depois existe o intermediário e existe esse logical. E para que o Debian funcione, o nível aqui do WAL deve ser logical. Então, é por isso que nós temos essa configuração. Configuramos volumes aqui.

**[03:31]** Temos um init também, porque nós vamos ter um script de inicialização, com a criação de um esquema e também de uma tabela. Nós temos a definição aqui da imagem do Mongo, também bem simples. Temos aqui o nosso volume, nada de mais. Temos uma UI também para o Mongo, para que a gente consiga visualizar os registros que forem salvos no Mongo. E aqui nós temos o Kafka Connect de fato. Essa imagem aqui é uma imagem que já nos traz tanto o Kafka Connect quanto o Debian. Então, nós não vamos precisar configurar de fato o plugin, instalar esse plugin, não. Nós já teremos tudo aqui nessa imagem, tanto o Kafka Connect como o Debian, tá? Então, Só para diferenciar, talvez isso não tenha ficado muito claro, a diferença entre o Debian e o Kafka Connect. Bom, o Debian é responsável por, de fato, ler o arquivo de log do banco de dados, capturar todos os eventos de alteração de dados ali na sua fonte de dados, e então transmitir para o Kafka, ou então ler do Kafka, se nós estivermos falando de um SIG connector, ler do Kafka e salvar em um banco de dados específico. Agora, quem orquestra Esses conectores, ou source connectors ou sync connectors, é o Kafka Connect. Então, o Kafka Connect vai subir os workers, subir as tasks, colocar o Debian para ser executado, colocar, na verdade, os conectores configurados para serem executados. E é através do Kafka Connect que nós configuramos esses conectores. Então, o Debian fornece os conectores, o Kafka Connect orquestra esses conectores, ele gerencia os conectores para nós.

**[05:12]** Então, nós temos aqui a configuração, não vou entrar muito em detalhes aqui em environments, tá? Eu recomendo que você realmente baixe aqui o arquivo, o arquivo YAML e rode aí na sua máquina. E nós temos, finalmente, o KafkaBatchUI, onde nós estamos apontando também para o Kafka Connect. Nós poderíamos gerenciar ali o... o Kafka Connect por essa UI, mas nós faremos pela API. Nós aprenderemos aqui pela API, mas poderíamos fazer também por essa UI.

---

← [Tipos de Conectores](../m07-kafka-connect/f419-m07-a02-tipos-de-conectores.md) · [Criando um source connector](../m07-kafka-connect/f419-m07-a04-criando-um-source-connector.md) →
