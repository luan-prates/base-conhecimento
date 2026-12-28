---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Testcontainers Module"
aula: 2
titulo: "Modules com PostgreSQL"
duracao: "07:25"
status: transcrita
conteudo_id: 16976
video_id: "d4a6e9ff-fc00-40c7-8896-083f2ecef77e"
temas: []
---

# Modules com PostgreSQL

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Testcontainers Module](f412-m04-testcontainers-module.md)

← [Introdução ao Testcontainers Modules](../m04-testcontainers-module/f412-m04-a01-introducao-ao-testcontainers-modules.md) · [Modules com LocalStack](../m04-testcontainers-module/f412-m04-a03-modules-com-localstack.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos ver um exemplo de módulos com um banco de dados e nós vamos utilizar o Postgres, como já foi utilizado aqui no curso. O Postgres é uma das ferramentas que está disponível para todas as linguagens que o Test Containers tem suporte. Então isso é muito legal, porque o Postgres é entre os três bancos de dados mais utilizados no mundo inteiro. Então nós já temos uma ferramenta com uma série de vantagens. No caso do Node.js, é necessário instalar mais um pacote, que é esse arroba-test-containers-postgresql. E aí ele nos dá uma instância que é o portgres-sql-container para criar novos containers do portgres e o started-portgres-sql-container que é a instância do container já criado. Eu já tinha feito a instalação do pacote antes da aula, então é necessário fazer o npm install arroba test-containers barra portgres-sql. Então aqui nós vemos o número de linhas básicas mínimas que são necessárias para iniciar o banco de dados. Passa-se a nova instância, definindo qualquer versão do Postgres que você quiser, com o banco de dados, username e password, que são informações importantes. Ele precisa de um banco de dados no mínimo e usuário e senha, porque senão ele não vai nem iniciar o container. Em comparação com o que tínhamos visto antes, Aqui contemplando que nós queremos iniciar o banco de dados tendo um health check. Ele está gastando 14 linhas. Toda a complexidade, principalmente do health check, está embutida aqui nesse PostgreSQL container. Vamos inclusive rodar esse teste. Vou rodar apenas ele.

**[01:58]** pronto, temos 5 testes fazendo algumas brincadeiras com a ferramenta de inserir dados, buscar, atualizar, enfim... Aqui eu estou utilizando o before all, ou seja, é criado apenas uma instância compartilhada para todos os testes. E aqui nós temos a string de conexão. Então, um dos benefícios é justamente métodos personalizados, como esse getConnectionArray. Muitas vezes nós podemos usá-lo como referência, não precisa ficar passando usuários senha. Então, nós podemos ver aqui no autocomplete que Os métodos, ele vai herdar, porque ele herda do generic container, então métodos como exec, commit, são métodos, esses copies, são tudo já do generic container, mas métodos como getDatabase, tem getPort, isso são métodos que estão, que está definido, na verdade, no novo tipo, não no portgres-sql-container, mas no starter portgres-sql-container. Aqui eu estou utilizando uma instância do Node para poder conectar no banco de dados, fazer carry, aí tem o afterall para poder encerrar o container e as instâncias utilizadas. Eu não vou nem dar atenção aos testes porque não tem nenhuma questão específica do container em si.

**[03:29]** Mas eu quero mostrar exatamente o que tem dentro desse código. Se tem uma coisa que eu gosto de fazer com o teste containers, quando eu estou usando uma ferramenta, é olhar como que estão definidas determinadas coisas. Nós podemos ter acesso primeiro à tipagem com o VS Code, então aqui está a classe que cria, ela precisa do Database, Username e o Password. Então são essas informações do caso dessa classe. Agora no container iniciado, nós já conseguimos pegar a porta como eu tinha mostrado, Database, Username, Password, o ConnectionRE, tem a parte de Snapshot também que pode ser feita, tem até um método que está definido como privado, mas é possível de ser acessado, que é o execCommandsSql. Dependendo da stack, você consegue fazer a execução de um SQL sem mesmo criar com alguma biblioteca alguma conexão, o que se torna interessante também. Mas, além disso, se eu vier aqui com o botão direito e fazer um review em Explorer View, Ele vai direto para a biblioteca e aqui nós temos o arquivo do JavaScript para ver detalhes sobre como que isso está sendo implementado. Essa classe do PostgreSQLContainer, logo no construtor, ela aceita a imagem que é passada.

**[04:58]** Pode ter a ferramenta declarada ali em modus que delimita um portuguese latest ou uma ferramenta padrão, uma imagem padrão que você não seria obrigado a passar uma versão da imagem, mas o portuguese você é obrigado. Acaba também que todo mundo usa a sua versão do banco de dados. Ele já expõe a porta 5, 4, 3, 2 e define uma estratégia de espera usando o waitfor Na verdade, for all o que nós tínhamos visto antes. Porque ele está usando duas estratégias. Health Check e o Listening de portas. Ou seja, esperando também o 5432. Mas aonde está esse Health Check? Ele está aqui embaixo. Nós podemos desabilitar se estiver habilitado o Health Check.

**[05:51]** Então ele define a estratégia de teste, intervalo, timeout e retry. Podemos até definir outras informações adicionais ou criar o nosso próprio health check. Então é dentro dessa classe personalizada, é assim que é definido em toda ferramenta, nós podemos ter várias otimizações. O container que é criado herda do AbstractStartedContainer e aqui em cima veja que é o genericContainer que nós já usamos muitas vezes aqui durante o curso. Já no container criado, temos aqui como trabalhar com a parte de snapshot que vai rodar um comando de SQL padrão. Esse método, apesar dele estar privado, parte da tipagem apenas, você não é...

**[06:42]** impedido de usar. Nós podemos usá-lo assim, para ele estar privado. Eu posso passar um array com uma série de comandos. Ou você pode usar a lib. Então veja a sua stack se ela já tem o suporte, mas usar a lib... no final das contas a gente vai acabar usando uma lib também, então podemos deixar a lib como a execução. Aqui embaixo não temos mais nada a não ser os snapshots. Então isso aqui deixa claro como que se torna muito mais fácil utilizar essas ferramentas de forma mais personalizada, ganhando mais código e deixando essa complexidade totalmente escondida dos testes.

---

← [Introdução ao Testcontainers Modules](../m04-testcontainers-module/f412-m04-a01-introducao-ao-testcontainers-modules.md) · [Modules com LocalStack](../m04-testcontainers-module/f412-m04-a03-modules-com-localstack.md) →
