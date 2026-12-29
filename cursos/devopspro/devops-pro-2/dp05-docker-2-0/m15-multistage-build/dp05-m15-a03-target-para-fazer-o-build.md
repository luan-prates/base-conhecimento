---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Multistage Build"
aula: 3
titulo: "Target para fazer o build"
duracao: "03:31"
status: transcrita
conteudo_id: 520
video_id: "59c64652-813d-42fc-bc2b-4276b216c24a"
temas: []
---

# Target para fazer o build

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Multistage Build](dp05-m15-multistage-build.md)

← [Multistage build na prática](../m15-multistage-build/dp05-m15-a02-multistage-build-na-pratica.md) · [Imagem externa no Multistage build](../m15-multistage-build/dp05-m15-a04-imagem-externa-no-multistage-build.md) →

## Transcrição

**[00:00]** Agora, você deve estar pensando o seguinte, pô, legal Fabrício, eu tenho aqui as duas imagens construídas, eu posso utilizar aqui as duas imagens, mas por algum motivo, como por exemplo, você está desenvolvendo aqui, utilizando o container, você não quer utilizar, você não quer construir a imagem app, mas você quer construir a build para fazer algum teste. tem app mas você quer construir a build para fazer algum teste né você não quer passar pelo processo de construção do app até porque essa imagem ela não fica disponibilizada depois no final né se eu pegar aqui né e limpar isso aqui tudo ele não vai estar disponível deixa eu pegar aqui e executar docker image rm certo pegar aqui e remover a deixa eu rodar aqui docker container rm menos f docker container rm menos qa aqui opa opa container ls menos qa, deletar aqui esses containers, deletar aqui essa imagem, docker image ls, pegar aqui essa imagem, docker image rm, deletar aqui, docker imagerm aqui também. Certo?

**[01:25]** Aqui também. Se eu, cara, listar aqui e eu botar para construir novamente, utilizando o docker-build-t, pegando aqui o app-multistage, agora eu vou utilizar direto o docker- multistage se eu rodar ele aqui simplesmente construir dando ls eu só tenho a imagem final eu não tenho essa imagem aqui mas se eu quero rodar aqui pra ambiente de desenvolvimento tô rodando quero fazer algum, como é que eu faço? Você pode passar aqui, no momento da construção da sua imagem, antes de passar aqui o contexto, você pode definir aqui o target.

**[02:18]** E aí você passa o nome aqui da imagem intermediária ou da final também. o nome aqui da imagem intermediária ou da final também. Então, você pode colocar aqui, ó. Opa, build, passar aqui. E ele vai fazer... Opa, fiz errado. Mas, espera, dá certo. Aqui, ó. Passo aqui o target build. E aí, o que vai acontecer? Ele vai criar aqui, ó, a imagem com 1.3 gigas. Por quê? Porque eu botei como target essa imagem aqui. Então, você pode, em cenários como esse, onde você está trabalhando com multistage, você quer utilizar uma imagem que faz parte das imagens intermediárias para verificar a construção, para criar a imagem para poder debugar dentro da imagem, enfim, para fazer qualquer processo, você pode definir aqui o target na construção e ele vai construir somente essa imagem.

**[03:12]** E, claro, se essa imagem utiliza outras imagens intermediárias, ele vai fazer o processo de construção também. Só não vai estar disponibilizado aqui para você, porque não foi o target que você colocou. Então, quer construir uma imagem específica aqui do multistage, é só especificar o target.

---

← [Multistage build na prática](../m15-multistage-build/dp05-m15-a02-multistage-build-na-pratica.md) · [Imagem externa no Multistage build](../m15-multistage-build/dp05-m15-a04-imagem-externa-no-multistage-build.md) →
