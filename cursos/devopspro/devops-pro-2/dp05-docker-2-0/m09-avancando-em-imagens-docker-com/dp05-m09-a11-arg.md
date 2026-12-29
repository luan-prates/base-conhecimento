---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 11
titulo: "ARG"
duracao: "05:13"
status: transcrita
conteudo_id: 494
video_id: "8177ac50-33cc-41f0-b829-9f0ebd2f826a"
temas: []
---

# ARG

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [VOLUME](../m09-avancando-em-imagens-docker-com/dp05-m09-a10-volume.md) · [EXPOSE](../m09-avancando-em-imagens-docker-com/dp05-m09-a12-expose.md) →

## Transcrição

**[00:00]** O arg eu vou utilizar para adicionar parâmetros na construção da minha imagem no meu dockerfile. Por exemplo, deixa eu abrir aqui o meu vs code. E agora eu vou fazer o seguinte aqui na construção. Eu vou tirar aqui esse volume. Eu vou inserir aqui um run. E colocar aqui, eco. E vou adicionar aqui um texto XPT dessa forma e vou criar aqui um arquivo.txt certo só para adicionar um arquivo dentro lá do meu da minha imagem para ter isso lá no container mas vamos supor que cara eu quero colocar um texto dinâmico aqui Eu quero ter a possibilidade de adicionar qualquer texto aqui na construção da imagem E aí o que eu posso fazer aqui?

**[00:52]** Eu crio um argumento, certo? Dessa forma aqui, eu adiciono um arg E aqui eu vou colocar o nome do arg de var underscore texto e eu novamente igualzinho eu fiz lá com o env eu posso colocar um valor padrão e aí eu coloco aqui sei lá posso colocar texto xpto também certo dessa forma aqui e aí eu ao invés de utilizar o texto XPTO, string, direto no Echo, eu posso colocar o meu parâmetro, o meu argumento. Dessa forma, colocando o dólar na frente. E aí, eu consigo parametrizar na hora de construir a minha imagem.

**[01:40]** Aqui, no caso, eu estou utilizando para impir aqui um texto e colocar dentro de um arquivo. Mas você pode colocar para parametrizar imagem, você pode colocar variáveis que muitas vezes são necessárias ali para configurar uma imagem. Aí vai da sua necessidade. Então agora, o que eu vou fazer? Eu vou vir aqui e vou executar o comando de construção deixa eu pegar aqui o comando docker build se eu executar dessa forma aqui ó criar a imagem dessa forma e entrar aqui com o docker container run tirando aqui o env, claro né, tirando aqui o env e executar esse cara.

**[02:27]** Se eu der um ls, tá lá, o arquivo.txt, putz, até botei no diretório raiz aqui, pô, vamos mudar esse cara, né, putz, não vamos fazer isso aqui. Deixa eu criar um workdir aqui, workdir, botar aqui um barra app, dessa forma e aí a gente constrói aqui novamente, né, faz o certo faz o certo pra dar certo né, beleza aí agora, ó, se eu der um rs beleza, ó, tô no diretório aqui barra app, arquivo.txt se eu der um cat aqui arquivo texto xpto legal, então, putz, já consegui colocar o argumento certinho no Dockerfile. Mas, putz, o objetivo do argumento é fazer eu parametrizar ali, poder mudar essas variáveis.

**[03:14]** Então, junto no processo de build, aqui no Docker build, eu posso inserir também aqui um build arg certo para adicionar esse argumento que eu posso alterar aqui no caso o var texto então eu venho aqui coloco o var texto e coloca aqui o valor que eu quero posso colocar aqui por exemplo vou botar aqui Fabrício mesmo né só para só para ver aqui como é que fica executa a construção ele vai fazer de novo o processo ó, você vê que aqui, ó, ele até mostra ó, eco Fabrício né? Ele já muda aqui direto e aí, um ponto muito importante se eu mudo o argumento, eu também não vou utilizar a camada de cache, então, novamente cara, se você vai mudar esse parâmetro aqui se você tem a possibilada de cache então novamente cara se você vai mudar esse parâmetro aqui se você tem a possibilidade de mudar os valores tenta colocar ele mais aqui no final para você aproveitar o máximo de camada de cache possível certo e aí beleza executo deixa eu rodar aqui de novo container run beleza é um ls tá lá o arquivo e aqui vamos ver o conteúdo tá lá Fabrício então o arg vai se tornar possível você parametrizar valores na hora de construir a imagem novamente você pode utilizar para qualquer coisa aqui dentro da sua imagem só não recomendo que você utilize aqui pra determinar para especificar envi porque aí você pode passar direto a variável de ambiente então por exemplo é fazer isso aqui ó envi

**[04:55]** sei lá envi test vai colocar aqui um argumento acaba não fazendo muito sentido porque você pode mudar isso no container e tal. Eu não vejo muita necessidade, mas você pode utilizar para outros cenários.

---

← [VOLUME](../m09-avancando-em-imagens-docker-com/dp05-m09-a10-volume.md) · [EXPOSE](../m09-avancando-em-imagens-docker-com/dp05-m09-a12-expose.md) →
