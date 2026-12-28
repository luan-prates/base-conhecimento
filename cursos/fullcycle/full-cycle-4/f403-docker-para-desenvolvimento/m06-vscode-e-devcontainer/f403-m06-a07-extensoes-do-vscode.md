---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 7
titulo: "Extensões do VScode"
duracao: "06:52"
status: transcrita
conteudo_id: 14716
video_id: "b679690c-cc84-485e-af19-534c119c9ad1"
temas: []
---

# Extensões do VScode

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Ajuste do nome do projeto](../m06-vscode-e-devcontainer/f403-m06-a06-ajuste-do-nome-do-projeto.md) · [Features](../m06-vscode-e-devcontainer/f403-m06-a08-features.md) →

## Transcrição revisada pela plataforma

Continuamos essa saga aqui no nosso curso de Docker para desenvolvimento. Nós vamos trabalhar agora com as extensões em cima do DevContainer, e isso é muito importante.

Agora que nós já estamos trabalhando com ele, nós sabemos que as extensões que são instaladas nesse contexto vão conseguir enxergar o container. E essa é uma das principais diferenças, os principais ganhos.

Vamos contextualizar aqui. Estou lá no meu curso de Docker para desenvolvimento e tudo mais. Aqui eu estou na minha máquina. Vamos supor que fosse uma aplicação Java. Não adianta nada eu instalar uma extensão, ou melhor, vou corrigir, adianta muito pouco você instalar uma extensão Java aqui. Inclusive, na minha máquina já está instalado, mas você está desenvolvendo dentro do container. Essa extensão não consegue enxergar o seu container, não consegue saber o que está acontecendo lá. Então isso aqui adianta muito pouco.

Agora nós temos todo o poder na mão, porque tudo que eu instalar aqui, toda extensão, vai enxergar o meu container. Mas tem um problema. Vamos supor que, no caso do Node, uma extensão que eu gosto de trabalhar bastante, que é esse Jest Runner, ele já vai colocar ali nos arquivos de teste, eu já posso clicar e ele já executa o teste. É uma extensão bem simples.

Mas se eu fizer essa instalação aqui, eu estou fazendo a instalação, ela vai lá para aquele ponto do VS Code que nós conversamos. Lembra que eu estava falando do ponto VS Code Server que está dentro do container? Mas a gente tem que sempre lembrar que container é efêmero. Container é temporário, ele pode morrer a qualquer momento. E eu não tenho que ter dó. Mesmo que eu tenha o DevContainer, esse ponto VS Code Server aqui vai ser recriado, mas ele vai ser recriado sem essa extensão. A questão é essa.

Nós temos que ter um ambiente que já suba com tudo que a gente precisa, dando a mesma experiência anterior. Então, ao invés de só instalar essa extensão ao fazer isso aqui, ele vai adicionar esse *customizations.vscode.extensions* mais o ID da extensão. Se você quiser adicionar de modo manual também, não tem problema. Você copia aqui o ID da extensão e coloca.

Então, veja, isso aqui também vai ser commitado, e aí todo mundo vai usar essa extensão também. Você pode criar aqui extensões básicas que são necessárias para o projeto. Imagine que tem uma pessoa nova chegando ali na equipe para poder usar esse projeto. Já vai estar com tudo pronto, não precisa fazer nenhuma configuração.

Inclusive, esse VS Code aqui não suporta somente essa opção. Você consegue passar settings. Aqueles settings que ficariam aqui na workspace. Eu expliquei isso ali na aula de arquitetura do DevContainer. Os settings que ficariam no workspace aqui, eu posso colocar um settings global, que vai ficar naquele do meio. Ele vai ficar nesse do meio.

Eu já posso ter configurações de atalho, sei lá, qualquer coisa que você quiser, já pode colocar fix aqui. Colocou fix aqui, vai valer para todo mundo. Mas claro que, colocando um settings aqui, a pessoa pode fazer o próprio .vscode dela com o settings.json local e ter uma sobrescrita sobre isso. Enfim, dá para fazer muitas coisas legais com isso aqui.

