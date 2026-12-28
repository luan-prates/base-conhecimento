---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "GitOps"
modulo: "Na prática"
aula: 2
titulo: "Criando webserver"
duracao: "04:17"
status: transcrita
conteudo_id: 9192
video_id: "605adb5a-c862-479d-870a-7a9f2e87d2bb"
temas: []
---

# Criando webserver

[Full Cycle 3.0](../../00-full-cycle-3.md) › [GitOps](../f313-gitops.md) › [Na prática](f313-m02-na-pratica.md)

← [O que vamos fazer](../m02-na-pratica/f313-m02-a01-o-que-vamos-fazer.md) · [Criando imagem Docker](../m02-na-pratica/f313-m02-a03-criando-imagem-docker.md) →

## Transcrição

**[00:00]** Bom pessoal, como eu falei pra você, a gente vai começar agora a criar o nosso web server. Pra isso, nós vamos utilizar a linguagem Go, mas você poderia estar fazendo isso com qualquer linguagem de programação. Você poderia estar fazendo isso com o Node, poderia fazer até um HTML puro aí, rodando no Endinex. Eu vou trabalhar aqui com o Go, mas você aí, se você quiser fazer até numa outra linguagem, não tem muito erro não, tá? Então vamos lá. Primeira coisa que nós vamos fazer aqui, tendo o Go na minha máquina, pra acessar o Go, caso você queira instalar no seu computador, acesse go.dev e faça o download aí do runtime aí do Go. Então, o que a gente vai fazer? Eu vou digitar aqui o Go version, somente pra você saber, no momento que eu estou gravando esse vídeo, a versão do Go é a Go 1.19, tá?

**[00:52]** E então eu vou rodar o seguinte comando, Go mod init, e eu vou chamar esse cara de webserverfc, tá? Esse cara aqui, no final das contas, é somente o nome do módulo que eu vou dar. Ele vai criar um arquivinho aqui, isso aqui é como se fosse aquele package.json do Node.js, se você está começando com o Go. Aqui ele vai colocar as dependências, e aqui ele vai colocar a versão e o nome do módulo. Mas, relaxa com isso, porque a gente nem vai utilizar módulos estéreos, então fique tranquilo em relação a isso. E aqui eu vou criar o nosso programa em Go, que é chamado de main.go, legal? Esse meu programa main.go, como qualquer programa em Go, você tem que ter um package, nesse nosso caso o package é o main, e a gente vai criar uma função chamada main, aqui.

**[01:46]** Legal? Se eu der um hello world e der um go run main.go, ele vai imprimir hello world. Então no final das contas aqui, essa função main é que nem no Java, onde você tem o método main, que é o ponto de entrada para a sua aplicação. Mas agora, aqui, o que nós vamos fazer? Nós vamos simplesmente fazer o seguinte, eu vou utilizar um pacote do Go chamado nethttp. O que ele faz? Ele tem um webserver aqui nesse pacote, então eu posso colocar assim, http listen and serve, 2.8080 que vai ser a porta, e aqui não preciso de nada, de roteador, nada disso. E agora eu já tenho um webserver rodando aqui para mim.

**[02:35]** Então se eu digitar go run main.go, está rodando um webserver, se eu for aqui na minha máquina e digitar um localhost 2.8080, você vai ver aqui que o meu webserver está aqui de pé, mas está dando um 404. Fechou? Agora que eu sei que o meu webserver está funcionando, a única coisa que eu vou fazer vai ser o seguinte, eu vou criar um ponto de entrada na barra, para ele mostrar um hello full cycle, alguma coisa desse tipo. Então vou digitar http, randomfunc, ele já trouxe aqui para mim, e basicamente esse cara faz o seguinte, todo mundo que acessar a barra, ele vai receber uma função que tem um response e um request para eu poder pegar, e aqui eu só estou imprimindo o valor aqui.

**[03:36]** Então aqui no final das contas eu vou colocar assim, hello full cycle, vou colocar aqui também um h1, somente para ficar grandão, e agora o que vai acontecer, se eu rodar esse cara, ele já aparece aqui para mim, hello full cycle, era a única coisa que eu estava querendo agora aqui nessa minha aplicação, legal? Nosso próximo passo, no próximo vídeo, nós vamos gerar uma imagem docker para que nós possamos ter esse cara aqui rolando, fechou? Abraço e até o nosso próximo vídeo.

---

← [O que vamos fazer](../m02-na-pratica/f313-m02-a01-o-que-vamos-fazer.md) · [Criando imagem Docker](../m02-na-pratica/f313-m02-a03-criando-imagem-docker.md) →
