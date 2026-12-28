---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Introdução"
aula: 7
titulo: "Tutorial DotNet CLI"
duracao: "06:56"
status: transcrita
conteudo_id: 7571
video_id: "9884e8b7-7004-4d68-8783-84fbc6e16e69"
temas: []
---

# Tutorial DotNet CLI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Introdução](f336-m01-introducao.md)

← [Setup de ferramentas](../m01-introducao/f336-m01-a06-setup-de-ferramentas.md) · [Testes e Piramide de testes](../m01-introducao/f336-m01-a08-testes-e-piramide-de-testes.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, beleza? Bom, a gente já falou sobre o setup, o que você precisa para fazer o seu setup, para estar acompanhando as aulas. E, caso você utilize Mac ou Linux ou optou por utilizar no Windows o VS Code e o SDK por CLI, eu vou fazer um tutorialzinho rápido dos principais comandos da CLI que você precisa saber, um processo rápido aqui só para você se ambientar com a CLI do .NET para você estar usando, está conseguindo criar projetos, está conseguindo linkar projetos, está conseguindo instalar pacotes, ok? Então, vamos lá! Bom, para criar um novo projeto, você precisa dar um new project, então eu vou dar .NET, new, vai ser um projeto do tipo Web API, que vai ser aquele weather forecast, vou fazer um exemplo, na verdade eu vou pôr um app.webapi.

**[00:55]** Então, ele vai acabar criando, aqui eu falei o tipo do projeto, Web API, e o nome do projeto, na verdade eu até traço aqui, para dar o nome do projeto, Web API. Então, ele vai criar uma pastinha, se a gente vir aqui, ele criou uma pastinha, e eu vou dar um code aqui para ver o VS Code, para a gente estar vendo melhor. Bom, aqui no VS Code eu vejo que ele criou, ele já criou aqui o arquivinho do program, o weather forecast criou aqui também, usou o nome da pastinha que eu dei como nome da namespace, está bem legal também, e enfim, ele já criou aqui o projeto, né? Posso vir aqui no terminal, e digamos que, ah, eu quero rodar esse projeto, para rodar eu vou ter que ir lá no Web API, tem que vir aqui no projeto, .NET, run.

**[01:49]** No .NET run, ele já vai rodar o projeto, se eu vier aqui, 723, não tem nada, mas realmente não era para ter nada, porque ele cria na weather forecast, né? Eu acredito que, bom, enfim, a gente aqui, Swagger, ele já cai no Swagger, e aí a gente fez certinho, ele criou só o weather forecast, que é o projeto de exemplo, o setup que a Microsoft cria aí quando você dá um new, só para te mostrar que está tudo funcionando, se você dá um try, ele já vai responder, com o clima aqui, fictício, né, randômico, e perfeito, é assim que você roda um projeto, e, bom, vou dar um ctrl-c aqui para ele parar o projeto, outro comando também aí legal é, por exemplo, ah, eu quero instalar um novo pacote para o Web API, então eu dou um .NET add, na verdade é .NET package, é, .NET package, bom, vamos usar Fluent Validation, porque eu quero instalar Fluent Validation, e, boa, então ele já vai procurar, encontrou, está baixando, e baixou, se eu der um .NET package list, ele vai me mostrar as dependências deste, ah, .NET list package, perdão, .NET list package, ele vai me mostrar as dependências que estão instaladas aqui, então está aqui a dependência do Swagger, que é o FlashBank ou a FlashCore, está instalado, está aqui também a Fluent Validation que a gente instalou agora, a Lib Fluent Validation que a gente acabou de instalar, beleza, e bom, e é isso, você cria, cria o projeto, você instala os pacotes, que são coisas, no Visual Studio eu não preciso nem demonstrar como faz isso, porque é super simples, é visual,

**[03:33]** você clica no pacote, adicionar, e a gente vai fazer bastante no Visual Studio, estou fazendo esse tutorial, mas para quem vai utilizar o VS Code, está também, está se ambientando e conseguindo acompanhar melhor, beleza, e digamos que, ah, mas vai ser um projeto só, a gente vai usar CleanArchitecture e vai ter vários projetos, então eu vou criar o projeto da application aqui, .NET, new, ah, na verdade, depois do new, eu vou falar que é um class library, que é um class lib, e vou falar o output dele, que o output, na verdade, aonde ele vai colocar, vai ser o app.application, então ele vai criar, dessa vez ele criou um projeto class library, e, digamos que eu quero saber, sempre que eu dou um new, eu falo o tipo de projeto, e se eu quiser saber o tipo de projeto que eu posso criar, basicamente eu dou um .NET, new, traço, traço, list, aí ele me lista todos os tipos de projetos que ele tem aqui, por exemplo, se eu quero criar um WPF, é só o .WPF, se eu quero criar um arquivo de configuração, é o WebConfig, um Gitignore, é o Gitignore, é só dar um .NET, new, Gitignore, .NET, new, web, .NET, new, gRPC, .NET, new, WebAPI, que é o que a gente fez, então, aqui eu vejo a lista, e bom, eu já criei aqui uma application e um WebAPI, e bom, em cenários reais, e também no nosso curso, o WebAPI vai precisar ter referência para o application, porque no controller ele recebe um input, e esse input ele tem que passar para o use case, ou, na verdade, ele tem que, às vezes, hidratar ali o input para mandar para o use case, então, a gente precisa da referência do projeto application, que é onde vão estar os use cases, ok?

**[05:11]** E como que a gente faz isso? Vamos fazer aqui novamente, eu vou entrar lá no nosso projeto da WebAPI, que é esse daqui, e eu vou adicionar uma referência para o outro projeto, que vai ser .NET, add, reference, e aí eu dou o caminho do outro projeto, primeiro eu vou, na verdade, eu tenho que voltar, eu volto uma pasta, e vou ter o application, bom, eu posso colocar o nome do projeto aqui, ou eu posso só dar enter, porque ele vai procurar o nome do projeto que tem ali dentro e vai encontrar, encontrou, WebApplicationSetProject, então fui adicionar o outro projeto, eu vim aqui no WebAPI, na verdade, e olhar o projeto, veremos que o projeto aqui, ele está com a referência do application, e também a referência do foundation que a gente instalou, o projeto .NET 6, bom, é isso, acredito que aí ficou claro, e é o que a gente vai mais fazer, extrapando as dependências, é adicionar referência de projeto a um outro projeto, é também criar novos projetos, é rodar, então, é tudo isso aí que a gente fez, então, apanhado, mas claro, se você for na documentação ali, vai ter muito mais comandos, muito mais coisas, se você der um .NET das .help, ele já vai te falar os comandos que tem ali, o que dá para você fazer, .NET List, .NET Add, .NET New, .NET Nugget, então, tem tudo aqui, você consegue gerenciar praticamente tudo que você faz no Visual Studio, você consegue fazer aqui por dentro de um comando também, nas aulas a gente vai utilizar o Visual Studio, mas para quem acompanhar aqui também, dá para fazer tudo, tudo mesmo que a gente vai fazer lá, ok?

**[06:48]** Bom, e é isso aí, então, espero que tenha agregado aí, que tenha te ajudado, e o setup está completo, até a próxima aula, um abração aí!

---

← [Setup de ferramentas](../m01-introducao/f336-m01-a06-setup-de-ferramentas.md) · [Testes e Piramide de testes](../m01-introducao/f336-m01-a08-testes-e-piramide-de-testes.md) →
