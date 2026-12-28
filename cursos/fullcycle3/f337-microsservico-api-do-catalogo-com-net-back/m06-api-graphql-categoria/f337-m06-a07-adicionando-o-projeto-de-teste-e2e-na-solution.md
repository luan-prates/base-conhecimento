---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Api GraphQL - Categoria"
aula: 7
titulo: "Adicionando o projeto de teste e2e na solution"
duracao: "05:01"
status: transcrita
conteudo_id: 11716
video_id: "45dc2c6b-ebb1-46e1-bcb5-61b791b3fcd8"
temas: []
---

# Adicionando o projeto de teste e2e na solution

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Api GraphQL - Categoria](f337-m06-api-graphql-categoria.md)

← [Adicionando o filtro de erro](../m06-api-graphql-categoria/f337-m06-a06-adicionando-o-filtro-de-erro.md) · [Criação do client GraphQL para Categoria](../m06-api-graphql-categoria/f337-m06-a08-criacao-do-client-graphql-para-categoria.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso, e nessa aula nós iremos começar a trabalhar com os testes end-to-end para a nossa aplicação. Então vamos lá, vamos criar primeiramente o projeto de testes, então aqui na pasta testes da nossa solution nós iremos adicionar um novo projeto, esse será um projeto do tipo XUnitTestProject, vamos clicar aqui em next, vamos dar o nome do projeto de FCCodeFlixCatalogHueTests, vamos aqui escolher a pasta, pasta testes, eu já tinha aqui um diretório já que eu havia criado para os testes que eu estava realizando, então vou excluir esse diretório, vou voltar aqui na pasta testes e vou selecionar a pasta, beleza, vou dar um next aqui, vamos escolher a versão 7 do .NET, vamos clicar em create, e beleza, nós já temos aqui o nosso projeto criado, vamos simplesmente excluir essa classe XUnitTest1, e a primeira coisa que nós vamos fazer dentro desse projeto é criar um diretório, que será um diretório chamado base, onde nós vamos adicionar algumas classes importantes e que vamos auxiliar para a construção de todos os testes. A primeira classe que nós vamos adicionar, e será a única classe que nós iremos adicionar na verdade nessa aula, depois nós iremos adicionar outras classes, será a classe CustomWebApplicationFactory, porque sempre que nós precisamos executar os nossos testes end-to-end, primeiro nós precisamos subir a aplicação, primeiro nós precisamos que a nossa aplicação suba num test server, que é um server em memory, um servidor em memória, e assim nós conseguimos fazer as chamadas aos nossos endpoints, no nosso caso, a chamada ao endpoint GraphQL para nós executarmos as nossas queries e mutations. Então nós vamos criar uma classe

**[01:42]** KeyStand de WebApplicationFactory, e dessa forma nós vamos conseguir subir a nossa aplicação para testes, beleza, nós temos aqui a CustomWebApplicationFactory essa classe será uma classe pública, e como eu acabei de explicar, nós vamos estender WebApplicationFactory, nós precisamos, claro, instalar o pacote Microsoft Experience Core MVC Testing, vamos instalar a última versão, beleza, esse cara aqui, ele espera uma classe, uma classe Startup, no nosso caso vai ser a classe Program mesmo, mas nós vamos colocar aqui Startup, para deixar de uma forma mais genérica, e esse tipo aqui também será um tipo genérico para a nossa classe CustomWebApplicationFactory nós precisamos também colocar uma restrição, onde TStartup é uma classe, é uma instância, beleza, e aqui nós teremos o seguinte, nós vamos fazer o override do método Configure, na verdade nós precisamos colocar Protected, que é o nível desse método, o nível de acesso do método, ConfigureWebHost, beleza, nós temos aqui o Base ConfigureWebHost sendo chamado, ele será chamado no final mesmo, está certo, porém aqui nós vamos colocar algumas configurações para nos permitir testar, a primeira delas é setar a variável de ambiente, né, nós vamos dizer aqui que o nosso Environment é End-to-EndTest, tá, isso daqui dentre outras coisas, vai dizer para a

**[03:24]** aplicação qual é o AppSettings que ela tem que considerar, e aí nós vamos setar o EnvironmentSetEnvironmentVariable, e nós vamos setar a variável AspNetCoreEnvironment, beleza, nós vamos também dizer para o Builder utilizar esse Environment, vamos colocar aqui Environment, e agora nós vamos ter aqui uma chamada ao ConfigureServices, Builder, ConfigureServices, onde nós recebemos uma instância do nosso ServiceProvider, nós conseguimos aqui adicionar serviços para os nossos testes, remover serviços que foram adicionados por default na aplicação e adicionar mocs, por exemplo, num lugar, mas enfim, nós não vamos trabalhar com isso agora, nós vamos manter desse jeito, e na próxima aula nós iremos trabalhar nesse ConfigureWebHost, porém antes de nós finalizarmos, eu gostaria simplesmente de criar um arquivo que será importante aqui para nós, que será o arquivo XUnitRunner.json, então eu vou copiar ele daqui do projeto de testes de integração, vou copiar ele para o nosso projeto de testes end-to-end, vamos só verificar as propriedades, aqui nós temos que ter essa opção CopyToOutputDirectory, sempre como CopyAlways, tá bom, senão não vai funcionar, então nós vamos manter dessa forma, vamos remover aqui os Usings que nós não precisamos, e perfeito, nós já temos o nosso projeto de testes end-to-end criado. Espero que você esteja gostando, vejo você na nossa próxima aula.

---

← [Adicionando o filtro de erro](../m06-api-graphql-categoria/f337-m06-a06-adicionando-o-filtro-de-erro.md) · [Criação do client GraphQL para Categoria](../m06-api-graphql-categoria/f337-m06-a08-criacao-do-client-graphql-para-categoria.md) →
