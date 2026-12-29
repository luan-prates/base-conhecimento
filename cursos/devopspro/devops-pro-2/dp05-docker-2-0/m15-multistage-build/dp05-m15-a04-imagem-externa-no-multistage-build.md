---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Multistage Build"
aula: 4
titulo: "Imagem externa no Multistage build"
duracao: "05:37"
status: transcrita
conteudo_id: 521
video_id: "73c38cf6-fe24-4aca-a66b-e023ed3d7720"
temas: []
---

# Imagem externa no Multistage build

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Multistage Build](dp05-m15-multistage-build.md)

← [Target para fazer o build](../m15-multistage-build/dp05-m15-a03-target-para-fazer-o-build.md) · [Usar um estágio de build como base](../m15-multistage-build/dp05-m15-a05-usar-um-estagio-de-build-como-base.md) →

## Transcrição

**[00:00]** Um outro recurso bem legal que eu posso utilizar aqui é o seguinte. Além de copiar arquivos que fazem parte das imagens intermediárias aqui do meu multistage build, eu posso também fazer cópia de arquivos que estão em outras imagens, inclusive em repositórios remotos. Pô, pra que isso, Fabrício? Pô, digamos que eu tenha uma imagem lá no meu Docker Hub que tenha um arquivo específico com algum pacote ou algo que eu preciso dele pra colocar aqui no meu processo de construção. Eu posso utilizar essa imagem lá sem problema nenhum. Inclusive, você pode criar o que a gente chama de Gold Images, que a gente vai falar daqui a pouco quando falar mais em otimização de imagem onde eu crio uma imagem com todos os pacotes necessários para criar uma outra aplicação e eu simplesmente faço a cópia calma que a gente vai ver mais sobre o gold image mais pra frente mas eu posso fazer isso eu tenho aqui como exemplo aqui eu tenho meu hub vou fazer o seguinte eu vou procurar aqui Fabrício Veronese barra pacote cadê vamos ver aqui ó pacote traço bingo vamos procurar aqui deixa eu procurar aqui o meu usuário agora eu não lembro qual foi o nome da imagem aqui ó pacote bem aqui não estava ainda indexado aqui.

**[01:27]** Eu criei tem pouco tempo. Mas eu tenho aqui a imagem. Que não tem nada nela. Só tem ali um binário. Um pacote. Um pacote.bin. Onde eu deixei dentro da imagem. Para fazer a cópia aqui. Para a minha imagem final. Então. Antes vamos fazer o seguinte, eu vou pegar aqui a minha imagem, pegar aqui o nome, pacote bin v1, esse carinha aqui, v1 certo? E vamos dar uma olhada nesse cara por dentro vou vir aqui, doc, container run, menos ip, botar aqui o nome da imagem, barra bin, barra sh, que eu não tenho batch nesse cara. Aí vai baixar aqui, beleza. Tá lá, ó, tem aqui, ó, um pacote .bin.

**[02:14]** Eu quero esse pacote dentro lá da minha imagem do Go. Pô, mole, o que eu vou fazer? Eu vou vir aqui, deixa eu dar um exit, né, e voltar lá pra minha imagem. E aí, o que eu vou ver aqui deixa eu dar um exit e voltar lá pra minha imagem e aí o que eu vou fazer aqui eu vou pegar aqui e vou deixa primeiro mudar aqui deletando esse arquivo aqui antigo que eu não vou querer mais esse carinha aqui eu vou matar vou só renomear E aqui eu vou fazer o seguinte Além desse Copy From Build Eu vou colocar aqui também Um Copy From, certo? Só que Esse Copy From vai ser de Fabrício Veronese Opa Copiei aqui Deixa eu fazer certo, pra dar certo Beleza, aqui ó botar copy from Fabrício Veronese, pacote bin v1 eu vou pegar lá do pkg barra pacote ponto bin e colocar aqui no diretório e aí o que ele vai fazer?

**[03:22]** aquele pacote ponto bin, que tá lá na imagem Fabrício Veronese pacote bin ele vai fazer aquele pacote.bin que tá lá na imagem Fabrício Veronese pacote.bin ele vai copiar aqui e vai colocar aqui sem ter que colocar aqui como intermediário então eu volto aqui eu faço doc build-t Fabrício Veronese barra app multistage bota aqui multistage coloca aqui, no caso não preciso mais passar o arquivo o doc file, coloca aqui o contexto ele vai fazer o processo, ele vai construir novamente, só que aqui, na cópia, do copy from pacote bin, ele vai pegar essa imagem lá do meu dockerhub, vai pegar o arquivo e vai copiar pra dentro da imagem.

**[04:18]** E aí, eu não preciso ter a imagem intermediária. Eu posso fazer, inclusive, essa imagem com um pacote já que eu necessito pra pular essa etapa de construção, que é o conceito do Gold Image. Mas calma, a gente vai falar mais sobre isso mais na frente, mas já te adiantando esse conceito. Ah lá, terminou. Agora eu posso vir aqui e vamos ver o que tem dentro desse cara. Docker Container Run menos D. deixa eu rodar aqui a aplicação para gente ver se vai funcionar né menos d menos p 8080 8080 bota aqui o nome da minha imagem executo tá lá vou ver aqui agora 8080 tá lá funcionando A gente chega aqui 81, 81 Eu matei já Não tá mais rodando aqui Mas esse cara tá rodando Agora vamos fazer um teste Vou pegar aqui esse container Docker container ls Pegar aqui o id Docker exec Menos it Passo aqui Barra bin, barra sh, estou aqui com o terminal, ls, meu pacote .bin, que eu copiei lá da minha imagem que estava lá no docker hub.

---

← [Target para fazer o build](../m15-multistage-build/dp05-m15-a03-target-para-fazer-o-build.md) · [Usar um estágio de build como base](../m15-multistage-build/dp05-m15-a05-usar-um-estagio-de-build-como-base.md) →
