---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Gateway de categorias"
aula: 1
titulo: "Criando o projetos de infraestrutura e de testes de integração"
duracao: "03:34"
status: transcrita
conteudo_id: 11454
video_id: "ca63dfe0-c2be-4f9e-8c67-0c0eb8ac85ef"
temas: []
---

# Criando o projetos de infraestrutura e de testes de integração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Gateway de categorias](f337-m05-gateway-de-categorias.md)

← [Client do ElasticSearch para .Net](../m04-overview-sobre-o-elasticsearch/f337-m04-a06-client-do-elasticsearch-para-net.md) · [Criação dos Services Registrars](../m05-gateway-de-categorias/f337-m05-a02-criacao-dos-services-registrars.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e seja muito bem-vindo também a mais uma sessão do nosso curso. E nessa sessão nós iremos criar um repositório de categoria, uma vez que nós já vimos ali o básico de como o Elasticsearch funciona, nós já falamos também sobre o client do Elasticsearch para .NET. Então vamos lá, na pasta source, eu irei adicionar um novo projeto, New Project, esse será o projeto de infraestrutura, portanto será um ClassLibrary, vou dar um next aqui, vou dar o nome de FCCodeFlixCatalog.infra, estamos na camada de infraestrutura, vamos trabalhar com acesso a dados, por isso .data, e nós vamos trabalhar especificamente com o Elasticsearch. Eu vou criar o projeto dessa forma porque, se eventualmente nós precisarmos trabalhar com o projeto na camada de infraestrutura também para acesso a dados, porém com outro banco de dados, com outra tecnologia, nós poderemos criar outro projeto e deixar assim um pouco mais organizado. Aqui em location, eu vou clicar aqui nesses três pontinhos, vou até source, vou selecionar source e clicar em selecionar pasta. Vou dar um next, deixar aqui a versão .NET 7 selecionada, create, e é isso, nós já temos aqui o nosso projeto de infraestrutura e agora eu vou adicionar a dependência que será o client do Elasticsearch. Então vamos lá no browser aqui, vamos digitar next, vou clicar aqui, vou deixar essa versão, essa última versão estável, versão 7.17.5, vou dar um install, vou clicar em ok, e beleza, nós já temos agora o client instalado. Vou excluir essa classe 1 aqui, nós não precisamos dela, vou dar um delete, e agora nós vamos criar projeto de testes de integração. Vou aqui na pasta testes, vou dar um add, new

**[01:42]** project, vou selecionar XUnitTestProject, e agora o nome do projeto será FCCodeFlixCatalog.IntegrationTest. Beleza, vou clicar aqui nos três pontos novamente, e vou selecionar na pasta testes. Ótimo, vou dar aqui um next agora, vou clicar em create, vou excluir a classe UnitTest1, beleza, vou manter esse fiozinhos aqui que declara o XUnit como um package global, vou fechar aqui, e agora vou adicionar dois projetos aqui dentro, duas dependências né, vou adicionar a referência ao projeto application e também ao projeto de infraestrutura que nós acabamos de criar, vou dar um ok, e é isso. E bom, eu adicionei as duas referências pelo seguinte, lá no projeto admin nós estávamos testando em todos os níveis, então nós tínhamos ali no projeto de testes de integração, os testes para os repositórios, simplesmente acessando a camada de infraestrutura, mas nós tínhamos também com testes, acessando a camada de aplicação, então nós testávamos simplesmente a camada de infraestrutura, e depois aplicação, domínio e infraestrutura junto. Bom, eu acho que aqui faz mais sentido nós testarmos diretamente no nível de aplicação, e dessa forma nós vamos testar todas as camadas ao mesmo tempo, a integração entre todas elas ao mesmo tempo, acho que dessa forma fica muito mais produtivo, e como a nossa camada de aplicação é bem mais simples, nós temos ali basicamente, simplesmente uma chamada ao projeto de infraestrutura, ao repositório, eu acho que nós criarmos os testes diretamente no nível de aplicação, seja mais produtivo e seja melhor para nós, beleza? Bom, a ideia dessa aula era justamente essa, era para nós

**[03:26]** instalarmos os projetos, e na próxima aula nós começamos de fato com desenvolvimento. Eu espero que você esteja gostando, vejo você na nossa próxima aula.

---

← [Client do ElasticSearch para .Net](../m04-overview-sobre-o-elasticsearch/f337-m04-a06-client-do-elasticsearch-para-net.md) · [Criação dos Services Registrars](../m05-gateway-de-categorias/f337-m05-a02-criacao-dos-services-registrars.md) →
