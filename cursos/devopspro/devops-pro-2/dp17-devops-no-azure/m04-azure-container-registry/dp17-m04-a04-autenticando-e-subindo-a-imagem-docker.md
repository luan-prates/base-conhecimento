---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure Container Registry"
aula: 4
titulo: "Autenticando e Subindo a Imagem Docker"
duracao: "08:29"
status: transcrita
conteudo_id: 1171
video_id: "d77117b7-2097-4e96-8425-3bb9c260e57a"
temas: []
---

# Autenticando e Subindo a Imagem Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure Container Registry](dp17-m04-azure-container-registry.md)

← [Criação do Azure Container Registry com Terraform](../m04-azure-container-registry/dp17-m04-a03-criacao-do-azure-container-registry-com-terraform.md) · [Autenticando e Subindo o Helm Chart](../m04-azure-container-registry/dp17-m04-a05-autenticando-e-subindo-o-helm-chart.md) →

## Transcrição

**[00:00]** Bom, agora que a gente tem aqui os dois container hashtags criados, vamos ver como trabalhar com o Docker e com o Helm aqui utilizando eles. Como eu disse antes, o Azure Container Hashtag, ele trabalha com qualquer artefato compatível com o CI, com o Open Container Initiative. Então, vai funcionar com o Docker, vai funcionar com o Helm, Então vai funcionar com Docker, vai funcionar com Helm, eu vou mostrar para você como. Primeira coisa que eu vou ter que fazer aqui é autenticar o meu usuário aqui com esse hash. Eu mostrei no vídeo anterior que eu poderia utilizar aqui o usuário administrativo, habilitar aqui o admin user, pegar esse usuário, a senha e executar lá o Docker login. Mas não é dessa forma que eu vou fazer aqui aqui o que que eu vou fazer eu vou vir aqui para o meu terminal e vou executar essa autenticação direto com o azcli com meu Azure CLI então para isso eu vou executar aqui o comando azacrlogin name, opa, name, e colocar aqui o nome do meu registry, que no caso aqui é o dopacrdock.

**[01:18]** E aí, eu venho aqui, coloco, executo, e aí ele vai autenticar. Claro, por quê? Porque eu já estou autenticado aqui com o AZ login. Opa, deixa eu ver aqui. Opa, é ACR, ó. Já pensei assim, será que eu fiz besteira? Aqui, ó, ACR login, fiz besteira. Faz certo, dá certo. Executo. E aí ele vai autenticar aqui corretamente. Olha lá, já foi. Por quê? executo e aí ele vai autenticar aqui corretamente ela já foi porque porque eu tô autenticado aqui com o az série com o meu usuário e tem lá o az login e autentiquei caso você não tenha o az série ea forma mais simples você fazer autenticação com certeza é habilitando aqui o admin user e fazendo autenticação no Docker, como eu fiz no vídeo anterior.

**[02:09]** Então, eu agora, nesse caso, já estou autenticado. E aí, eu vou fazer aqui o seguinte, eu vou pegar aqui uma imagem Docker qualquer e vou colocar aqui na minha máquina e subir para o meu repositório, no caso o ACR. Então eu vou executar aqui o docker image pool e vou pegar aqui o conversão temperatura B1. Vou baixar aqui a imagem para a minha máquina. Ele vai baixar aqui a imagem do meu projeto.

**[02:58]** E aí eu vou conseguir ter aqui a imagem para subir para o repositório. vou conseguir na ter aqui a imagem para subir para o repositório poderia fazer aqui um docker build construir a imagem subir sem problema nenhum mas aqui para facilitar já tem a imagem uma imagem base vou utilizar ela tá fazendo aqui terminando aqui o download na internet hoje não está ajudando muito aqui, mas beleza, vamos lá. Aqui, 24 MB, está ali só mais um pouquinho. E aí, eu tendo a minha imagem aqui local, já está extraindo, ok. Agora vai rapidinho. Mas eu tendo aqui a minha imagem local, o que eu vou fazer?

