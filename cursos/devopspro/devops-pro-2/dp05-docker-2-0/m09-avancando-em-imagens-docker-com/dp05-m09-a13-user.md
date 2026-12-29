---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Avançando em imagens Docker com Dockerfile"
aula: 13
titulo: "USER"
duracao: "08:00"
status: transcrita
conteudo_id: 496
video_id: "ca2a8965-60e0-412c-abe1-a3c0a5e17d57"
temas: []
---

# USER

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Avançando em imagens Docker com Dockerfile](dp05-m09-avancando-em-imagens-docker-com.md)

← [EXPOSE](../m09-avancando-em-imagens-docker-com/dp05-m09-a12-expose.md) · [ENTRYPOINT VS CMD](../m09-avancando-em-imagens-docker-com/dp05-m09-a14-entrypoint-vs-cmd.md) →

## Transcrição

**[00:00]** Agora a gente vai falar aqui sobre um recurso, um comando no Dockerfile que é muito importante e também é muito ignorado pela maioria dos profissionais que é o user. O que acontece? Se eu pegar aqui a imagem do Ubuntu Core, deixa eu pegar aqui e voltar para o Core aqui. E vamos construir aqui a imagem de novo mas se eu executar esse cara se a gente executar aqui o ubuntu cão essa imagem aqui que eu estou utilizando é você vai ver que ela tá ali como padrão usuário root se eu executar aqui em modo interativo você vai ver que eu vou entrar dentro do container utilizando ali o usuário root né você já deve ter até percebido isso conforme a gente foi executando aqui ó eu tô com o usuário root e o que acontece cara se você saca um pouco mais aí de Linux você sabe que o usuário root ele é o super usuário é o The Chosen One é o usuário com maior poderes dentro do Linux e não é uma boa prática você trabalhar com o sistema operacional Linux você executar suas aplicações utilizando ali o root e eu vou te contar uma parada vou até mudar aqui a câmera a mesma coisa serve para containers porque se alguém invadir ali o seu container sim isso pode acontecer vai ter ali o privilégio de root dentro desse container e pode fazer ali um certo estrago então é uma boa prática você utilizar outro tipo de usuário você criar um usuário para executar os processos no

**[01:47]** container como eu disse por padrão não é feito e muita gente ignora esse ponto então agora eu vou te mostrar como utilizar o user para usar um usuário específico aqui para que você não cometa esse erro e se diferencia aí no mercado como profissional que sabe trabalhar corretamente com containers então eu vou vir aqui vou dar um exit e no caso aqui eu saí do terminal mas não tem problema eu abro aqui o terminal de novo eu vou precisar dele daqui a pouquinho certo mas na verdade eu vou voltar aqui para o meu dockerfile e aqui eu vou fazer o seguinte eu vou primeiro adicionar aqui junto com o user que no caso é esse carinha aqui que eu vou especificar o usuário mas antes eu tenho que fazer o seguinte eu tenho que executar aqui o comando de criação do usuário então junto com o user onde eu especifico qual usuário vou utilizar também tem que criar um usuário então junto aqui com o user eu vou colocar aqui o user add fabrício veronese fabrício veronese certo pra criar o usuário e também já para utilizar esse usuário aqui no meu container quando eu executar aqui o container baseado nessa imagem.

**[03:13]** Então, eu já venho aqui, vou fazer a construção e vamos ver o que vai acontecer. Beleza? Ele adicionou, executou aqui o user edge e você percebe aqui o seguinte, novamente o user, ele não faz alteração no file system da imagem, não adiciona cam, se eu abrir aqui e verificar aqui os metadados, ele coloca config user Fabrício Veronese, para utilizar o usuário Fabrício Veronese.

**[03:59]** Então agora, se eu executar aqui um container com essa imagem, agora eu estou utilizando o Fabrício Veronese. Só é importante você tomar cuidado com o seguinte, a ordem aqui vai fazer diferença. Porque, vamos dizer o seguinte, aqui no caso eu estou fazendo a instalação do kernel. Estou executando aqui o apt-update, o apt-install, todo o processo de instalação ali, adicionando pacotes na minha imagem. Se eu pegar esse cara e botar ele aqui na frente, o que vai acontecer? Quando eu for executar esse comando, eu vou estar com o Fabrício Veronese. E aí, o que acontece? Eu não vou ter permissão para fazer a instalação aqui. Quer ver? Deixa eu executar aqui o build.

**[04:52]** Ele vai executar aqui o build e não tem permissão. Por quê? Porque eu não tenho privilégio para fazer isso. Então, o interessante é que você coloque aqui o user só no finalzinho aqui do seu dockerfile para ser uma das últimas instruções que você vai colocar que aí você consegue fazer toda a rotina de instalação criação de pacote por aí vai e aí você no final você fala olha muda para o usuário Fabrício Beronez agora para criar o usuário você pode fazer até antes você pode vir aqui ó colocar aqui dessa forma até porque você pode adicionar aqui também na fazendo o copy a copia de arquivos já com o owner Fabrício Veronese você pode fazer aqui ó botando aqui ó Fabrício Veronese, aqui no caso, Fabrício Veronese também, o grupo, botando aqui o chmod, colocando aqui, sei lá, botar 777 mesmo, e aí a gente copia aqui, deixa eu ver, o arquivo, do arquivo, vou botar aqui ponto arquivo, barra teste.txt para o diretório corrente, dessa forma.

**[06:13]** Então, quando eu faço dessa forma aqui, eu estou criando o usuário, fazendo a cópia, já botando o owner do arquivo, o meu usuário, o usuário que eu vou utilizar e aí só faço a troca do usuário no momento aqui que eu vou realmente finalizar a construção da imagem e aí eu consigo utilizar ali o meu usuário para criar arquivos para dar permissionamento e aí só no final eu só na execução ali do container no final eu vou vou fazer a troca do usuário. Aí eu consigo instalar, pacote, consigo fazer tudo. Então, o user-add, você pode colocar no início para te ajudar aqui na manipulação dos arquivos. Então, aqui, container-run, beleza.

**[07:01]** Fabrício Verones, se eu der um ls tá aqui, ó, o arquivo teste inclusive, putz, eu não botei o orkdir, deixa eu colocar aqui, né vamos fazer direitinho botar aqui um barra app né, aí deixa eu sair aqui pra ver tudo direitinho vamos lá vai construir aqui, beleza dou um run, aqui, ó teste dxt, eu vi aqui a ids-l, tá lá ó o meu arquivo, teste com o Aune, certinho com as permissões corretas então, isso aqui é muito importante quando a gente fala em criar imagens da maneira correta, de maneira eficiente, pra que você faça a solução de forma segura também.

**[07:48]** Pode ser que alguns casos aqui no curso, conforme a gente vai fazendo os exemplos, eu não coloque aqui o user, mas uma imagem de produção é muito importante você colocar, beleza?

---

← [EXPOSE](../m09-avancando-em-imagens-docker-com/dp05-m09-a12-expose.md) · [ENTRYPOINT VS CMD](../m09-avancando-em-imagens-docker-com/dp05-m09-a14-entrypoint-vs-cmd.md) →
