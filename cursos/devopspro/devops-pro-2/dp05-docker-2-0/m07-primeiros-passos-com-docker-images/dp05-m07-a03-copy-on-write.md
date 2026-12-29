---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Primeiros passos com Docker Images"
aula: 3
titulo: "Copy-on-Write"
duracao: "03:38"
status: transcrita
conteudo_id: 476
video_id: "5e66c9b2-662a-45ab-80eb-860de15a3536"
temas: []
---

# Copy-on-Write

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Primeiros passos com Docker Images](dp05-m07-primeiros-passos-com-docker-images.md)

← [OverlayFS na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a02-overlayfs-na-pratica.md) · [Formas de criar uma Imagem Docker](../m07-primeiros-passos-com-docker-images/dp05-m07-a04-formas-de-criar-uma-imagem-docker.md) →

## Transcrição

**[00:00]** Antes da gente encerrar aqui com o Overlay File System e ir para a construção de imagens de container, eu quero falar com você sobre um padrão utilizado aqui no Overlay, que é o Copy on Write. Esse cara também é utilizado na hora de construir imagens de container. O que acontece? Eu tenho aqui a minha primeira camada, eu tenho a minha segunda camada com o merge aqui e eu tenho aqui o meu merge, que é o meu sistema de arquivo montado com o overlay file system aqui eu tenho o arquivo na primeira camada o arquivo na segunda camada e o que eu adicionei aqui com o merge que foi para a segunda camada, porque é a camada superior, agora o que acontece se eu pegar aqui o conteúdo da camada 1, desse arquivo aqui que está na camada 1, 0, 1, camada, e alterar?

**[00:54]** Agora, como é que ele está? Se eu vir aqui e dar um cat overlay merge e botar o 01, ele está lá. Vou botar aqui minha senha. Ele está lá. Aqui o teste na primeira camada. Agora, eu vou alterar esse arquivo. Eu vou pegar esse arquivo e vou colocar um outro conteúdo e salvar aqui no merge, sobrescrevendo o arquivo que eu peguei da primeira camada vamos ver o que vai acontecer eu venho aqui echo e boto alteração alteração no arquivo da primeira vou botar sim, alteração no arquivo Vai, desse jeito aqui Já tá legal E aí eu vou botar aqui o sudo Na E aí eu vou botar aqui Overlay Merge, 01 Camada, e aí Executo, ó, ele alterou o arquivo Se eu fizer aqui o cat Novamente Ele tá lá, alteração no arquivo seu fizer aqui o cat novamente né ele tá lá alteração no arquivo vamos entender o que que aconteceu eu vou executar aqui o time overlay na e vamos ver olha só que interessante eu coloquei o conteúdo aqui na camada txt e agora eu tenho o 01 na primeira camada e na segunda camada e aí esse é o copy and write pattern utilizado no overlay toda vez que eu vou alterar um arquivo que faz parte das

**[02:37]** minhas camadas de sistema de arquivo inferiores que estão abaixo ele vai fazer uma cópia do arquivo e adicionar, como ele fez aqui. Se eu pegar aqui o conteúdo do arquivo na primeira camada, eu pegar aqui sudo cat overlay segunda camada 01 e executar tá alteração no arquivo então sempre que eu vou trabalhar alterando um arquivo que já existe na minha camada inferior ele vai fazer essa cópia para cam camada superior. E por que isso é importante? Porque toda vez que eu faço isso, eu estou ocupando mais espaço de armazenamento, já que eu estou copiando esse arquivo.

**[03:32]** Então, é algo que a gente deve evitar na construção de imagem. Mas a gente fala sobre isso daqui a pouquinho.

---

← [OverlayFS na Prática](../m07-primeiros-passos-com-docker-images/dp05-m07-a02-overlayfs-na-pratica.md) · [Formas de criar uma Imagem Docker](../m07-primeiros-passos-com-docker-images/dp05-m07-a04-formas-de-criar-uma-imagem-docker.md) →