Mas acontece que, muitas vezes, colocar as extensões aqui não vai ser suficiente. Às vezes muitas extensões são pessoais. Ah, eu gosto de trabalhar com determinadas coisas. Por exemplo, eu vou pegar algumas extensões que eu tenho aqui que são mais globais. Bookmarks, nem todo mundo se interessaria. Você coloca pontos favoritos no meio do código, você tem uma listinha ali para poder navegar, isso fica mais fácil.

Esse Color Highlight, que vai mostrar, vai circular com hexadecimal ali qual é a cor. Tem uma também que eu utilizo aqui, que é o Indent Rainbow, que é colocar um arco-íris ali na indentação, que ajuda você a saber onde as coisas começam e terminam.

Essas extensões aqui poderiam colocar ali? Poderiam. Mas são extensões mais pessoais. E, o que a gente pode fazer? Eu chego aqui em *Files*, *Preferences*, *Settings*. Aqui na parte de Usuário, eu vou colocar Dev Container.

Nós temos aqui as extensões padrão, as defaults. Todas essas extensões aqui minhas são defaults. Eu posso pegar um projeto que já tenha essa extensão default lá. Ele vai instalar ela de qualquer jeito. Mas independente se seja um projeto Node, Java, Python, qualquer linguagem de programação, ele sempre vai instalar essas extensões aqui.

Então, por exemplo, a extensão de histórico de Git, que não é aquela famosa, como se chama aquela famosa, o GitLens. Essa aqui também eu uso. O Prettier eu sempre deixo aí, porque uma hora ou outra a gente está editando um arquivo HTML e um JS. Está no projeto Java, tem um JS lá, então vai ajudar a fazer o alinhamento.

O REST Client, você cria um arquivo HTTP aqui na raiz e vai fazendo testes de HTTP sem que você tenha que ir lá para o Insomnia, para o Postman, enfim. São extensões defaults minhas. Eu quero que, sempre que abrir um projeto, isso seja instalado.

E assim a gente vai organizando essa parte. E em relação às linguagens de programação, a gente já viu para o Java, tem a parte de extensions. O Python também tem crescido bastante no VS Code. A Microsoft tem criado muita coisa legal nessas extensões aqui para poder dar um suporte bacana a essa linguagem, porque tem a questão toda de Machine Learning, AI, etc.

Lembre-se sempre que você tem aqui um install dentro do contexto. Você nunca está instalando isso aqui de forma global. É sempre no DevContainer.

Vamos seguir na nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui no nosso curso de Docker para Desenvolvimento. Nós vamos trabalhar agora com as extensões em cima do DevContainer e isso é muito importante. Agora que nós já estamos trabalhando com ele, nós sabemos que as extensões que são instaladas nesse contexto, elas vão conseguir enxergar o container. E essa é uma das principais diferenças, os principais ganhos, porque imagina que eu esteja ali no modo normal, vamos contextualizar aqui, estou lá no meu curso aqui de Docker para desenvolvimento e tudo mais. Aqui eu estou na minha máquina, vamos supor que fosse uma aplicação Java, não adianta nada eu instalar uma extensão, ou melhor, vou corrigir, adianta muito pouco você instalar uma extensão Java aqui, inclusive na minha máquina já está instalado, mas você está desenvolvendo dentro do container, essa extensão não consegue enxergar o seu container, não consegue saber o que está acontecendo lá. Então isso aqui adianta muito pouco. Agora nós temos todo o poder na mão, porque tudo que eu instalar aqui, toda extensão, ela vai enxergar o meu container. Mas tem um problema, vamos supor que no caso do Node, uma extensão que eu gosto de trabalhar bastante, que é esse JestRunner, ele já vai colocar ali nos arquivos de teste, eu já posso clicar e ele já executa o teste.

**[01:30]** É uma extensão bem simples. Mas se eu fizer essa instalação aqui, eu estou fazendo a instalação, ela vai lá para aquele ponto VS Code que nós conversamos. Lembra que eu estava falando do ponto VS Code Server que está dentro do container? Mas a gente tem que sempre lembrar que container é efêmero. Container é temporário, ele pode morrer a qualquer momento. E eu não tenho que ter dó, mesmo que eu tenha o dev container, esse ponto VS Code Server aqui vai ser recriado, mas ela vai ser recriada sem essa extensão. A questão é essa. Então nós temos que ter um ambiente que ele já suba com tudo que a gente precisa dando a mesma experiência anterior. Então ao invés de só instalar essa extens ao fazer isso aqui, ele vai adicionar esse Customizations vs Code Extensions mais o ID da extensão. Se você quiser adicionar de modo manual também, não tem problema.

