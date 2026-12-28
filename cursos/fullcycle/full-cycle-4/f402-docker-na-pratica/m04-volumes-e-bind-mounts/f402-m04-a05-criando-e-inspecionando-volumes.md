---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Volumes e Bind-Mounts"
aula: 5
titulo: "Criando e inspecionando volumes"
duracao: "05:04"
status: transcrita
conteudo_id: 14609
video_id: "379c8e0e-885c-4c4f-9493-c60ff5100186"
temas: []
---

# Criando e inspecionando volumes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Volumes e Bind-Mounts](f402-m04-volumes-e-bind-mounts.md)

← [Utilizando o parâmetro mount](../m04-volumes-e-bind-mounts/f402-m04-a04-utilizando-o-parametro-mount.md) · [Realizando montagem de um volume e copiando arquivos](../m04-volumes-e-bind-mounts/f402-m04-a06-realizando-montagem-de-um-volume-e-copiando.md) →

## Transcrição revisada pela plataforma

Acredito que, sobre bind mounts, é isso que eu tinha para passar, e agora chegou a hora de a gente falar sobre volumes. Os volumes são importantes e têm mais algumas coisas interessantes, mais comandos, mais coisas que a gente tem que se ater. 

Primeira coisa: para você trabalhar com volume, você tem que criar um volume. Para isso, eu vou colocar docker. Se você quiser saber todas as opções, você dá um menos - -help, ou você vai dar um create, e eu vou colocar aqui, my_volume. Quando eu fizer isso, ele criou um volume, e quem está gerenciando isso para mim é o docker. Em tese, aqui eu nem sei onde esse volume está guardado no meu computador. E a minha ideia é exatamente essa: eu não quero saber, porque se eu quiser saber onde está guardado, tem algo errado. Então, nesse caso, é melhor usar bind mount ao invés de usar volume. Mas, como eu quero que o Docker gerencie isso para mim, eu não quero nem saber onde essa pasta está.

Obviamente, se você for procurar onde o docker é instalado, dá para ver onde ficam os arquivos do overlay, dá para ver as camadas onde os volumes ficam guardados. Mas a ideia do volume é exatamente essa: você não ficar mexendo nele, você não ficar mexendo nos arquivos dele; quem vai gravar os dados nele vai ser o seu container.

Mas a diferença é que o seu container, usando um volume, se o container cair, a gente remove e cria outro, os arquivos do volume vão estar salvos. Então, o volume, de forma geral, para desenvolvimento, alterou na minha máquina, alterou lá, ele não é recomendado. O que é recomendado, nesse caso, é bind-mount.

Então, agora que eu tenho isso, eu vou dar um docker volume ls e eu consigo ver todos os volumes da minha máquina. Observe que interessante: eu consigo ver todos os volumes da minha máquina. Assim, eu tenho alguns volumes que ele gerou automaticamente; eu tenho um volume aqui chamado external storage; eu tenho my_volume; aqui eu tenho um volume do VS Code; um volume criado aqui para o meu negócio de IA; então, eu tenho um monte de volumes aqui.

Se eu quiser, inclusive, eu posso dar um docker, eu acho que é isso, volume prune. E quando eu fizer isso, ele vai apagar todos os meus volumes. Somente para você saber. Eu não quero apagar todos os meus volumes aqui, porque eu tenho algumas coisas rodando e eu não quero perder. Eu vou dar um N aqui, somente para você saber, mas é importante você se ligar disso aqui.

Se você olhar aqui, quando eu dou um LS no volume, eu consigo ver aqui o meu volume, e uma coisa interessante, para você se ligar, é que o driver aqui utilizado, ele é um driver local. Então, isso significa que esse volume está aqui guardado localmente. Se você, em algum momento, quiser trabalhar com um volume fora da sua máquina, você muda esse driver, e esse driver vai poder fazer a conexão com você, com o Cloud Provider ou qualquer coisa desse tipo. Você consegue escolher sistema de arquivos, NFS, Network File System. Na hora de criar o volume, você pode até colocar ele como local, falar que ele é um Network File System, e você também pode, por exemplo, falar qual é o IP onde ele vai buscar isso. Logo, dá para ter bastante opção. No nosso caso aqui, local, ele criou aqui para mim: my_volume.

E agora, uma coisa interessante para você ver é o seguinte: se eu der um Docker Volume Inspect e colocar o nome do meu volume, ele vai trazer aqui para mim um JSON com todas as informações do meu volume. Então, isso é interessante você ver. Tem algumas coisas que eu quero que você olhe só por questão de curiosidade. Que é o seguinte: ele fala que o driver é local; eu não tenho labels – labels nos ajudam a conseguir filtrar e tals. A gente não usa de forma geral, principalmente aqui para desenvolvimento. E aqui é o ponto interessante: lembra que eu falei que ele cria esse volume em alguma pasta do meu computador? Aqui ele está falando no mount point, onde é essa pasta. Então, ele está falando: essa pasta aqui, fica no seu* “var/lib/docker/volumes/my_Volume/_data”*. É aqui que o meu volume está guardando os arquivos. Então, se em algum momento eu falar, "eu quero acessar esse arquivo de alguma forma", eu consigo vir aqui e ver onde ele está: "Name: my_volume, Options: null, Scope: Local”

Então, isso aqui é só para você saber que você consegue entender um pouco mais sobre esses volumes no dia a dia. No próximo vídeo, a gente vai criar o nosso container fazendo a montagem desse nosso volume.

