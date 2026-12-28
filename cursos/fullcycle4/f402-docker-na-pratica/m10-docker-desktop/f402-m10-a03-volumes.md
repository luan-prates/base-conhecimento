---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Docker Desktop"
aula: 3
titulo: "Volumes"
duracao: "03:22"
status: transcrita
conteudo_id: 14657
video_id: "c02d1f4a-189d-4214-a110-6048ff6749bb"
temas: []
---

# Volumes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Docker Desktop](f402-m10-docker-desktop.md)

← [Gerenciamento e analise de imagens](../m10-docker-desktop/f402-m10-a02-gerenciamento-e-analise-de-imagens.md) · [Builds](../m10-docker-desktop/f402-m10-a04-builds.md) →

## Transcrição revisada pela plataforma

No vídeo anterior, a gente falou sobre imagens e agora a gente vai falar sobre volumes. Essa parte de volumes, é muito, mas muito bacana mesmo, apesar de ser uma área bem simples aqui no Docker Desktop.

A nossa ideia aqui, quando a gente está falando de volumes, é o seguinte: você consegue, primeiramente, visualizar informações importantes, como os volumes em uso. Sempre tem aqueles volumes que não estão sendo utilizados há um tempo, e a gente pode removê-los para resgatar espaço.

Agora, uma coisa interessante quando a gente fala de volumes é que, sempre que vocês virem esses quadradinhos, eles podem servir para clonar ou copiar. Por exemplo, se eu passar o mouse por cima da imagem, ele mostra um "copy" para o clipboard, copiando o ID dessa imagem para usar em algum lugar. Mas, no caso dos volumes, tem que tomar cuidado, porque essa ação clona o volume.

Quando eu clico em um volume, consigo ver os dados que estão nele, bem como quais containers estão utilizando esse volume. Também dá para exportar o volume – nesse caso, ele precisa de um plano de upgrade para utilizar esse recurso. Existem várias funcionalidades legais no Docker Desktop em planos pro e você pode exportar, remover ou importar volumes, e até fazer um quick export para trabalhar, lembrando que é necessário fazer o login para isso. É bem interessante, pois o sistema consegue até colocar o volume na nuvem pra você.

No geral, essa parte de volumes é simples, mas bem prática. Em vez de ter que acessar o terminal, montar o volume e navegar por ele com comandos como "ls", aqui você consegue essas informações em tempo real só clicando em alguns links. Por exemplo, se você clicar em "quero ver os containers usando volume", ele te leva direto para ver os logs do container – como aconteceu com os volumes referentes ao nosso MongoDB.

Uma coisa que eu gosto também é como tudo se interliga: clico no volume e vou pro container, clico no container e vou na imagem, e assim por diante. Isso facilita muito o gerenciamento do que está acontecendo no seu Docker.

No próximo vídeo, a gente vai continuar falando sobre builds. Vamos nessa, galera!

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou sobre imagens e agora a gente vai falar sobre volumes. E essa parte de volumes, galera, ela é muito, mas muito bacana mesmo, apesar de ser uma área bem simples aqui no Docker Desktop. A nossa ideia aqui, quando a gente está falando de volumes, é o seguinte, você consegue primeiramente, tá? Isso normalmente são informações importantes. Volumes em uso, né? A gente sempre tem alguns volumes que a gente não está utilizando. Faz um tempo que eles não estão sendo utilizados e a gente pode remover e resgatar um pouco de espaço da utilização. Agora, uma coisa interessante quando a gente está falando de volumes é que sempre... Ah, galera, um ponto importante. Toda vez que vocês verem aqui esses quadradinhos, muitas vezes ou é para você clonar ou para você copiar.

**[00:50]** Por exemplo, se eu for aqui em imagens, passar o mouse por cima, aqui ele está dando um copy para o clipboard. O que significa? Ele está copiando o ID dessa imagem para a gente usar em algum lugar. No caso aqui dos volumes, você tem que tomar cuidado porque essa ação aqui, ele clona o volume. Então, tem que tomar cuidado aqui com isso. E quando eu clico aqui nesse volume, olha só que interessante. Eu consigo ver os dados que estão nesse meu volume. Eu consigo ver quais containers estão utilizando esse volume. E aqui eu posso exportar esse volume, nesse caso ele precisa, né, pelo menos nesse momento de um plano de upgrade, né, que você tem que fazer pra poder utilizar esse recurso. Existem várias coisas interessantes aqui em relação a ao Docker Desktop que realmente estão ali num plano pro, que eu acho que...

**[01:47]** Eu não sei qual é o valor do plano, não quero nem falar de valores aqui, porque esses dados podem mudar ao longo do tempo. Mas o fato é, você pode fazer uma exportação, dependendo do seu plano, você pode remover o volume, e você também pode fazer importações aqui de volume. Uma outra coisa também interessante é que você pode fazer um quick export para você conseguir trabalhar, né? E você pode, para isso você tem que fazer o login aqui também. É bem interessante porque ele pode exportar e dependendo ele consegue colocar isso na nuvem aqui para você. Então, essa parte de volumes em si, de forma geral, ela é simples. Mas, novamente, pensa só, clicou você sabe os dados de volume o que normalmente alguém faria para pegar esses dados sobe um container, monta um volume montou o volume, você entra no terminal dá um ls e começa a navegar sobre os volumes aqui não, aqui você consegue ter essa informação em tempo real somente clicando em um dos links.

**[02:46]** Quero ver os containers usando volume, mesma coisa. Clico no container, eu caio aqui para ver todos os logs aqui desse meu container e nesse caso, né, são os volumes que estavam referentes ao nosso MongoDB, tá? Então, uma coisa que eu gosto também é que uma coisa liga, linca com a outra, né? Eu clico no volume e vai pro container, eu vou no container, clico na imagem, clico na imagem, vou pra não sei pra onde, então isso é bem bacana pra que você consiga gerenciar tudo o que tá acontecendo no seu dock. Gosto bastante desse tipo de recurso e agora no próximo vídeo a gente vai seguir falando sobre builds. Vamos nessa!

---

← [Gerenciamento e analise de imagens](../m10-docker-desktop/f402-m10-a02-gerenciamento-e-analise-de-imagens.md) · [Builds](../m10-docker-desktop/f402-m10-a04-builds.md) →
