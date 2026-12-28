---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Iniciando com Docker"
aula: 4
titulo: "Removendo containers"
duracao: "04:54"
status: transcrita
conteudo_id: 6701
video_id: "f21148f8-9394-4196-8205-f22acd9cce52"
temas: []
---

# Removendo containers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Iniciando com Docker](f302-m03-iniciando-com-docker.md)

← [Publicando portas com nginx](../m03-iniciando-com-docker/f302-m03-a03-publicando-portas-com-nginx.md) · [Acessando e alterando arquivos de um container](../m03-iniciando-com-docker/f302-m03-a05-acessando-e-alterando-arquivos-de-um-container.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que você entendeu como é que funciona toda essa parada de a gente conseguir publicar portas aqui quando a gente está trabalhando com o docker, eu quero mostrar mais algumas paradinhas aqui pra você. Lembrando que quando eu rodei o comando "-d", a gente conseguiu desatachar o nosso terminal e deixar o processo rodando. Então se eu rodar um docker ps aqui, você vai ver que eu tenho meu indinex rodando. Porém, nesse momento, eu tenho algumas opções aqui. Eu posso pegar, por exemplo, o id do meu container ou o nome do meu container, eu vou pegar o id nesse momento, eu vou dar um docker stock o id do meu container. Então se eu der um docker ps agora, você vai ver que o meu container não está rodando. Logo, se eu acessar agora aqui a minha porta 80, não vai funcionar, porque o meu container não está mais rodando.

**[00:56]** Então se eu rodar aqui um docker ps "-a", você vai ver que o meu indinex aqui está funcionando nesse momento aqui, acabou de sair faz 21 segundos, e se eu botar ele pra rodar novamente, se eu der um docker start e o meu, eu acabei copiando o meu id aqui sem eu querer, e botar esse meu id pra rodar, ele vai subir novamente. Então se eu der um docker ps, você vai ver aqui que o meu container está rodando agora aqui, deixa eu colocar aqui o docker ps, que fica melhor pra você ver. Então se eu voltar agora aqui, e der um atualizar, está funcionando, está de pé o meu indinex. Então isso aqui é um ponto importante pra gente se ligar.

**[01:42]** Agora que você sacou essa ideia de a gente dar um docker stop, um docker start e tudo mais, você deve estar pensando, e como que eu removo esse meu container? Então vamos lá. Vamos usar primeiro os containers antigos que a gente tem aqui rodando. Então vou dar um docker ps "-a", eu tenho esse monte de container aqui rodando, rodando não né, parado, pentelhando aqui a minha vida e eu não vou mais utilizar esses caras. Então nesse momento eu posso copiar o id do container e dar um docker rm e o nome do meu container. Quando eu faço isso aqui, o que ele vai fazer no final das contas? Ele vai, opa, docker ps "-a", você vai ver que esse cara não está mais aqui.

**[02:29]** Então o docker rm ele remove os meus containers. Docker ps "-a", se eu pegar aqui, vamos matar esse ubuntu, o primeiro ubuntu que a gente colocou, o docker rm, o meu id, docker ps "-a", está aqui, vamos matar esse endinex aqui que já saiu, não está rodando, então vou copiar, mas agora eu não vou matar o container pelo id dele, eu vou matar o container pelo nome dele. Então vou copiar o nome do meu cara, vou dar um docker rm, o nome do meu container e ele também tem que matar. Então vou dar um docker ps "-a", e foi embora esse cara aqui também, legal? E eu vou matar novamente aqui o meu endinex, vou dar um docker rm, vou colocar o nome desse camarada aqui, e agora você vai ver que eu só vou ter o meu endinex que está app aqui nesse momento, porque ele está rodando aqui pra mim, legal?

**[03:31]** E se eu quiser matar esse meu container que está app, se eu pegar aqui e dar um docker rm, e botar o nome do meu container, ele vai falar que eu não consigo remover um container que está rodando. Então ele está recomendando aqui, ou você para esse container e remove, ou você força a remoção, você já aprendeu a parar o container, mas como que eu forço a remoção? Então eu vou rodar aqui e vou dar um "-f", o "-f", ele força e vai matar o container da forma, não interessa como, ele vai matar o processo aqui. Então vou forçar, e acabou de matar o nosso endinex, então se eu dar um docker ps "-a", não tenho mais nenhum container aqui funcionando, legal?

**[04:22]** Agora vamos começar do começo, logo no próximo vídeo, porque eu quero voltar a subir o endinex, eu quero pegar alguns detalhes aqui com você, que vai fazer muita diferença, eu quero que você se ligue de uma parada que se você não entender também, com certeza você vai apanhar muito com o docker aí no futuro, beleza? Então vamos lá!

---

← [Publicando portas com nginx](../m03-iniciando-com-docker/f302-m03-a03-publicando-portas-com-nginx.md) · [Acessando e alterando arquivos de um container](../m03-iniciando-com-docker/f302-m03-a05-acessando-e-alterando-arquivos-de-um-container.md) →