**[03:44]** Eu vou ter que renomear essa imagem. Agora vai rapidinho. Mas eu tendo aqui a minha imagem local, o que eu vou fazer? Eu vou ter que renomear essa imagem. Porque eu tenho aqui a minha imagem seguindo o padrão de nomenclatura utilizando o repositório do Docker Hub. Utilizando aqui o namespace do Docker Hub. Terminando aqui, eu eu tenho a minha imagem local eu vou renomear essa imagem para seguir um padrão que o meu docker-c-ali meu docker-c-li e o meu docker-gmail entenda que eu não vou colocar essa imagem no docker hub eu vou colocar o meu repositório lá do edge então beleza que ela. Aqui, ó. Terminou. Inclusive, mostra aqui, ó. Docker.io, né? Então, beleza. O que eu vou fazer aqui?

**[04:31]** Docker image ls. Está aqui a minha imagem. Ok. E aí, eu vou executar aqui o Docker tag. Pegando aqui essa imagem. Colocando aqui o V1, e agora mudando o nome para seguir o padrão de nomenclatura para que o Docker entenda que não vai para o Docker Hub, vai para o meu ACR. E aí, qual vai ser esse padrão? O que eu vou ter que fazer? Eu vou ter que pegar o login server, que foi exatamente aqui que eu botei um output do meu projeto Terraform e aqui, né, no painel consigo pegar aqui também, vou colar aqui, porque eu preciso desse endereço pra saber que não vai pro Docker Hub, vai pro meu ACR e aí eu posso colocar aqui, ó, Fabrício Veronese conversão temperatura V1 dessa forma aqui e aí eu renomeio beleza se eu vir aqui ó doc image opa RS tá aqui ó agora eu tenho aqui os dois ó pro meu ACR e também pro docker pro docker hub então agora eu vou pegar aqui o nome dessa imagem e eu vou executar o docker, pro docker hub então agora eu vou pegar aqui o nome dessa imagem e eu vou executar o docker push, lembrando eu já estou autenticado porque eu utilizei o az acr login então vem aqui, executo e olha lá, agora ele está subindo, só que ao invés de subir pro meu docker hub, ele está subindo lá o az, tanto que você vê que ele está subindo, só que ao invés de subir para o meu Docker Hub, ele está subindo lá o Azure, tanto que você vê que ele está subindo todas as camadas, por quê? Porque eu não tenho

**[06:11]** o cache das camadas lá no ACR, eu não subi nada ainda para lá, então aqui ele vai pegar tudo, ele vai vir aqui e vai subir tudo que é necessário, todas as camadas da minha imagem, olha lá, subiu beleza, agora eu posso vir aqui e fazer aqui a verificação, repositories beleza, olha lá, tem aqui o repositório, e olha lá eu tenho aqui a minha imagem, o meu repositório comão temperatura. E aí, no caso aqui, eu tenho a tag que vai ser a V1. Eu poderia, inclusive, tirar esse Fabrício Veranese. Eu botei aqui de bobeira. Poderia, vamos até subir aqui de novo.

**[06:58]** Poderia fazer o seguinte. Ao invés de Fabrício Veranese, poderiaado aqui no tag colocar essa forma aqui ó certo E aí docker push vamos lá botar aqui conversão temperatura e aí ele vai subir vamos lá ele agora como eu já tenho imagem a lá com outro nome, ele já entende e, cara, ele não vai subir ele vai utilizar o que já tem lá, e aí se eu vir aqui, ó no meu repositório vamos atualizar olha lá, conversão, temperatura e aí eu tenho aqui V1 de boa, consigo deletar consigo fazer aqui o gerenciamento, consigo criar o webhook e tudo mais então, consigo inclusive fazer um deploy aqui caso eu queira, não gosto de fazer deploy aqui direto tá, eu gosto de fazer separadamente com outro projeto terraform e tudo mais, mas dá pra fazer aqui também, beleza? Bom então é assim que eu trabalho com o ACR e o Docker.

**[08:09]** É importante você estar autenticado ali para você conseguir subir. E agora eu quero mostrar para você como trabalhar aqui com, agora, o repositório utilizando aqui o chart com o Helm. Mas, no próximo vídeo.

---

← [Criação do Azure Container Registry com Terraform](../m04-azure-container-registry/dp17-m04-a03-criacao-do-azure-container-registry-com-terraform.md) · [Autenticando e Subindo o Helm Chart](../m04-azure-container-registry/dp17-m04-a05-autenticando-e-subindo-o-helm-chart.md) →
