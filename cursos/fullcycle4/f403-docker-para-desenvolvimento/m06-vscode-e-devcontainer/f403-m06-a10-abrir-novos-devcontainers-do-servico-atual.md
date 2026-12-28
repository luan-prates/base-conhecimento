---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 10
titulo: "Abrir novos devcontainers do serviço atual"
duracao: "05:20"
status: transcrita
conteudo_id: 14719
video_id: "e8a0cad9-ed26-467d-aadd-007e5933e5f0"
temas: []
---

# Abrir novos devcontainers do serviço atual

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Assinatura de commits](../m06-vscode-e-devcontainer/f403-m06-a09-assinatura-de-commits.md) · [Lidando com múltiplos ambientes e profiles](../m06-vscode-e-devcontainer/f403-m06-a11-lidando-com-multiplos-ambientes-e-profiles.md) →

## Transcrição revisada pela plataforma

Continuando a nossa saga aqui no nosso curso de Docker para desenvolvimento, nós vamos trabalhar com outro recurso do DevContainer, que é o Attach New Window.

Vamos aqui para o VS Code. Pegando uma situação em que eu estou aqui trabalhando com a minha aplicação. Tem aqui o meu container web, o DB, são três containers. Qual é o outro que roda? São somente dois? Agora eu nem lembro. Ah, tem o external API que está sendo carregado do include.

Vamos supor que você queira trabalhar com o MySQL, queira fazer comandos nele. A gente não está nem falando aqui do próprio phpMyAdmin. Mas, como eu estou dentro do container do Node, eu não consigo fazer aqui o MySQL, mexer no root e tal. Eu não consigo controlar o outro container do MySQL.

Mas quando você instala o DevContainer e está com ele ativo, tem esse Remote Explorer, que tem vários contextos. Eu posso trabalhar lá com o Codespace, que seria online, com o WSL ou com o próprio DevContainer, que ele mostra aqui os containers que estão rodando.

Quando eu descer aqui, eu tenho o Docker Compose com o meu app que está rodando. E, se eu descer um pouco mais, eu vou ter um ícone de um play com o meu app que está rodando. Se eu descer um pouco mais, eu vou ter um ícone de um play, está vendo aqui?. Porque também eu estou com a tela um pouquinho menor para poder ficar maior para vocês. Está vendo que está com play? Significa que, se está com esse playzinho aqui, ele está rodando.

Eu consigo clicar nele. Se eu fizer um Attach in New Window, vai matar essa tela e vai sobrescrever abrindo o VS Code. Eu faço um, na verdade, um Attach in Current Window ou Attach in New Window. Eu vou abrir uma nova.

Espera. Eu cliquei certo aqui. Está certo. Aqui está certo. Então agora ele está dando um aviso. Antes ele não fazia isso. Dando aqui um aviso de você tomar cuidado. Olha só o que eu tenho ali, container MySQL. Inclusive, eu consigo pegar a pasta do /var/lib/mysql, que é a pasta que está ali compartilhada. Eu conseguiria mudar algumas coisas, mas isso não seria nada recomendado.

Mas a questão é que eu já abro o terminal do container. Ah, eu posso entrar aqui com o meu usuário e senha e já fazer os meus comandos. Acho que é mydatabase. Comandos. Acho que é mydatabase que eu tenho. Não tenho nada. Mas eu já consigo facilmente fazer os meus comandos abrindo uma nova instância da minha IDE, sem que eu tenha que ficar editando o exec em um novo terminal ou algo do tipo.

Isso aqui é bem interessante. Eu consigo não só fazer essa parte. Agora eu estou com tanta IDE aberta aqui. Eu consigo não somente fazer essa parte de attach para o banco, mas aqui para o external API também.

Se eu quiser, espera aí, eu quero fazer uma mudancinha lá no meu external API. Pegou até da imagem ali. E aqui, na verdade, é porque eu não tenho nenhuma pasta. Eu não determinei nenhum workdir. Mas eu consigo ver qual pasta que está compartilhada no external API. Eu mandei, na verdade, eu toquei com workdir. Eu copiei para o workdir.

Então, eu conseguiria vir aqui para /home/node/app. E ele vai recarregar de novo, aquela mesma história que ele faz. Vou ter lá o meu api.json. Claro que o meu comando que já está aqui determinado já roda a API de volta. Mas, enfim, eu conseguiria abrir qualquer serviço em uma nova janela para só desenvolver ele.

Eu estou aqui com um monte de VS Codes abertos para ficar confuso. Não tem nada a ver com DevContainer, mas uma extensão que me ajuda bastante é o Peacock, que é o pavão feito pelo John Papa, que é muito conhecido, principalmente pelo pessoal da Microsoft. Ele produz muitos conteúdos bacanas também.

Isso aqui você consegue colorir a sua IDE. Então vou pegar aqui o caso do external API. Consegui chegar aqui e fazer o Peacock, que é uma extensão padrão que sempre vai ser instalada. Eu coloco sempre por linguagem de programação, mas você pode ter uma paleta de cores aí para poder mudar as cores. Na hora que você seleciona ali, você sabe: isso aqui é React, isso aqui é PHP, isso aqui é Java. Enfim, é uma forma legal de fazer também.

