---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "API - Interface Adapters"
aula: 8
titulo: "Injeção de dependência do DbContext"
duracao: "08:44"
status: transcrita
conteudo_id: 7986
video_id: "d93b0c5a-466f-455c-902b-5c1678603b76"
temas: []
---

# Injeção de dependência do DbContext

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [API - Interface Adapters](f336-m06-api-interface-adapters.md)

← [Setup da API](../m06-api-interface-adapters/f336-m06-a07-setup-da-api.md) · [Criando endpoint de criação de categoria](../m06-api-interface-adapters/f336-m06-a09-criando-endpoint-de-criacao-de-categoria.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo e muito bem-vinda na mesma aula. Nesta aula aqui, a gente vai fechar as nossas configurações de adição e independência, injetar o contexto aqui, o DBContext, que é a nossa última configuração que a gente precisa para a gente partir aí para implementar de fato os controllers, os endpoints, a criação da categoria de fato, ir lá, bater, chamar o mediator, né? Enfim, fazer o nosso processo todo de ponta a ponta, ok? Então vamos lá. Vamos na Configuration aqui, a gente vai adicionar um carinha. Bom, depois que eu finalizei a última aula, que eu fui pensar que, poxa, também o nosso DBContext não tem nada de muito grande aí para a gente fazer, né? Então talvez eu poderia ter feito naquela aula mesmo, mas vamos fazer nessa aula aqui.

**[00:45]** Eu vou chamar esse cara de Connections Configuration, ok? E ele, na verdade, vai ter configuração de todas as conexões, não só do banco, mas as outras conexões que eu vou precisar também, né? Daqui a pouco a gente vai, lá na frente, na hora que a gente chegar no vídeo, né? Na parte do agregado do vídeo, a gente vai estar utilizando o Revit também para fazer a mensageria, então a gente também vai adicionar a conexão do Revit aqui, beleza? Bom, vamos lá então, aqui vai ser Static, Static, ok? E aqui eu vou criar uma classe, um Static aqui, que vai ser, ele vai retornar o E, ServiceCollection também, isso, ServiceCollection, e vai ser o AddConnections, AddConnections, ok?

**[01:40]** E bom, esse AddConnections, ele recebe um this, e ServiceCollections, Services, Services, ele retorna um Services também, ReturnServices, belezinha. Enquanto ele está aqui, eu vou fazer um Services, Services, ponto, AddDBConnections, esse cara não existe ainda, a gente vai criar ele, no mesmo molde dele, desse método, ok? Vai ser esse aqui, o AddDBConnections, por que que eu fiz separado? E depois vai ter outras conexões também, que a gente coloca aqui, AddDBConnections, esse cara vai ser Private, Private, beleza? E aqui a gente vai inserir então, a conexão com o banco.

**[02:27]** Aqui a gente faz um AddDBContext, DBContext, e aqui a gente passa o tipo do contexto, que vai ser o nosso CodeFlix, catálogo, DBContext, CodeFlix, catálogo, DBContext, beleza? Ok, corta esse cara, e aqui a gente recebe o Options, né? Bom, até aqui é do próprio Entity Framework, já tem tudo aqui, e aí esse Options, eu vou passar ele aqui, tipo Options, ponto, UseInMemoryDatabase, e eu vou passar um nome pra esse InMemoryDatabase, que vai ser o nosso InMemory, InMemory, traço, dsv, traço, database, ok?

**[03:21]** Bom, beleza, esse carinha aqui, o UseInMemoryDatabase, porém esse cara, eu vou ter que trazer, né, importar aqui, o nosso InMemoryDatabase, que vai ser o paquete, né, do Entity Framework, também aqui do Browser, InMemory, ok? E a gente tem aqui o nosso Entity Framework Core InMemory, vou trazer esse carinha, vou instalar esse carinha, adicionar esse pacote aí, ok, TVContextBuilder does not contain a UseInMemory, e agora, UseInMicrosoftEntityFrameworkCore, ok, agora ele já conseguiu identificar, Entity Framework Core aqui, e ele já trouxe aqui o UseInMemory, ele já sabe que, enfim, o método de extensão do UseInMemory aqui, que a gente puxou, se a gente for lá nele, vai ser o nosso pacote, nosso pacote InMemory, né, FrameworkCore.InMemoryDB, então o nosso pacote vai ser o método de extensão da option, que é o UseInMemoryDatabase, então vai ser a mesma coisa que a gente fez lá nos nossos testes integrados, nos nossos testes event-training, por enquanto a gente vai trabalhar com esse banco de memória, mas daqui a pouco nas próximas aulas a gente vai configurar o Docker ali, um banco no Docker para a gente estar usando, e também nos nossos testes event-training, a gente também vai utilizar um banco que vai estar em um container Docker também, né, beleza, e bom, configurado aqui o nosso carinha,

**[05:05]** vamos só adicionar então AddConnections, a gente vai lá no nosso Program, e aqui também a gente dá um ponto, AddConnections, AddConnections, beleza, então tudo aqui, tudo belezinha, vamos só dar um build aqui para ver se está rolando, beleza, ok, vamos rodar esse cara para ver, porque na hora que eu rodar ele vai fazer e ele já vai me dar eventualmente erro se alguma injeção ali tiver ficado um pouco torta, não tiver ficado certinha, vamos esperar um pouquinho, e ok, isso mesmo, ele deu um erro aqui, né, alguns serviços não podem ser construídos, ele não foi, ele não conseguiu achar o DBContext, né, CodeFix, catálogo 1, tentando ativar, CodeFix, Infra, DAF, CodeFix, catálogo DBContext, while attempting to activate, FC, CodeFix, catálogo, repository, categório repository, ok, mas ele está falando que ele não encontrou, né, o nosso catálogo DBContext, vamos voltar aqui no nosso AddConnections, acho que eu fiz alguma besteira aqui, ah tá, ele pegou um AddConnections lá do HTTP, que coisa louca, que eu acabei nem reparando, na verdade vamos, vamos chamar esse cara de uma maneira diferente, vamos dar using aqui, né, e serve, AddConnections, ele traz o AddDBConnections, vamos dar using nesse cara,

**[06:53]** engraçado que a gente usou do using ali, né, então, pode ser que a gente precise chamar esse cara de uma maneira diferente mesmo, vai ser o AddAPIConnections, né, AddAppConnections, AddAppConnections, vamos ver se ele vai resolver isso, vem aqui, AddAppConnections, ok, e vamos rodar novamente para ver se vai rodar bonitinho. Bom, sempre bom rodar, né, e o bom é que ele já dá o erro na hora que ele está montando a ingestão de dependência, na hora que ele está montando o container, ele já nos avisa dos erros, vamos ver, ok, agora parece que foi bonitinho, rodou aqui, tá o Swatter for Cache ainda, mas rodou pelo menos, conseguiu injetar todas as dependências, realmente injetou o nosso carinha correto ali, né, então, bom, aqui a gente segue, né, a AddApplicationConnections, né, mas ele vai, talvez remete a nossa camada de application, app, né, de certa forma é a nossa aplicação total aí, né, então a gente deixa assim, AddAppConnections está tranquilo aí, está expressivo para o que ele faz, ele adiciona as conexões necessárias para essa aplicação, né, essa aplicação do catálogo de serviço, beleza, então, AddAppConnections aqui, beleza, o sdbcontext aqui já está adicionando também, nosso sdbcontext em memória, a gente está adicionando aí também os repositórios, a gente está adicionando aí também os use cases, a gente adicionou o agent of work, tudo que a gente precisa está adicionado aí.

**[08:26]** Próxima aula a gente parte para os endpoints aí, bora começar a fazer o processo todo aí de ponta a ponta e já colocar as coisas para rodarem, beleza? Bom, muito obrigado por estar comigo até aqui, mais essa aula, e até a próxima aula, hein, abração.

---

← [Setup da API](../m06-api-interface-adapters/f336-m06-a07-setup-da-api.md) · [Criando endpoint de criação de categoria](../m06-api-interface-adapters/f336-m06-a09-criando-endpoint-de-criacao-de-categoria.md) →