## Transcrição

**[00:00]** bom pessoal eu acho que sobre bind mounts é isso que eu tinha pra passar e agora chegou a hora de a gente falar sobre volumes volumes é importante tem mais algumas coisas interessantes, mais comando mais coisas que a gente tem que se ater então vamos lá, primeira coisa pra você trabalhar com volume, você tem que criar um volume, tá? como que eu crio um volume? eu vou colocar docker,, né? Se você quiser saber todas as opções, você dá um menos menos help, ou você vai dar um create, e eu vou colocar aqui, ó, my volume. Legal? Quando eu fizer isso, ele criou um volume, e quem tá gerenciando isso pra mim é o docker. Em tese aqui, eu nem sei aonde esse volume está guardado no meu computador, legal?

**[00:46]** e a minha ideia é exatamente essa eu não quero saber porque se eu quero saber onde está guardado tem algo errado então nesse caso é melhor usar bind mount ao invés de usar volume, mas como eu quero que o Docker gerencie isso pra mim eu não quero nem saber onde essa pasta tá, obviamente, tá? Se você for fuçar onde que o docker é instalado, né, dá pra você ver onde fica os arquivos do overlay dá pra, as camadas dá pra você ver onde que os volumes ficam guardados mas a ideia do volume é exatamente essa, você não ficar mexendo nele você não ficar mexendo nos arquivos dele quem vai gravar os dados nele vai ser o seu container. Mas a diferença é que o seu container usando um volume, se o container cair, a gente remover e criar outro, os arquivos do volume vão estar salvos.

**[01:34]** Então, o volume, de forma geral, para desenvolvimento, alterou na minha máquina, alterou lá, ele não é recomendado. O que é recomendado nesse caso é bind-mount. Então, agora que eu tenho isso, eu vou dar um docker volume ls e eu consigo ver todos os volumes, tá? Da minha máquina. Olha só que interessante. Eu consigo ver todos os volumes da minha máquina. Então, ó, eu tenho alguns volumes que ele gerou automaticamente, eu tenho um volume aqui chamado external storage, eu tenho my volume, aqui eu tenho um volume do VS Code, um volume criado aqui pro meu negócio de IA, então eu tenho um monte de volume aqui se eu quiser, e inclusive eu posso dar um docker, eu acho que é isso, volume prune. E quando eu fizer isso, ele vai apagar todos os meus volumes, tá?

**[02:24]** Somente pra você saber. Eu não quero apagar todos os meus volumes, tá? Somente para você saber. Eu não quero apagar todos os meus volumes aqui, que eu tenho algumas coisas rodando, e eu não quero perder, tá? Eu vou dar um N aqui, somente para você saber, mas é importante você se ligar disso aqui. Se você olhar aqui quando eu dou um LS no volume, eu consigo ver aqui o meu volume, e uma coisa interessante aqui, para você se ligar, é que o driver aqui utilizado, ele é um driver local. Então, isso significa que esse volume está aqui guardado localmente. Se você, em algum momento, quiser trabalhar com um volume fora da sua máquina, você muda esse driver e esse driver vai poder fazer a conexão com você, com o Cloud Provider ou qualquer coisa desse tipo. Você consegue escolher sistema de arquivos, NFS, Network File System.

**[03:14]** Na hora de criar o volume, você pode até colocar ele como local, falar que ele é um Network File System e você também pode, por exemplo, falar qual é o IP onde ele vai buscar isso aí, tá? Então dá para ter bastante opção. No nosso caso aqui, local, ele criou aqui para mim, ó, My Volume. E agora, uma coisa interessante aqui para você ver é o seguinte, se eu der um Docker Volume Inspect e colocar o nome do meu volume, ó, ele vai trazer aqui pra mim um JSON com todas as informações do meu volume. Tá? Então, isso é interessante você ver. Tem algumas coisas aqui que eu quero que você olhe só por questão de curiosidade, tá? Que é o seguinte, né?

**[04:01]** Olha só que interessante. Ele fala que o driver é local eu não tenho labels, labels nos ajudam a conseguir filtrar e tal, cara, a gente não usa de forma geral, principalmente aqui pra desenvolvimento e aqui é o ponto interessante lembra que eu falei que ele cria esse volume em alguma pasta do meu computador aqui ele está falando no mount point aonde é essa pasta então ele está falando no mount point aonde é essa pasta. Então ele está falando, olha, essa pasta aqui, ó, fica no seu var, lib, docker, volumes, myVolume, underline data. É aqui que o meu volume está guardando os arquivos. Então se em algum momento eu falar, poxa, eu quero acessar esse arquivo de alguma forma, eu consigo vir aqui e ver onde ele está, o nome dele é MyVolume, Scope Local e Options aqui como Null.

**[04:47]** Então isso aqui é só para você saber que você consegue entender um pouco mais sobre esses volumes ali no dia a dia, fechou? No próximo vídeo a gente vai agora criar o nosso container fazendo a montagem desse nosso volume, então vamos nessa.

---

← [Utilizando o parâmetro mount](../m04-volumes-e-bind-mounts/f402-m04-a04-utilizando-o-parametro-mount.md) · [Realizando montagem de um volume e copiando arquivos](../m04-volumes-e-bind-mounts/f402-m04-a06-realizando-montagem-de-um-volume-e-copiando.md) →
