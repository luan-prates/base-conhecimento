---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 3
titulo: "Setando ambiente"
duracao: "06:36"
status: transcrita
conteudo_id: 6971
video_id: "2cdec057-f44c-449e-81e2-fe01f057bfd1"
temas: []
---

# Setando ambiente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Links úteis para esse capítulo](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a02-links-uteis-para-esse-capitulo.md) · [Definindo interface](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a04-definindo-interface.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Seja muito bem-vindo a esse módulo onde a gente vai colocar realmente a mão na massa. A nossa ideia é que a gente possa fazer, no final das contas, uma aplicação bem simples utilizando esses conceitos que a gente aprendeu sobre arquitetura hexagonal. Agora, o grande ponto aqui que a gente tem que falar é o seguinte. Qual que é o grande sentido da gente fazer isso? É isolar o que é a nossa aplicação, de como que essa aplicação vai acessar pontos externos e como outros pontos externos podem acessar nossa aplicação. E para isso a gente vai isolar uma pequena aplicação de produtos, onde a gente vai poder ativar um produto, desativar um produto, criar um novo produto, pegar um novo produto, mas ao mesmo tempo essa aplicação vai poder ser acessada através de um web server ou também do command-line interface. Então, olha só que interessante. Pelo fato de a gente conseguir isolar essa aplicação, esses pontos externos vão poder acessar esse camarada, essa nossa aplicação, de uma forma muito simples e ao mesmo tempo nós vamos utilizar um banco de dados. Mas nós poderíamos estar utilizando um file system, a gente poderia estar usando um banco de dados na nuvem, não interessa porque a nossa aplicação ela vai estar totalmente isolada. E é por isso que, se você entender bem esses conceitos, você consegue aplicar isso em qualquer situação, em qualquer projeto. Obviamente que eu vou tentar seguir aqui bem passo a passo, nós vamos realizar testes, nós vamos criar algo assim no extremo purismo, vamos dizer, para que fique cada vez mais claro, para cada

**[01:42]** interação que a gente possa fazer, fique mais claro todo esse processo. Maravilha? Então vamos nessa aí comigo, porque tem bastante coisa, vai ter bastante código para a gente digitar para fazer pouca coisa dessa vez, mas vai ser bem interessante porque eu quero levar você nessa jornada para fixar um pouco esses conhecimentos, acho que vale a pena aqui pra gente. Beleza? Então vamos lá, como que a gente vai fazer esse processo? Nós vamos utilizar aqui a linguagem Go, mas você poderia estar fazendo isso basicamente em qualquer linguagem de programação. Para facilitar a sua vida, eu vou deixar para você o docker file e o docker compose prontinho, então você vai poder utilizar basicamente a qualquer ambiente que você tem o docker instalado, então você não vai ter que perder tempo aí instalando ambiente, um monte de coisa, basicamente é dar um docker compose app-d e você já vai ter a aplicação rodando aí pra você. Maravilha? Então esse é um ponto.

**[02:47]** Outro ponto é, você pode utilizar o Visual Studio Code com o plugin do Go, você pode usar a Golang, a Golang que é uma ideia da JetBrains, eu vou utilizar ela, mas você pode trabalhar aí da forma que você quiser. O grande ponto é que a grande sacada aqui é que com esses arquivos você vai ter um ambiente que você vai precisar para trabalhar. Eu recomendo, de uma forma ou de outra, que você baixe, instale o Go na sua máquina, fique cada vez mais, vamos dizer, solto em relação a isso, você vai se acostumando a essa linguagem fantástica e quem sabe aprender uma linguagem nova pra você não vai fazer uma boa diferença também, inclusive pra você mercadologicamente falando. Bacana? Então uma coisa que eu quero fazer aqui, inclusive eu já estou aqui no terminal, eu vou voltar do zero aqui pra começar do zero aqui com você, então deixa eu matar aqui esse meu container pra daí a gente subir tudo isso juntos. Maravilha? Então vamos lá, seguinte galera, se você configurou seu ambiente e o dockerfile e o docker-compose estiverem na mesma pasta, você vai chegar aqui e vai dar um docker-compose-app-d e ele vai subir o ambiente aqui pra você, legal?

**[04:07]** Você vai perceber que o nome do nosso container aqui vai se chamar, opa, o nome do nosso container aqui vai se chamar app-product, legal? Como que a gente vai acessar então esse camarada? Eu vou dar um docker, se você dar um docker-compose-ps, você vai ver que está rodando aqui a nossa aplicação na porta 9000, a gente vai trabalhar na porta 9000. Então eu vou fazer o seguinte, vou dar um docker exec-it app-product-bash e agora eu estou dentro do container, legal? E isso aqui já vai ser o suficiente pra gente começar a brincar com a nossa aplicação. Como nós vamos trabalhar utilizando o go-mod, que é uma forma de o Go gerenciar as dependências externas pra gente de forma automática, a gente vai criar o nome do nosso módulo que a gente vai trabalhar. Então como que a gente vai fazer? É um comando bem simples e você vai ficar bem tranquilo para trabalhar dessa forma. Então eu vou dar um go-mod-init e o nome do meu pacote, que eu vou colocar github.com barracode edu barragô traço hexagonal, legal? Somente de eu fazer isso aqui, o Go vai criar um arquivinho no final das contas aqui pra mim, chamado go.mod e aqui a minha ideia já está falando que apareceu um go-mod se eu quero ativar a integração. Então eu vou dar um ok, pra ele já fazer sempre os downloads automáticos aqui na minha máquina. Se você abrir esse arquivo aqui go.mod, você vai ver que está escrito o módulo e a linguagem, a versão da linguagem que eu estou usando, que nesse caso é a versão 1.16 do Go. Então olha só

**[05:50]** que bacana, o go-mod ele faz isso, toda vez que você utilizar um pacote externo automaticamente ele vai colocar aqui na listinha o pacote e a versão que você está utilizando. Então isso vai facilitar demais, demais mesmo a sua vida. Então você ativa o go-mod e ele vai baixando os pacotes, a gente não vai ter que ficar dando o go-get e etc pra gente poder trabalhar. Legal? Então com isso aqui a gente já tem um mínimo pra nós começarmos a nossa brincadeira. Então no próximo vídeo a gente vai começar a codificar e eu não tenho dúvidas que a gente vai aprender muito durante esse processo. Um grande abraço e a gente vê no próximo vídeo.

---

← [Links úteis para esse capítulo](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a02-links-uteis-para-esse-capitulo.md) · [Definindo interface](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a04-definindo-interface.md) →
