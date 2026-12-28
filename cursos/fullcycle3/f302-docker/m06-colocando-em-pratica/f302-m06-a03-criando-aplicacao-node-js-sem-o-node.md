---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Colocando em prática"
aula: 3
titulo: "Criando aplicação Node.js sem o Node"
duracao: "07:37"
status: transcrita
conteudo_id: 6725
video_id: "c5842c60-28d4-4bc6-858f-49f624a275be"
temas: []
---

# Criando aplicação Node.js sem o Node

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Colocando em prática](f302-m06-colocando-em-pratica.md)

← [Ativando entrypoint e command](../m06-colocando-em-pratica/f302-m06-a02-ativando-entrypoint-e-command.md) · [Gerando imagem da aplicação Node.js](../m06-colocando-em-pratica/f302-m06-a04-gerando-imagem-da-aplicacao-node-js.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, no vídeo anterior a gente aprendeu a gerar uma imagem em laravel, mas o que é a parada? Se você perceber, você conseguiu botar o laravel para rodar sem ao menos ter necessariamente o PHP na sua máquina, mas muitas vezes a gente quer poder desenvolver com alguma tecnologia utilizando o docker e não necessariamente você precisa ter essa tecnologia instalada, porém o que acontece? Da forma como a gente fez nos vídeos anteriores, perceba que a gente rodou ali tudo certinho, o framework dentro da imagem, etc, mas aquilo está fechado, é um pacote fechado, se eu for desenvolver ali eu não consigo, lembra que a nossa imagem é imutável? E se eu quisesse desenvolver, por exemplo, uma aplicação a qual eu dependesse do docker para fornecer a infraestrutura da linguagem de programação, mas eu pudesse ir programando na minha máquina e vendo o resultado?

**[00:59]** E é por conta disso que a gente vai fazer esse vídeo agora e ele vai ficar bem bacana porque nós vamos fazer isso e não agora utilizar o PHP, a gente vai utilizar o Node.js basicamente, a gente vai fazer um holamundo com o Express, mas utilizando esses conceitos, legal? Então vem comigo, vamos ver como a gente consegue fazer isso, você vai perceber que eventualmente você não precisa nem ter o docker file, a gente vai ajustar isso daqui a pouco. Então vamos lá. Então a primeira coisa que eu vou fazer aqui galera, vai ser o seguinte, eu vou criar um arquivo, uma pasta chamada Node, e se você perceber eu não vou usar nada de Node na minha máquina, é como se eu não tivesse o Node.js instalado no meu computador, na verdade eu tenho, mas a gente não vai usar.

**[01:47]** Então o que a gente vai fazer aqui? Primeira coisa que a gente vai precisar é rodar o Node na nossa máquina, utilizando o docker. Então nesse nosso caso aqui, o que eu vou fazer? Eu vou entrar primeiramente na minha pasta Node, e a minha ideia é que eu consiga compartilhar a pasta do meu computador com o container que for rodar, porque dessa forma eu consigo alterar no meu computador e ver o resultado no container, essa que é a grande sacada. Então como que a gente consegue fazer isso? Então eu vou fazer o seguinte, eu vou colocar um docker run, menos "-rm", quando eu sair o template morre, ou o container morre, e agora eu vou colocar "-it", e agora começa aquela parada, eu quero compartilhar o meu volume.

**[02:35]** Então como que eu coloco? "-v", e eu ao invés de colocar o caminho completo, eu vou colocar dessa forma aqui que fica mais fácil para mim. Se você estiver usando Windows com WSL2, provavelmente você vai poder utilizar, caso contrário, se você estiver usando Windows, você vai ter que colocar o caminho inteiro e etc, a não ser que tenha um macete no PowerShell ou qualquer coisa desse tipo. Mas a ideia é, tem que ser o caminho completo do seu computador até a pasta onde você está. Isso aqui basicamente significa que é na minha pasta atual, que é essa minha pasta node, e eu quero jogar isso aí para a pasta user, eu poderia escolher qualquer pasta, src app, aqui do meu container.

**[03:22]** E agora eu também quero compartilhar aqui comigo a porta, que eu vou botar minha aplicação para rodar na porta 3000, legal? E agora eu vou colocar o nome da imagem que eu vou trabalhar, que eu vou trabalhar com a imagem aqui, node 15, legal? E agora eu vou colocar bash para eu entrar nessa minha imagem, então vamos lá, prontinho. Então estou dentro aqui de um container rodando, se eu entrar barra user, barra src, barra app, vai estar vazio, mas olha só que maneiro, se eu digitar aqui touch oi, tem que aparecer um oizinho aqui na minha máquina agora, porque tudo que eu escrever na minha máquina vai aparecer no container e tudo que aparecer no container vai aparecer na minha máquina.

**[04:15]** Então agora é a hora de a gente começar a brincar, porque eu sei que eu tenho o node JS instalado aqui para mim, tá? Então como que eu vou fazer agora aqui? Eu vou dar um npm init, dá um monte de enter aqui, só para ele gerar o projeto inicial, npm install express, menos menos save, para ele instalar o express aqui para mim também. Maravilha, está instalado, perfeito, tá vendo que o node mod está tudo aqui no meu computador galera, e eu estou rodando lá dentro do meu container. Agora eu vou criar aqui um arquivinho, sei lá, index.js e eu vou fazer nesse meu index.js eu fazer um olá mundo marotinho certinho, tá?

**[05:02]** Então vamos colocar rapidinho, const express, require express, const app igual a express, const port igual a 3000, que a gente tinha combinado, foi o que a gente expôs, e aí eu vou fazer simplesmente aquela paradinha, eu vou criar minha primeira rota, então eu vou colocar a request, a response, e esses caras aqui vão gerar uma função e eu vou dar um send aqui para esse cara falando o seguinte, full cycle, legal? Agora com o javascript, e agora eu vou dar um app.listen e aqui eu vou passar minha porta e agora aqui eu vou dar um console.log, eu vou colocar assim, rodando na porta, eu vou passar a minha porta aqui, legal?

**[06:13]** Então tenho aqui a minha app rodando aqui, app rodando não, tenho o meu programinha aqui de 10 linhas com o express aqui. Agora o que eu vou fazer, eu vou dar um node, index.js, vou dar um enter, rodando na porta 3000, vou chegar agora aqui, vou dar um localhost 2.3000 e eu tenho aqui o meu full cycle. Então perceba galera, que nesse momento aqui, se você vê, eu tô desenvolvendo na minha máquina, eu não preciso nem ter um node instalado na minha máquina e vai tá tudo funcionando. Se eu quiser trabalhar com hot reload, eu consigo fazer o que eu quiser, porque se eu alterar na minha máquina, altera ali no container, legal?

**[07:00]** Então essa que é a ideia básica. E agora você também, meu caro amigo, deve estar pensando, Wesley, mas a parada é a seguinte, como que eu faço, por exemplo, para gerar a imagem dessa aplicação nossa que a gente tá rodando? Porque você não criou nem docker file, você tá rodando dentro de um container direto? Sim, eu tô rodando dentro de um container, mas eu posso gerar a imagem da minha aplicação. E isso a gente vai ver no nosso próximo vídeo.

---

← [Ativando entrypoint e command](../m06-colocando-em-pratica/f302-m06-a02-ativando-entrypoint-e-command.md) · [Gerando imagem da aplicação Node.js](../m06-colocando-em-pratica/f302-m06-a04-gerando-imagem-da-aplicacao-node-js.md) →
