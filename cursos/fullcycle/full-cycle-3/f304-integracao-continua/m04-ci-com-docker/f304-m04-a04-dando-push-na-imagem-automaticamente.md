---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "CI com Docker"
aula: 4
titulo: "Dando push na imagem automaticamente"
duracao: "08:33"
status: transcrita
conteudo_id: 6787
video_id: "7ba2be45-7ba2-45b1-8239-63d8eeb7d66f"
temas: []
---

# Dando push na imagem automaticamente

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [CI com Docker](f304-m04-ci-com-docker.md)

← [Gerando build da imagem via CI](../m04-ci-com-docker/f304-m04-a03-gerando-build-da-imagem-via-ci.md) · [Iniciando com Sonarqube](../m05-sonarqube/f304-m05-a01-iniciando-com-sonarqube.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a grande hora que eu quero pegar essa imagem que a gente fez dessa nossa aplicação e subir no docker hub, legal? Então como que eu consigo fazer isso no final das contas? Na realidade o processo em si não é difícil, porque a gente já tem aqui o bem bolado de como a parada funciona. Cadê onde que eu tinha colocado? Aqui, ele tem uma action que faz o push, mas para isso eu preciso usar uma action que faz o login no docker hub. Lembre-se, toda vez que você quiser subir uma imagem no docker hub, você tem que executar o comando docker login e passar ali seu usuário e senha, ou nesse caso, utilizar um processo ali utilizando o login e o seu token, legal? E é isso que eu quero fazer agora com você, legal?

**[00:51]** Então vamos lá, a primeira coisa que eu quero mostrar aqui pra você é que antes de eu gerar o build em push, eu vou colocar esse cara aqui. Vamos lá, vamos lá, aqui pra mim, e agora é a parte que dá um nó em muita cabeça de muita gente aqui. Se você perceber, aqui a gente tem secret.dockerhubusername e secret.dockerhub.token. O que isso significa pessoal? Já pensou que se pra cada vez que eu fosse configurar um pipeline de CI, todo mundo ficasse sabendo qual que é o username do meu docker hub e qual que é o meu token, não faz sentido nenhum. Então a gente tem que manter isso como um segredo, legal? E o GitHub tem essa opção. Então o que você faz no final das contas? Você vai lá no GitHub, ele tem uma parte de secret e você vai adicionar esses dois secrets com o valor que a gente quer.

**[01:54]** Vamos fazer isso agora aqui, tá? Então eu vou chegar aqui no meu repositório, cadê meu repositório bonitão? Tá aqui, eu não vou dar merge ainda porque vai ter mais coisa que a gente vai subir. Eu vou em settings, se você chegar em settings eu tenho aqui a parte de secrets, tá vendo? E nessa parte de secrets eu posso criar um novo secret. Qual que vai ser o nome do meu secret primeiro? Eu vou chamar ele de dockerhub username e nesse caso eu vou colocar o meu username Wesley Williams, legal? E agora o que eu vou fazer? Eu vou adicionar um novo secret que é o dockerhub token, legal? Esse dockerhub token no final das contas o que ele vai fazer? Ele vai dar a permissão. Como que eu consigo esse dockerhub token?

**[02:44]** Você vai fazer o seguinte, você vai entrar no dockerhub, vai estar logado nele né, então vou dar um sign in aqui pra mim, vou logar no meu dockerhub, aí eu vou chegar aqui ó, eu vou aqui em profile, acho que é account settings, a security e aqui ele tem tokens, tá vendo? Eu vou criar um novo access token, eu vou colocar aula CI full cycle 2, somente pra lembrar porque eu vou apagar, porque quem vê meu docker token, o token agora, vai poder acessar minha conta, então saiba, quando você assistir esse vídeo novamente, esse token já vai ter sido desabilitado. Eu vou dar um criar aqui, e esse aqui é o token que ele gerou.

**[03:40]** Então eu vou copiar esse meu token aqui, vou voltar aqui pra minha conta do dockerhub, e vou colocar o meu token, legal? Então agora, todas as vezes que o meu programa, o meu processo de CI precisar de um token, o que vai acontecer? Ele vai pegar, ele vai olhar nos meus secrets, vai pegar o token que eu coloquei e vai aplicar na hora que ele for rodar, e aí vai ficar muito melhor. E por último, eu vou colocar o push igual a true, aqui pra mim, legal? Então agora, o que eu vou fazer é, eu reiniciei meu Visual Studio, tá? Vamos ver se essa parada vai funcionar agora, eu vou adicionar esse cara aqui, vou adicionar minha parada do commit, vou colocar aqui que é um CI, e vou colocar o seguinte, add feature to push docker image to dockerhub, vou colocar aqui, e o bonitão tá querendo ir mesmo, hein?

**[04:54]** Essa é a minha extensão, caras. Bom, eu já sei o que é, é no meu settings do meu Visual Studio Code, daqui a pouco eu acerto. Vamos voltar aqui novamente, ele já tá dando um git add, git commit, menos m, vou passar essa minha descrição, pum, comitou, e agora eu vou dar um git push origin, e o nome da minha feature, né? Origin, e o nome da minha feature aqui que eu tô colocando. Maravilha! Subiu aqui, e agora, vamos rezar pra essa parada funcionar, ele vai começar a rodar e tá aqui, feature CI docker, eu tenho o Jobs rodando, e ele vai começar a rodar agora aqui, e agora é a hora da verdade, tá? Por quê? Porque ele vai pegar essa imagem e vai subir lá no dockerhub, então vamos aguardar aqui alguns minutinhos pra ele conseguir fazer o setup de tudo, rodar tudo que a gente precisa, e fazer o push da nossa imagem. Se tiver dado certo, a gente vai ter que ver a nossa imagem lá no nosso dockerhub. Ó, tá dando push já aqui ó, olha que maneiro galera, nossa imagem está sendo puxada lá para o dockerhub, vamos ver se ele termina e se ele faz isso mesmo, vamos lá, vamos aguardar alguns momentos, pra ele terminar todo o processo.

**[06:34]** Vamos aguardar. Maravilha! Terminou, então agora eu vou aqui no meu dockerhub, vou chegar aqui no meu próprio user aqui na home do meu cara, e olha só o que acabou de rolar aqui ó, a minha imagem que a gente acabou de subir, e foi totalmente automatizada, rodando aí, utilizando o docker, o docker não, o github actions.

**[07:21]** Vamos ver se ela funciona no meu computador? Vamos, eu vou copiar o nome da minha imagem, vou chegar agora aqui no meu visual studio code, e vou fazer o seguinte, eu vou dar um docker run menos menos rm, o nome da minha imagem, ele está pulando linha, o nome da minha imagem, pera um pouquinho, eu coloquei errado né, Wesley Williams, está faltando um szinho aqui, pronto, está baixando a imagem e rodou aqui ó, 20, o resultado da nossa soma. Então nesse momento, inclusive por exemplo, eu não sei se no momento que você está assistindo esse vídeo, se essa imagem ainda está lá, mas se ela estivesse, se você rodar, você vai ter esse mesmo resultado. Então a partir de agora, você aprendeu a desenvolver um software, rodar os testes, e depois que você rodou todos esses testes, você conseguiu gerar, a build da imagem, e subir essa imagem no docker run. Continua...

---

← [Gerando build da imagem via CI](../m04-ci-com-docker/f304-m04-a03-gerando-build-da-imagem-via-ci.md) · [Iniciando com Sonarqube](../m05-sonarqube/f304-m05-a01-iniciando-com-sonarqube.md) →
