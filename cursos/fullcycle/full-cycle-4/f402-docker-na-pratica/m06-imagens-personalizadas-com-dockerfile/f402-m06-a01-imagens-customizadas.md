---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Imagens personalizadas com Dockerfile"
aula: 1
titulo: "Imagens customizadas"
duracao: "02:55"
status: transcrita
conteudo_id: 14618
video_id: "870c5d2c-b6ed-444d-91c2-2077fe7e752a"
temas: []
---

# Imagens customizadas

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Imagens personalizadas com Dockerfile](f402-m06-imagens-personalizadas-com-dockerfile.md)

← [Resumo do capítulo](../m05-explorando-imagens-docker/f402-m05-a06-resumo-do-capitulo.md) · [Criando uma aplicação e imagem personalizada](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a02-criando-uma-aplicacao-e-imagem-personalizada.md) →

## Transcrição revisada pela plataforma

No vídeo anterior a gente aprendeu a trabalhar com imagens. A gente conseguiu baixar as imagens, entender como elas funcionam, versionamento e tudo mais, mas agora chegou a hora de criar as nossas próprias imagens. Muita gente pergunta: por que eu preciso criar minha imagem? Se você está trabalhando com containers e quer desenvolver utilizando containers, o container precisa ter tudo que é necessário para trabalhar. Assim, ao criar uma aplicação em Python, por exemplo, o container tem que ter o Python instalado; se for fazer algo com Go, tem que ter o Go instalado; e, se precisar de qualquer outro recurso, será necessário customizar a imagem para que a aplicação funcione adequadamente. Mesmo assim, a aplicação terá todo o código-fonte e também fará parte dessa imagem para funcionar.

Entendo o seguinte: toda vez que falamos em construção de imagens, podemos dividir o assunto em duas partes. Uma coisa são as imagens utilizadas para desenvolver. Normalmente, essas imagens são maiores porque, para desenvolver, é preciso dispor de mais ferramentas e recursos. Assim, ao desenvolver uma imagem, pode ser necessário ter o Vim instalado, o APT, o Curl, o Git, entre outras ferramentas que ajudam no desenvolvimento, principalmente quando se trabalha dentro do container utilizando bind mount para compartilhar os arquivos com a máquina.

Agora, quando falamos em produção, a coisa muda, pois o objetivo é reduzir o tamanho da imagem e não apenas economizar espaço em disco. Quanto menos componentes houver na imagem, mais segura ela se torna. Há diversas nuances no ambiente de produção, exigindo mais cuidado, pois qualquer falha pode causar uma catástrofe.

Neste capítulo, vamos abordar exatamente como criar imagens, customizá-las e utilizar os principais comandos. Abordaremos também os layers e o processo de build das imagens, além dos diferentes builders existentes. Muitas pessoas estão acostumadas com o comando docker build para criar imagens, mas há outra ferramenta que muda completamente o jogo, tornando o processo muito mais rápido, e há bastante conteúdo a ser explorado.

E por conta disso, vamos trabalhar de forma prática, escrevendo código para que as ideias comecem a fazer mais sentido e possamos alcançar o nível de raciocínio desejado. No próximo vídeo, iniciaremos a criação de uma aplicação, na qual trarei algumas nuances importantes para você.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente aprendeu a trabalhar com imagens, né? A gente conseguiu baixar as imagens, entender como é que elas funcionam, versionamento e tudo mais, mas agora chegou a hora de a gente criar as nossas próprias imagens. E muita gente pergunta, por que eu preciso criar minha imagem? Um, se você está trabalhando com containers e quer desenvolver, né, utilizando containers, a sua, o seu container precisa ter tudo que você, vamos dizer assim, precisa para trabalhar. Então, você vai criar uma aplicação em Python, o seu container tem que estar o Python instalado, se você for fazer alguma coisa com Go, tem que estar o Go instalado, se você precisa de qualquer outro tipo de recurso, você vai precisar customizar a sua imagem para que a sua aplicação funcione de qualquer forma.

**[00:46]** Mesmo assim, a sua aplicação vai ter todo o código-fonte e também terá que participar, fazer parte dessa imagem para funcionar. Então, entendo o seguinte, toda vez que a gente está falando em construção de imagens, eu separaria isso em duas partes. Uma coisa são imagens que você utiliza para desenvolver, normalmente essas imagens, elas são maiores por quê? Porque para desenvolver você precisa de mais ferramenta você precisa de ferramental, então você vai desenvolver uma imagem, você precisa ter, sei lá, o Vim instalado, você tem que ter APT você tem que ter o Curl, você tem que ter o Git, não interessa, você tem diversas ferramentas que vão te ajudar no desenvolvimento, principalmente quando você vai trabalhar dentro do container e normalmente utilizando aquele bind mount pra você compartilhar os arquivos do container com a sua máquina, tá?

**[01:35]** Agora, quando a gente vai falar em produção, a coisa muda de figura, porque você vai tentar reduzir o tamanho da imagem e não só por conta de espaço em disco, porque quanto menos coisa tiver na imagem, mais segura ela vai ficando, né? Então, assim, tem diversas nuances que quando você vai trabalhar em produção, você tem que ter mais cuidado, porque qualquer falha pode causar uma catástrofe aí, de forma geral, tá? Então, nesse capítulo aqui, a gente vai falar exatamente sobre como criar imagens, como customizar a imagem, os principais comandos, a gente vai falar sobre os layers, a gente vai fazer o build das imagens, você vai entender os builders que existem, tá? Muita gente tá acostumado com docker build e já cria imagem, mas a gente tem outro cara ali que muda completamente o jogo, é muito mais rápido, então tem bastante coisa que a gente vai fazer.

**[02:30]** E por conta disso, nós vamos fazer isso um pouco mais na prática, tendo que escrever um pouco de código pra que as coisas comecem a fazer um pouco mais sentido pra gente gerar toda essa... esse nível de raciocínio que eu tô querendo trazer, beleza? Então, próximo vídeo gerar todo esse nível de raciocínio que eu estou querendo trazer. Beleza? Então, próximo vídeo, bora lá começar a criar uma aplicação e aí nessa aplicação eu vou começar a trazer algumas nuances para você. Vamos nessa!

---

← [Resumo do capítulo](../m05-explorando-imagens-docker/f402-m05-a06-resumo-do-capitulo.md) · [Criando uma aplicação e imagem personalizada](../m06-imagens-personalizadas-com-dockerfile/f402-m06-a02-criando-uma-aplicacao-e-imagem-personalizada.md) →
