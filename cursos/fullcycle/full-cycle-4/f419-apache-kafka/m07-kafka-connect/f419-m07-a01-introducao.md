---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Apache Kafka"
modulo: "Kafka Connect"
aula: 1
titulo: "Introdução"
duracao: "04:29"
status: transcrita
conteudo_id: 17505
video_id: "907ccfc6-cd6f-4921-9c62-3de29d24311d"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Apache Kafka](../f419-apache-kafka.md) › [Kafka Connect](f419-m07-kafka-connect.md)

← [Compatibilidade Full](../m06-schema-registry/f419-m06-a09-compatibilidade-full.md) · [Tipos de Conectores](../m07-kafka-connect/f419-m07-a02-tipos-de-conectores.md) →

## Transcrição

**[00:00]** Pessoal, nós iremos agora falar um pouco sobre o Kafka Connect, que é um componente que faz parte do ecossistema do Kafka e que nos permite pover dados entre diferentes mecanismos de armazenamento ou sistemas de forma escalável e confiável. E bom, isso é interessante porque nós vamos ter muitos cenários em que nós precisamos exatamente disso, simplesmente pegar os dados de uma fonte A, seja um sistema legado, seja um banco de dados qualquer, e mover esses dados para um outro sistema, para uma outra aplicação, para um outro banco de dados, geralmente sem aplicar nenhuma regra de negócio, ele está aplicando transformações bem simples. Isso é comum, por exemplo, quando nós estamos trabalhando com CDC, Change Data Capture, que é um padrão bem comum quando nós falamos, por exemplo, em decomposição de aplicações monolíticas em microserviços, em modernização de aplicações legadas, porque nesses cenários nós temos de um lado um banco de dados antigo, um banco de dados que armazena as informações ali da sua aplicação, porém num esquema, num modelo não muito interessante, e nós queremos modernizar essa aplicação, então nós vamos ter um outro banco de dados, talvez até utilizando um outro mecanismo, talvez seja um banco de dados NoSQL, enquanto a aplicação anegada utiliza um banco de dados SQL, e nós queremos fazer a transferência desses dados. E muitas vezes nós queremos que isso aconteça enquanto as duas aplicações estão em produção. Enquanto nós temos usuários utilizando a aplicação anegada e outros utilizando a aplicação nova. Então, nós capturamos tudo o que acontece do lado esquerdo aqui nessa aplicação A, e nós queremos transmitir, nós queremos mover todos esses eventos para um banco de dados aqui da aplicação B. Então, em qualquer cenário de CDC, geralmente você vai ouvir falar sobre o Kafka Connect, que é o mais comum quando nós temos

**[01:56]** esse use case, tá? E, bom, nós não queremos, sempre que nós precisarmos remover esses dados dessa forma, nós não queremos ter que nos preocupar com criar uma nova aplicação produtora e depois criar uma nova aplicação consumidora. Temos que nos preocupar com o deploy, com o monitoramento, com a manutenção dessas duas aplicações, simplesmente para, de um lado, ler e produzir dados no Kafka e, no outro, ler do Kafka e produzir e salvar, persistir em outro banco de dados. Então, nós podemos utilizar o Kafka Connect, que nos auxilia com isso. Através dele, nós não precisamos escrever os códigos ou o código do produtor e nem o código do consumidor. Somente através de configurações, nós conseguimos configurar os nossos conectores para que eles transmitam esses dados entre esses diferentes sistemas. É fácil a integração entre esses sistemas.

**[02:52]** Bom, os principais componentes são os conectores, eu já até mencionei, falei sobre os conectores, que são plugins onde nós configuramos como acontecerá a conexão, a comunicação com esses sistemas externos. Então, com um banco de dados, por exemplo, para o Oxigris, onde nós vamos ler esses dados do Postgres, ou então com o banco de dados MongoDB, que é onde nós vamos escrever os dados. Então, nós temos esses conectores que nós configuramos para que eles façam essa integração com esses sistemas externos. Nós temos as tasks, que são as unidades de trabalho responsáveis por mover os dados, então todo esse processo acontece dentro das tasks. Nós temos os workers, que são os processos que de fato vão executar essas tasks. Esses workers geralmente estão distribuídos em um cluster, então nós conseguimos escalar o...

**[03:45]** o Kafka Connect, nós conseguimos criar vários workers e dentro desses workers nós conseguimos ter várias tasks, então nós conseguimos deixar o nosso trabalho paralelo, garantindo uma melhor performance. E nós temos também os transforms. Então, caso você precise aplicar alguma alteração simples, sei lá, remover um campo, ou então alterar o nome de um campo, você pode utilizar um transform para facilitar a sua vida. Agora, se você tem uma regra de negócio, algo mais complexo, geralmente compensa você criar pelo menos um consumidor que vai tratar esses dados corretamente. Os conectores são gerenciados através da API RACH do Kafka Connect. Então, nós vamos precisar entender como essa API funciona.

---

← [Compatibilidade Full](../m06-schema-registry/f419-m06-a09-compatibilidade-full.md) · [Tipos de Conectores](../m07-kafka-connect/f419-m07-a02-tipos-de-conectores.md) →