**[02:32]** Você copia aqui o ID da extensão e coloca. Então, veja, isso aqui também vai ser comitado e aí todo mundo vai usar essa extensão também. Então você pode criar aqui extensões básicas que são necessárias para o projeto. Imagine, tem uma pessoa nova chegando ali na equipe para poder usar esse projeto, já vai estar com tudo pronto, não precisa dela fazer nenhuma configuração. Inclusive, esse VS Code aqui, ele não suporta somente essa opção. Você consegue passar settings, aqueles settings que ficaria aqui na workspace, eu expliquei isso ali na aula de arquitetura do DevContainer.

**[03:20]** Os settings que ficaria no workspace aqui, eu posso colocar um settings global, que aí ele vai ficar naquele do meio. Ele vai ficar nesse do meio. Então, eu já posso ter configurações de atalho, sei lá, qualquer coisa que você quiser, já pode colocar fix aqui. Colocou fix aqui, vai valer para todo mundo. Mas claro que colocando um settings aqui, Mas claro que colocando um settings aqui, a pessoa pode fazer o próprio .vscode dela com o settings JSON local e ter uma sobrescrita sobre, enfim, dá para fazer muitas coisas legais com isso aqui. Mas acontece que muitas vezes, colocar as extensões aqui não vai ser suficiente, às vezes muitas extensões são pessoais ah, eu gosto de trabalhar com determinadas coisas, por exemplo, eu vou pegar algumas extensões que eu tenho aqui que são mais globais, por exemplo, bookmarks, nem todo mundo se interessaria, você coloca pontos favoritos no meio do código, você tem uma listinha ali para poder navegar, isso fica mais fácil.

**[04:28]** Esse color highlight, que ele vai mostrar, ele vai circular com hexadecimal ali qual é a cor. Tem uma também que eu utilizo aqui de... Esse ident raybone, que é colocar um arco-íris ali na indentação que ajuda você a saber aonde as coisas começam e terminam. Então, essas extensões aqui, poderia colocar ali? Poderia, mas são extensões mais pessoais. Aí, o que a gente pode fazer? Eu chego aqui em Files, Preference, Settings, aqui na parte de Usuário, eu vou colocar Dev Container. Então, nós temos aqui as extensões padrões, as defaults. Então, todas essas extensões aqui minhas são defaults. Eu posso pegar um projeto que tenha já essa extensão default lá, aí beleza, ele vai instalar ela de qualquer jeito, mas independente se seja um projeto Node, Java, Python, qualquer linguagem de programação, ele sempre vai instalar essas extensões aqui então, por exemplo, a extensão do histórico de Git, que não é aquela famosa que é o, como que ele chama aquela famosa, o Git Lens, essa aqui também eu uso, o Pruder eu sempre deixo aí porque uma hora ou outra a gente está editando um arquivo HTML e um JS, está no projeto Java, tem um JS lá, então vai ajudar a fazer o alinhamento.

**[05:54]** O REST Client, poxa, você cria um arquivo HTTP aqui na raiz e vai fazendo testes de HTTP sem que você tenha que ir lá para o Insony, para o Postman, enfim. São extensões defaults minhas, eu quero que sempre que abrir um projeto, que isso seja instalado, enfim. Então assim a gente vai organizando essa parte, e em relação às linguagens de programação, a gente já viu para o Java, tem a parte de extensions, o Python também tem crescido bastante no VS Code, a Microsoft tem criado muita coisa legal nessas extensões aqui para poder dar um suporte bacana a essa linguagem, porque tem a questão toda de Machine Learning, AI, etc. Lembre-se sempre que você tem aqui um install dentro do contexto, você nunca está instalando isso aqui de forma global. É sempre no dev container.

**[06:48]** Maravilha, pessoal. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Ajuste do nome do projeto](../m06-vscode-e-devcontainer/f403-m06-a06-ajuste-do-nome-do-projeto.md) · [Features](../m06-vscode-e-devcontainer/f403-m06-a08-features.md) →
