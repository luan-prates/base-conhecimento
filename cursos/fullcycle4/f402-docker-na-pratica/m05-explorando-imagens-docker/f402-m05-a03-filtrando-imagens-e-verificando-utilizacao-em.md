---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Explorando imagens Docker"
aula: 3
titulo: "Filtrando imagens e verificando utilização em disco"
duracao: "03:53"
status: transcrita
conteudo_id: 14615
video_id: "5da46c4c-8805-4b52-9e4a-750e56f02df2"
temas: []
---

# Filtrando imagens e verificando utilização em disco

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Explorando imagens Docker](f402-m05-explorando-imagens-docker.md)

← [Gerenciando e imagens com profundidade](../m05-explorando-imagens-docker/f402-m05-a02-gerenciando-e-imagens-com-profundidade.md) · [DockerHub, imagens confiáveis e SBOM](../m05-explorando-imagens-docker/f402-m05-a04-dockerhub-imagens-confiaveis-e-sbom.md) →

## Transcrição revisada pela plataforma

Eu sei que no vídeo anterior eu abusei um pouco de vocês com o vídeo grande. Raramente eu faço vídeo grande, mas eu queria seguir aquele caminho inteiro de raciocínio. Agora o objetivo é conseguir mostrar um pouco mais sobre essa ideia de imagens e versões dessas imagens até que a gente consiga fazer um filtro ou algo desse tipo, para que a gente vá para o Docker Hub e essa história toda comece a se conectar de uma forma mais visual e que você entenda, inclusive, mais sobre como funciona essa parte de segurança, o que é confiável, as versões etc.

Para isso, eu vou simplesmente fazer algumas coisas simples. Eu vou dar um Docker pull ginx na versão 1.22. Está baixando aqui o nginx versão 1.22; vou baixar a versão 1.21 e também a versão 1.20. Aqui, provavelmente, eu já tinha a imagem atualizada.

Muitas vezes você vai perceber que, no Docker Hub, há opções de filtrar as imagens pelas versões e coisas desse tipo, mas saiba que, apesar do Docker Hub ser uma ferramenta fantástica — e eu recomendo realmente você utilizar — você pode fazer alguns filtros por aqui. Imagine que eu quero ver as imagens anteriores à versão Nginx 1.22. Então, aguarde um pouquinho. Docker images,* - -filter before=nginx1.22*. Nesse caso, ele trouxe todas as imagens do nginx na versão 1.21, que foi feita há dois anos.

Depois, eu quero que a gente veja qual é a última versão do Nginx, por exemplo. Se você começar a perceber, é possível fazer alguns filtros que vão ajudar no dia a dia. Mas também, algo que às vezes as pessoas não sabem, são comandos simples que ajudam, principalmente com imagens e volumes. Já que já falamos sobre volumes, vou juntar volumes e imagens aqui.

Você pode usar um comando chamado *docker system df*. Esse comando traz uma lista das imagens que você tem, quantas imagens estão ativas, qual é o tamanho dessas imagens e, se eu remover — principalmente aquelas que não estão ativas —, consigo recuperar 67% de espaço na minha máquina, ou seja, 712 megas. Em containers, tenho um container ativo de 12K em que estou trabalhando. Em volumes, tenho 22 volumes na máquina, com 7 gigas de utilização. Sobre o build cache, vamos falar um pouco depois, pois há nuances bem bacanas que poucas pessoas conhecem na hora de construir imagens.

O Docker tem duas formas de construir imagens e drivers e, principalmente para produção, você vai ter que usar uma em específico, que traz diversas vantagens. Agora, acredito que estamos prontos para ir especificamente ao Docker Hub. Só para que o vídeo do Docker Hub não fique longo, vou parar este vídeo aqui e continuamos somente com o Docker Hub. Vamos nessa.

## Transcrição

**[00:00]** Bom, galera, eu sei que no vídeo anterior eu abusei um pouco de vocês com o vídeo grande, tá? Raramente eu faço vídeo grande, mas eu queria seguir aquele caminho inteiro de raciocínio, tá? Agora, o nosso objetivo vai ser o quê? Eu conseguir mostrar um pouco mais sobre essa ideia de imagens e versões dessas imagens até que a gente consiga fazer um filtro ou qualquer coisa desse tipo, para que a gente vá para o Docker Hub e essa história toda começar a se conectar de uma forma mais visual e entender, inclusive, mais sobre como é que funciona essa parte de segurança, o que é confiável, as versões e tudo mais, tá? Então, para isso, eu vou simplesmente fazer algumas coisinhas simples aqui, tá? Eu vou dar um Dockercker pull no Nginx na versão 1.22 legal?

**[00:51]** tá baixando aqui o Nginx versão 1.22, vou baixar aqui versão 1.21 vou baixar aqui também a versão 1.20 né? Aqui provavelmente eu aqui também, ó, versão 1.20, né, aqui provavelmente eu já tinha, ó, ó, a imagem já tá up to date, então provavelmente eu já tinha. Então, o que que acontece agora que eu tenho esse cara? Muitas vezes você vai perceber que lá no Docker Hub você tem opções de filtrar as imagens pelas versões e coisas desse tipo, mas saiba, galera, que apesar do Docker Hub ser uma ferramenta fantástica e eu recomendo realmente você utilizar, você vai entender o porquê, você pode fazer alguns filtros também por aqui. Menos, menos filter.

**[01:37]** Imagina que eu quero ver as imagens antes da versão Nginx 1.22. Então, olha... Opa, espera um pouquinho. Docker images menos menos filter before, ah, before igual 1.22. Então, nesse caso aqui, olha só que interessante. Ele trouxe aqui para mim todas as imagens, tá? Do Nginx na versão 1.21, que foi feita há dois anos atrás. Depois eu quero que a gente veja qual é a última versão do Nginx, por exemplo. Então, se você começa a perceber, você consegue fazer alguns filtros que vão te ajudar ali no dia a dia.

**[02:23]** Mas também, algo que às vezes as pessoas não sabem, são comandos bem simples que vão te ajudar, principalmente com imagens e volumes. Já que a gente já falou sobre volumes, eu vou juntar volumes e imagens aqui. Você pode dar um comando chamado docker system df. Esse cara aqui, ele vai trazer aqui para você uma lista das imagens que você tem, quantas imagens estão ativas, qual que é o tamanho dessas imagens, e se eu, né, remover, principalmente eu acho que essas que não estão ativas, eu consigo retornar de espaço na minha máquina em 67%, ou seja, 712 megas. Containers, olha só, tenho aqui de container um ativo 12K que eu estou trabalhando.

**[03:11]** Volumes, eu tenho 22 volumes na minha máquina, com 7 gigas de utilização aqui para mim. E o build cache, a gente vai falar sobre isso um pouco depois, porque tem algumas coisas, umas nuances bem bacanas, que poucas pessoas sabem na hora de construir imagens, tá? O Docker tem duas formas de construir imagens e drivers, e principalmente pra produção, você vai ter que usar um em específico, que vai trazer diversas vantagens aí pra você. Beleza? Então, agora eu acredito que a gente tá pronto pra ir especificamente no Docker Hub. Só pra que o vídeo do Docker Hub não fique grande, eu vou parar esse vídeo aqui e a gente continua só com o Docker Hub. Beleza? Vamos nessa.

---

← [Gerenciando e imagens com profundidade](../m05-explorando-imagens-docker/f402-m05-a02-gerenciando-e-imagens-com-profundidade.md) · [DockerHub, imagens confiáveis e SBOM](../m05-explorando-imagens-docker/f402-m05-a04-dockerhub-imagens-confiaveis-e-sbom.md) →
