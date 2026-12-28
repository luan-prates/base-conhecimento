---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Testcontainers Module"
aula: 3
titulo: "Modules com LocalStack"
duracao: "07:26"
status: transcrita
conteudo_id: 16977
video_id: "b22898ad-a6d5-4ba2-b583-629b200e5963"
temas: []
---

# Modules com LocalStack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Testcontainers Module](f412-m04-testcontainers-module.md)

← [Modules com PostgreSQL](../m04-testcontainers-module/f412-m04-a02-modules-com-postgresql.md) · [Modules com Playwright](../m04-testcontainers-module/f412-m04-a04-modules-com-playwright.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos ver outro exemplo de modus utilizando o LocalStack, que é uma ferramenta que provê um ambiente simulado da AWS que pode ser executado na sua máquina. Então, você pode acessar serviços como o de mensageria, como o SQS ou até o S3 para armazenamento de arquivos, sem ter que se conectar na sua cloud, ficar criando conta, várias configurações sendo feitas e até correndo o risco de conectar na cloud em produção. Enfim, o local stack é muito famoso. Aqui na parte de módulos, podemos ver que ele tem essa certificação, esse selo que está aqui. A LocalStack também é uma empresa, então ela está certificando que essa disponibilização do test containers do LocalStack está ok, é segura, está sendo bem feita. E nós temos a disponibilidade para essas stacks que estão aqui, Node.js é apenas uma delas.

**[01:04]** Nós podemos fazer ali o new localStackContainer. Eu quero mostrar um exemplo de subir o localStack provendo um bucket S3 para que nós possamos testar o piloto de arquivos. Veja a diferença disso. Porque normalmente em testes, não estou falando de testes de unidade, que você iria fazer um mock ali do payload ou da manipulação do arquivo, em um teste de integração convencional, você vai conectar numa cloud, você vai conectar na WSS3 direto, vai ter essa disponibilidade. pode ser até que tem, mas aí você vai ter latência porque você vai ter que fazer as chamadas na cloud ali para valer. Mas normalmente o que acaba acontecendo? Você faz armazenamento local tendo um feedback nos seus testes muito mais pobre, porque você não vai conseguir testar permissões, se o arquivo está público, se está privado, links temporários para poder fazer download, enfim, uma série de configurações. Então é justamente esse problema que o TestContainer vem resolver. Mas mesmo que você colocasse um Docker Compose para o local stack, você fica privado daquela configuração que está no Docker Compose. O TestContainer permite que você crie o container quantas vezes você quiser, de maneiras diferentes, se adeque à necessidade do teste. Para que a gente possa usar o local stack é necessário instalar a parte de módulos dele

**[02:47]** específica, que é o arroba-teste-containers-local-stack. E eu estou utilizando aqui duas libs da AWS, o client s3 e esse lib storage, para que a gente possa manipular o bucket e também fazer o payload. Daqui a pouco eu vou só pincelar os testes que estão sendo feitos. Então, é necessário fazer a instalação dos três pacotes, como eu já havia falado. Então, aqui tem a definição do container, que é muito simples. faz um new local stack container, passando a imagem. Com o environment, passamos a variável services com os serviços que queremos que sejam habilitados. Então, passando apenas S3, todos os outros serviços, como SQS e outros, não vão ser habilitados. Basta colocar, entre vírgula, os outros serviços que você quer que sejam habilitados. E nós já temos uma...

**[03:42]** Um connection RI para poder fazer a conexão como está acontecendo aqui nesse S3 client Então já temos aqui um client que pode manipular o S3 criando bucket, excluindo bucket, fazendo qualquer coisa que for Então imagine que você está fazendo um teste de integração sem mudar nada, sem fazer um mall aqui sem fazer armazenamento local, você tem um ambiente, não é AWS, mas é o ambiente mais próximo possível que você vai acabar achando. Aqui nós temos o stop do container depois do after all, que tem before all, mas aqui a cada teste criamos um novo bucket para poder testar o armazenamento através dessa variável que está definida aqui, que tem esse bucket que é definido, e depois de cada teste Fazemos a listagem dos objetos, excluindo-os. Uma forma de fazer a limpeza, uma vez que eu tenho um container só, mas poderia criar vários também se fosse necessário. Aquela história da gente entender qual é a necessidade, se o ambiente vai suportar a execução de vários containers.

**[04:48]** E aí tem os testes. Daqui pra baixo é a manipulação do Node, questões da própria lib. Mas a questão é, você não mudaria os seus testes, são os mesmos feedbacks. Vamos olhar, como fizemos com o Postgres, a parte da tipagem primeiro. Então temos o container que é criado, não tem muitas informações adicionais, apenas um resolve name, um lambda-section, que é a parte de lambdas da WS, e o container criado tem apenas a porta e o getConnectionRI. Inclusive, vamos até rodar, antes de continuar, para que a gente possa ver esse endereço que é criado. Ele vai rodar aqui alguns testes. Eu já tinha rodado, na verdade, antes, porque o local stack demora um pouco para baixar, porque a imagem é um pouco grande.

**[05:40]** Aqui temos o local stack S3 rodando na porta 32801, que vai ser uma porta exposta na minha máquina totalmente aleatória. Então ele fez o teste upload, download, enfim, podemos fazer o que quiser sem ficar fazendo aqueles mocks. Podemos ver aqui no Review em Explorer View o código-fonte do JavaScript. Então, aqui nós vamos ter muito mais configurações, como exposição de porta, estratégia, ele está vendo se tem um ready, não tem mais nenhuma outra estratégia, então no caso aqui não temos um waitForAll e startupTimeout. Mas aqui já tem definições de algumas questões de rede, o Lambda Session ID, enfim. Nós vamos acabar encontrando em muitos módulos várias configurações que vão melhorar a experiência dessa imagem para desenvolvimento, porque o caso do local stack é só para Dev mesmo. Mas vamos pegar o caso de um Kafka. Eu tenho a imagem do Kafka que eu posso rodar em produção ou rodar em dev.

**[06:59]** eu sei muito bem e é muito bom, na verdade, vão ter várias configurações específicas para acelerar o ambiente de desenvolvimento que normalmente você não faria ou quebraria a cabeça para fazê-lo. Então vemos aqui mais um exemplo bacana e aqui sim nós teremos um ganho substancial nos testes de integração usando algo o mais próximo do real possível, que essa é a ideia.

---

← [Modules com PostgreSQL](../m04-testcontainers-module/f412-m04-a02-modules-com-postgresql.md) · [Modules com Playwright](../m04-testcontainers-module/f412-m04-a04-modules-com-playwright.md) →
