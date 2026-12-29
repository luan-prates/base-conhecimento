---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 14
titulo: "ENTRYPOINT VS CMD"
duracao: "13:26"
status: transcrita
conteudo_id: 497
video_id: "ec4154f5-cfac-4ac7-8864-214481f1dbab"
temas: []
---

# ENTRYPOINT VS CMD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [USER](../m09-avancando-em-imagens-docker-com/dp05-m09-a13-user.md) · [Principais comandos com imagem](../m09-avancando-em-imagens-docker-com/dp05-m09-a15-principais-comandos-com-imagem.md) →

## Conteúdo

Arquivo entrypoint.sh

[https://drive.google.com/drive/folders/1_G53_uxm__-Ro3WJM8yDieBBu33ivL5I?usp=drive_link](https://drive.google.com/drive/folders/1_G53_uxm__-Ro3WJM8yDieBBu33ivL5I?usp=drive_link)

Documentação da Docker:

 [https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact](https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact)

## Transcrição

**[00:00]** Agora está na hora de a gente falar sobre duas instruções muito importantes na hora de construir uma imagem, na hora de trabalhar aqui com o Docker, que é o Entry Point e o CMD. Como esses dois trabalham muito em conjunto, eu resolvi colocar no mesmo vídeo para ficar mais claro o entendimento. O objetivo aqui da construção da imagem de container, da imagem Docker, é você criar as camadas de file system com tudo necessário para executar o processo no container mas cara se você vai trabalhar com um processo você vai iniciar um processo você tem um comando de inicialização na você tem que executar uma instrução que inicie o que você quer para iniciar sua apl, iniciar o banco de dados, o Nginx, enfim, tem que ter uma inicialização.

**[00:46]** E o Entry Point, o CMD, vai servir justamente para isso. O Entry Point, ele executa o comando de inicialização do container. Ele não vai criar aí uma camada de file system a mais na sua imagem, ele vai entrar como metadado, assim como o label, o expose, o CMD também, como metadado, assim como o label, o expose, o cmd também, e ele vai ser executado só no momento em que você inicializar o container. O cmd também. Mas qual é a diferença entre os dois? O entry point, normalmente, ele tem um comando utilizado para inicializar o container que você não vai sobrescrever. Fabrício, o que que é esse lance de sobre escrever? Quando eu executo aqui o comando docker container run dessa forma aqui, menos it utilizando o Ubuntu e coloca aqui o barra bin barra bash, o que que eu tô fazendo aqui eu tô inicializando container lógico em modo interativo aqui com o Ubuntu mas esse barra bin barra bash é o cmd é um comando de inicialização do meu container eu tô dizendo aqui ó eu tô dizendo aqui na inicialização para ele sobre escrever o cmd inicializando aqui o bash pra mim como eu tô trabalhando aqui com o ip ele vai habilitar o terminal mas eu poderia fazer o seguinte poderia colocar aqui e simplesmente fazer isso aqui pra mim tirar o barra bim barra bash e colocar aqui um eco sei sei lá, Fabrício.

**[02:27]** Se eu executar dessa forma, o que ele vai fazer? Ele vai simplesmente executar no terminal Fabrício, que eu botei aqui a instrução para ele executar quando inicializar o container, simplesmente eco Fabrício. E é isso que eu vou fazer aqui. Eu vou especificar na minha imagem qual vai ser o comando de inicialização e eu posso utilizar o entry point e o cmd para isso então o entry point você vai utilizar normalmente para o comando de inicialização que não vai ser sobrescrito e o cmd você tem a possibilidade de sobrescrever e inclusive combinar com o entry point para otimizar a inicialização. A gente vai fazer isso daqui a pouquinho, mas, primeiro, deixa eu mostrar para você um exemplo só com o Entry Point.

**[03:13]** Eu vou pegar aqui, vou tirar esse cara. Ah, deixa eu colocar aqui só o apt-update e aqui o install também certo dessa forma e aí eu vou colocar aqui ó entry point e esse cara ele vai utilizar um array aqui para você colocar os comandos e os parâmetros certo então eu vou colocar aqui por exemplo eco e aí eu o hello world dessa forma aqui beleza? e aí o que vai acontecer? eu vou criar aqui a minha imagem, vou fazer aqui o build da imagem e aqui ó ele vai executar aqui o update, o install do curl e você vai perceber que aqui ó, eu não tenho o entry point especificado aqui, porque novamente ele não entra como uma layer de file system, ele é um metadado que eu coloco na minha imagem. Se eu vir aqui ó, docker inspect ubuntu curl, colocar aqui, cadê? Vamos lá, cadê a inicialização?

**[04:30]** Aqui, o entry point ele mostra para mim, echo reload, ele fica aqui, você vê que o cmd ele também entra aqui, tanto quem está aqui como o nulo, não botei nada e se eu executar aqui agora é a doc container run ubuntu curl ele vai lá imprimir pra mim hello world é muito parecido inclusive com o primeiro a primeira imagem que a gente utilizou lá hello world vai executar aqui e vai imprimir a informação na tela então o entry point ele é utilizado para fazer a inicialização o cmd você pode colocar aqui e utilizar em conjunto combinado com o entry point.

**[05:29]** E aí, o que ele vai fazer? Ele vai executar aqui o meu comando echo, passando aqui também o parâmetro do cmd. Então, se eu ver aqui, executar aqui o build, beleza? É rapidinho, que ele não entra no file system, ele é um metadado, né, que vai estar aqui na minha imagem, se eu botar aqui, cadê, cmd, tá aqui, ó, e aí vamos executar aqui novamente o meu container. Bota aqui, ó lá, ele bota hello world combinado com o entry point, então ele executa o entry point junto com o cmd e aqui no caso eu posso sobrescrever o cmd colocando aqui, sei lá, no final, teste olha lá, ele vai sobrescrever o que está especificado ali na minha imagem dá pra fazer isso com o entry point? dá você consegue fazer isso também com o entry point passando aqui ó entry point botando aqui ó eco test aí ele vai fazer ali a criação opa vou tá aqui ele botou como se fosse a imagem vou tá aqui ó eco o bumbum e aí eu boto aqui teste executo a ele vai utilizar aqui o eco combinado com cmd e imprimir aqui o teste deixou limpar aqui porque ficou ruim de enxergar tá aqui ó eu sobrescrevi o entry point eu tirei o hello world botei simplesmente aqui o echo e sobrescrevi também o cmd aqui

**[07:14]** colocando o teste executo ele vai lá e faz a inicialização ele executa aqui a instrução no meu container dessa forma mas o entry point não é comum você fazer essa sobre escrita certo você vai utilizar isso mais no cmd normalmente o entry point vai ter o comando de inicialização ali que pode receber parâmetros do cmd ou não e ele não vai ser sobre escrito na hora de executar ali o container e o legal é que eu posso fazer aqui o uso combinado desses dois na como assim Fabrício eu posso fazer o seguinte eu posso ver aqui ó eu vou criar aqui um Shell script deixa eu pegar aqui e colocar aqui um Shell aqui de entry point inclusive é muito comum você ver em algumas imagens é um arquivo de shell script chamado entry point mesmo para ter ali os comandos de inicialização do container pode ser que um container ali tenha alguma complexidade na hora de executar a inicialização, tenha algumas decisões para fazer dependendo do parâmetro, variável de ambiente.

**[08:30]** É uma boa prática também utilizar o entrypoint.sh dentro da imagem, caso sua inicialização tenha alguma complexidade de etapas. Então, isso aqui que eu vou fazer é muito comum ter também. quantidade de etapas então isso aqui que eu vou fazer é muito comum ter também então eu vou colocar aqui o meu shell script botar aqui ó barra bin barra bash faltou aqui uma exclamação e eu vou fazer o seguinte eu vou colocar aqui eu vou pegar aqui o arquivo que eu tenho já aqui certo para ficar mais fácil e aqui o que que eu tô fazendo nessa inicialização aqui eu coloquei aqui um if verificando se eu tenho algum parâmetro aqui no meu que foi passado aqui no meu shell script e caso não tenha ele mostra iniciando o container sem parâmetro e caso tenha iniciando container com parâmetro $1 aí eu imprimo aqui o parâmetro aqui no console então o que eu vou fazer aqui eu vou copiar esse arquivo para cá vou fazer aqui um copy pegando aqui o entry point deixa eu pegar aqui né botar direitinho copiar e colar aqui dessa forma e aqui ah outro ponto muito importante eu vou colocar o ch-own como root, beleza? Vou deixar aqui e eu vou colocar também o ch-moj para

**[10:11]** poder executar, deixando aqui para que eu consiga executar aqui o meu shell script beleza deixa eu colocar aqui também um workdir dessa forma e aqui eu vou botar para ele copiar para o diretório então o que que eu fiz aqui esse cara eu posso tirar eu posso tirar aqui o update e o install o que que eu fiz aqui eu criei um workdir barra app, fiz a cópia aqui do meu shell e aqui no entry point eu vou simplesmente chamar aqui o meu arquivo entry point.sh. Dessa forma aqui, certo? E aqui o cmd, por enquanto, eu vou tirar esse cara.

**[11:01]** Beleza? E aí vamos fazer aqui a construção da imagem e ver como esse carinha vai funcionar aqui vamos lá build beleza fez aqui a construção fez aqui a cópia pra mim e agora que eu vou fazer aqui eu vou executar o meu container vou executar aqui run ubuntu curl e vou executar ele inicializou o container sem parâmetro. Ele executou aqui o meu entry point, que é o meu arquivo shell script, utilizando aqui, iniciando o container sem parâmetro. E aqui, eu posso fazer o seguinte, posso vir aqui sobrescrever o meu cmd, colocar, ó, teste aí, ó, iniciando o container com o parâmetro teste.

**[11:52]** E agora, eu posso também colocar aqui no meu dockerfile um cmd colocando aqui, sei lá, xpto. Então, aqui eu coloquei o entry point, coloquei o cmd passando o parâmetro aqui para o meu entry point e aqui eu vou executar aqui a construção da minha imagem e aqui no caso eu executo iniciando o container com o parâmetro xpto ou eu posso botar aqui teste também e ele vai XPTO ou eu posso botar aqui teste também ele vai inicializar eu posso também colocar simplesmente só o cmd certo sem aqui o entry point existe esse caso também e aí a inicialização do seu container ela é mais flexível Não tem certo e não tem errado na hora de utilizar o entry point e o cmd. Tem o que vai atender a sua necessidade. Eu vou fazer o seguinte, eu vou colocar aí junto nessa aula aqui embaixo o script aqui, o entry point, para você utilizar aí junto na aula e vou colocar também uma documentação complementar da doc explicando tem uma tabelinha irada explicando mais detalhes para você ver melhor como é a inicialização mas cara ficou bem claro aqui o uso do entry point e o cmd então cara faz o teste combina esses dois para você entender exatamente a função de cada um deles

---

← [USER](../m09-avancando-em-imagens-docker-com/dp05-m09-a13-user.md) · [Principais comandos com imagem](../m09-avancando-em-imagens-docker-com/dp05-m09-a15-principais-comandos-com-imagem.md) →
