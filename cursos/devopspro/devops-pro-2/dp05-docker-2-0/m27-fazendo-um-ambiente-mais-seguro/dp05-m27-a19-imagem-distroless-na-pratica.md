---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 19
titulo: "Imagem Distroless na Prática"
duracao: "05:49"
status: transcrita
conteudo_id: 610
video_id: "e6d5c066-8d62-4386-8f59-2864b28c52f3"
temas: []
---

# Imagem Distroless na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Imagens Distroless Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a18-imagens-distroless-introducao.md) · [Quiz 12](../m28-quiz-12/dp05-m28-a01-quiz-12.md) →

## Conteúdo

Link para o Projeto:
 https://github.com/KubeDev/projeto-caotico
 Documentação da Imagem do Node:
 https://edu.chainguard.dev/chainguard/chainguard-images/getting-started/getting-started-node/

## Transcrição

**[00:00]** Então vamos agora seguir aqui o passo a passo da documentação da ChainGuard para criar essa imagem aqui de Istroless utilizando o nosso projeto aqui caótico, né? Que nós utilizamos aqui a imagem Alpine. Eu tenho aqui o projeto e se eu executar docker image ls, eu tenho aqui a minha imagem, né? de uma gs eu tenho aqui a minha imagem na última imagem que eu tive que eu criei aqui com a v5 e ela tem aqui 138 megas utilizando o alpine então agora vamos criar essa imagem e ver como é que vai funcionar eu vou seguir aqui o passo a passo da documentação inclusive se você vir aqui ó você vai ver que tem não só a imagem com o node mas diversas outras imagens então vale muito a pena você verificar que a imagem qual que você utiliza qual que você pode utilizar para refinar aí a criação da sua imagem e utilizar uma imagem distrois analisar se vale a pena ou não utilizar certo então eu vou vir aqui e vou seguir aqui o passo a passo aqui ele pede para utilizar um projeto dele eu não vou utilizar vou utilizar aqui o nosso projeto né já criado aqui e aqui embaixo eu tenho mais ou menos o modelo de dockerfile que ele pede para criar mudando aqui a imagem eu vou seguir aqui todo o passo a passo. Deixa eu pegar aqui o arquivo, vou fazer aqui a troca, certo? E essa imagem, ela tem um ponto muito interessante. Ele já cria aqui, ó, um usuário Node do grupo Node. Então, eu tenho que setar aqui, ó, o chown também no meu ambiente.

**[01:48]** também no meu ambiente aqui eu botar aqui no copy botar aqui é o ch-own de todos os arquivos e diretórios ele pede para colocar aqui também é o envi como produção eu vou colocar né botar aqui e aqui eu tenho que também fazer uma alteração na a botar aqui o omit dev, vou adicionar aqui também, o npm install, e ele fala pra tirar aqui o node, a chamada no node, né? Eu não preciso fazer aqui a chamada no node, é só botar aqui o servers.js. Então, você vê que também até a construção é mais otimizada, né? Inclusive esse lance do usuário aqui, eu, cara, curto bastante, né? Não preciso me preocupar em criar ali o outro usuário e também não vou utilizar o usuário root aqui no meu ambiente.

**[02:36]** Então, agora eu vou fazer aqui a construção da imagem, imagem GLS, tá aqui,. Imagem caótica. Vou utilizar aqui o mesmo. Tem que entrar aqui no meu diretório src. Dá um ls. Beleza. Docker image ls. Passo aqui o "-t". Coloco aqui a imagem. No caso vai ser a v6. Vou dar aqui um push. Para ele já subir isso lá para o meu repositório e aí agora eu vou executar a construção beleza aqui que aconteceu doc ah eu botei docker image Beleza. Ah, putz. Eu tenho que botar o build.

**[03:27]** Bota aqui o build. Docker build. Beleza. Show de bola. Agora ele está aqui construindo. Deixa ele terminar aqui a construção. Vamos lá. Aqui, na verdade, ele está subindo. Beleza. Agora vamos dar uma olhada. Docker e IMAX GLS. Aqui, ó. Ele criou a imagem exatamente com 128 megas a menos que o Alpine, então eu venho aqui, executo, docker container run, vamos ver se esse carinha vai rodar menos d, menos p 80, 80 aqui 80, 80 coloco aqui o nome da imagem, no caso aqui v6, e aí, beleza, se eu vir aqui, né, e colocar aqui, local roxo 8080, tá lá, a nossa aplicação rodando. DocHub. Vamos verificar lá as vulnerabilidades. Vamos ver se tem alguma vulnerabilidade lá na imagem.

**[04:49]** Aqui em Kubedev.io imagem caótica. Vamos ver aqui. Vamos ver. Ah lá, nenhuma vulnerabilidade. Então, cara, aqui nós conseguimos criar uma imagem sem vulnerabilidade então cara aqui nós conseguimos criar uma imagem sem vulnerabilidade e com 10 MB a menos do que a gente tava utilizando no Alpine como eu disse antes é uma excelente abordagem você utilizar imagens distrovas vão ser ali imagens que vão ser muito mais confiáveis em relação a vulnerabilidade, tem muito menos pacotes mas você tem também o problema de você não conseguir instalar outros pacotes caso precise e o troubleshoot, o workflow para você resolver problemas vai ser comprometido porque você não vai ter as ferramentas necessárias às vezes para detectar um problema e também não vai conseguir instalar pacotes.

**[05:46]** Então, tem que ser utilizado com sabedoria.

---

← [Imagens Distroless Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a18-imagens-distroless-introducao.md) · [Quiz 12](../m28-quiz-12/dp05-m28-a01-quiz-12.md) →