Deixa eu tirar isso aqui para não gerar um novo commit. Então esse attach aí é muito útil para esses momentos, pessoal.

Vamos continuar essa saga. É isso. Até a próxima.

## Transcrição

**[00:00]** Salve, beleza? Continuando a nossa saga aqui no nosso curso de Docker para desenvolvimento, nós vamos trabalhar com outro recurso do DevContainer, que é o AttachNewWindow. Vamos aqui para o VS Code. Pegando uma situação que eu estou aqui trabalhando com a minha aplicação, lindo, maravilhoso, tem aqui o meu container web, o DB, são três containers, qual que é o outro que roda? São somente dois, agora eu nem lembro. Ah, tem o external API que está sendo carregado do include, né? Vamos supor que você queira trabalhar com o MySQL, queira fazer comandos nele, a gente não está nem falando aqui do próprio phpMyAdmin mas como eu estou dentro do container do Node, eu não consigo fazer aqui o MySQL menos o root e tal eu não consigo controlar o outro container do MySQL mas quando você instala o dev container e está com ele ativo, tem esse Remote Explorer que ele tem vários contextos, né?

**[01:08]** Eu posso trabalhar lá com o Codespace, que seria online, com o WSL ou com o próprio DevContainer, que ele mostra aqui os containers que estão rodando. Então, quando eu descer aqui, eu tenho o ComDocker Compose com o meu app que está rodando. Aí, se eu descer um pouquinho mais, eu vou ter um ícone de um Play. com o meu app que está rodando, aí se eu descer um pouquinho mais, eu vou ter um ícone de um play tá vendo aqui, ó porque também eu tô com a tela um pouquinho menor pra poder ficar maior aí pra vocês tá vendo que tá com play, significa que se tá com esse playzinho aqui ele está rodando, então eu consigo clicar nele, se eu fizer uma teste em new window vai matar essa tela e vai subscrever abrindo o VS Code. Então eu faço um, na verdade um atest em current window, em new window, eu vou abrir uma nova.

**[01:56]** Pera aí, eu cliquei certo aqui, tá certo. aqui tá certo então agora ele tá dando um aviso antes ele não fazia isso dando aqui um aviso de você tomar cuidado olha só o que eu tenho ali container mais SQL inclusive eu consigo pegar a pasta do var lib mais SQLql, que é a pasta que está ali compartilhada, né? Eu conseguiria mudar algumas coisas, mas isso não seria nada recomendado. Mas a questão é que eu já abro o terminal do container. Ah, eu posso entrar aqui com o meu usuário e senha e já fazer os meus comandos. Acho que é mydatabase.

**[02:41]** comandos, acho que é my database que eu tenho, não tenho nada, né mas eu já consigo facilmente fazer os meus comandos abrindo uma nova instância da minha IDE, sem que eu tenha que ficar editando o exec em um novo terminal ou algo do tipo então isso aqui é bem interessante eu consigo não só fazer essa parte agora eu estou com tanta IDE aberta aqui eu consigo não só fazer essa parte... Agora eu estou com tanta ideia aberta aqui. Eu consigo não somente fazer essa parte de attach para o banco, mas aqui para o external API também. Se eu quiser... Espera aí, eu quero fazer uma mudancinha lá no meu external API. Pegou até da imagem ali. E aqui, na verdade, é porque eu não tenho nenhuma pasta eu não determinei nenhum workdir, né, mas eu consigo ver qual pasta que tá compartilhado external API eu mandei na verdade eu toquei com workdir, eu copiei pra workdir então, conseguiria vir aqui pra barra home barra node, barra app aí ele vai recarregar de novo, aquela mesma história que ele faz vou ter lá o meu API JSON claro que o meu comando que já está aqui determinado, já roda a API de volta, mas enfim, eu conseguiria abrir qualquer serviço numa nova janela para só desenvolver ele. que eu estou aqui com um monte de VS Codes abertos para ficar confuso não tem nada a ver com Dev Container

**[04:25]** mas uma extensão que me ajuda bastante é o Peacock que é o pavão feito aí pelo John Papa que é muito conhecido principalmente pelo pessoal da Microsoft ele produz muitos conteúdos também bacanas isso aqui você consegue colorir a sua ideia, então vou pegar aqui o caso do externo API. Consegui chegar aqui e fazer picoc, que é uma extensão padrão que sempre vai ser instalada. Eu coloco sempre por linguagem de programação, mas você pode ter uma paleta de cores aí para poder mudar as cores. Na hora que você seleciona ali você sabe a qual, isso aqui é react, isso aqui é php, isso aqui é java, enfim é uma forma legal de fazer também, deixa eu tirar isso aqui pra não gerar um novo commit, tá então esse attach aí é muito útil pra esses momentos pessoal, então vamos continuar essa saga, é isso aí, até a próxima

---

← [Assinatura de commits](../m06-vscode-e-devcontainer/f403-m06-a09-assinatura-de-commits.md) · [Lidando com múltiplos ambientes e profiles](../m06-vscode-e-devcontainer/f403-m06-a11-lidando-com-multiplos-ambientes-e-profiles.md) →
