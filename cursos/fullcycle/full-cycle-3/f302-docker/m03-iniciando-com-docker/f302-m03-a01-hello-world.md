---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Iniciando com Docker"
aula: 1
titulo: "Hello World"
duracao: "08:42"
status: transcrita
conteudo_id: 6698
video_id: "02f10ee2-9ee7-4723-abb6-9c6aee5b5643"
temas: []
---

# Hello World

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Iniciando com Docker](f302-m03-iniciando-com-docker.md)

← [Repositório](../m02-codigo-fonte/f302-m02-a01-repositorio.md) · [Executando Ubuntu](../m03-iniciando-com-docker/f302-m03-a02-executando-ubuntu.md) →

## Transcrição

**[00:00]** Bom pessoal agora chegou a hora da gente colocar a mão na massa e entender os primeiros comandos básicos aqui quando a gente está utilizando o docker, beleza? Os comandos que a gente vai ver agora basicamente é como se quando você estivesse aprendendo a usar o terminal a gente tinha que aprender a criar diretório, listar arquivos e coisas desse tipo. Então vamos lá entender alguns comandos básicos pra você começar a sua jornada. Vamos lá pessoal, a parada é o seguinte primeiramente o primeiro comando que você vai aprender aqui é o docker pass esse comando é muito importante porque ele vai te mostrar sempre quais são os containers que estão rodando na sua máquina, ou seja, quais são os containers que estão ativos ali funcionando com os processos.

**[00:55]** Como você já deve ter imaginado e visto aqui a gente não tem nada rodando nesse momento. E agora o que eu vou fazer é rodar o nosso primeiro container a gente vai botar o nosso primeiro container para rodar então aproveite para esse momento emocionante. Então vamos lá, a gente vai colocar aqui docker run hello world, legal? E quando eu digitar aqui docker run hello world você vai falar, nossa que hello world é esse? Que parada é essa? E quais são esses comandos que estão rolando aqui pra mim? Nossa Wesley, agora não entendi nada, então vamos lá devagar que eu quero que você entenda alguns aspectos do que acabou de acontecer. Quando eu digitei aqui docker run hello world, a primeira mensagem que apareceu aqui foi que ele não conseguiu encontrar essa imagem aqui, hello world dois pontos latest. Latest significa a última versão. Toda vez que você der um docker run e colocar o nome de uma imagem, esse hello world acredite, é o nome de uma imagem. E você não colocar dois pontos alguma coisa ele vai partir do princípio que você está trabalhando com dois pontos latest. Então essa é a primeira dica que eu quero colocar aqui pra você.

**[02:14]** A segundo ponto aqui é que ele acabou de me falar que ele não pôde encontrar localmente essa imagem aqui. Então o que ele teve que fazer? Provavelmente fazer o download dessa imagem. Então você vai perceber aqui que ele está colocando aqui o pooling from library hello world, ou seja, quando a gente dá um pool, basicamente ele está baixando a imagem do container registry para a nossa máquina. E agora ele deu aqui, pool complete e ele mostrou aqui o código xa256 mostrando aqui basicamente esse hash comprovando a integridade dessa imagem, mostrando qual que é o hash dessa imagem aqui, é o digest normalmente como a gente chama. E agora aqui a gente tem um status falando que a gente acabou de baixar uma nova imagem chamada hello world aqui para a nossa máquina. A partir de aqui, isso aqui é o conteúdo que a imagem hello world colocou na tela pra gente. Então aqui ele falou, ele deu um seja bem-vindo aqui pra gente etc e ele escreveu algumas coisinhas aqui, ele inclusive falou aqui pra gente tentar rodar aqui algo mais ambicioso como se fosse um container do ubuntu. A gente já vai fazer isso inclusive e também pra gente compartilhar imagens e automatizar workflows utilizando aqui o docker hub. A gente vai falar disso daqui a pouco, mas o grande ponto que eu

**[03:55]** quero que você entenda é que quando a gente baixou essa imagem, ele imprimiu isso na tela. Esse galera foi o processo executado pela imagem hello world. Então isso significa que se eu der agora um docker ps, você vai perceber que eu não tenho nenhum container rodando, mesmo eu dando um run. O que a gente tem que entender é que toda vez que a gente dá um docker run e roda uma imagem, a imagem vai ser baixada e nessa imagem tem uma configuração ali chamada de entry point ou command. Depois a gente vai entender a diferença dos dois, mas o grande ponto é que nesse entry point ele vai chamar um executável, ele vai chamar algum arquivo que vai ser executado e vai executar o processo aqui pra gente. Pode ser um shell script, pode ser um arquivo binário ou qualquer coisa desse tipo. Nesse caso, esse nosso arquivo aqui de entry point, que a gente pode chamar desse hello world, imprimiu isso na tela e depois simplesmente morreu. Por isso que a gente não consegue ver esse container rodando aqui, porque o container não está mais rodando. Esse container no final das contas, o que ele está fazendo? Ele executou, ele subiu, exibiu a mensagem e morreu. Por que ele morreu? Porque aquele entry point, porque aquele arquivinho executável ou o arquivo que for aqui, dessa imagem hello world, só fazia isso.

**[05:30]** Ele executava e não segura o processo. O processo dele sobe e morre. E como o container é um processo, a gente precisa que aquele entry point fique rodando ali pra gente. Caso contrário, o processo morre e acontece o que acabou de acontecer. Wesley, mas o que aconteceu nesse momento agora? Agora que isso rodou, subiu e desceu, aonde foi parar esse meu container hello world? O que acontece é o seguinte, se eu digitar aqui docker ps, como acabei de falar, não tem nada aqui porque aqui só mostra os containers ativos, mas se eu colocar aqui "-a", ele vai mostrar todos os containers ativos e também todos os containers que no final das contas já executaram, mas eles morreram em algum momento. Então olha só que interessante, deixa eu diminuir aqui pra ficar um pouco melhor pra você conseguir enxergar.

**[06:32]** Vou rodar de novo o comando, olha só que interessante, aqui ele está mostrando o id do container, então o id do container aqui é o hash, aqui é a imagem que esse container utilizou para subir, aqui é o comando que foi executado, lembra que eu falei pra você que a gente tem um comando ou um entry point? Esse container internamente rodou esse comando, então provavelmente esse hello aqui era um arquivo executado, um binário que executou e exibiu aquelas mensagens na tela. Aqui a data de criação basicamente, quando que esse container foi criado, foi criado a cinco minutos e o status dele atualmente, falou aqui que ele saiu, o que significa que ele saiu? Que ele executou esse comando e depois desse comando rodado esse comando saiu, ou seja, ele não segurou o processo no container rodando e depois ele só subiu, saiu e executou esse comando. Quais são as portas que esse container utilizou? A gente vai falar sobre isso um pouquinho mais tarde e o nome desse container, que é um nome bizarro aqui, a parada é a seguinte, toda vez que você dá um docker run e não coloca o nome do container, ele vai gerar um nome bizarrão aqui pra você e foi isso que acabou de acontecer, legal? Então isso aqui é o nosso principal ponto nesse momento que você tem que se ligar, legal? Você deu o docker run, executou, deu o docker ps, não tinha nada, deu o docker ps menos a e agora você conseguiu ver a

**[08:17]** primeira mensagem. Então esse é o nosso hello world com o docker e eu espero que essa tenha sido um vídeo de introdução e você nunca mais vai esquecer, vai ser seu hello world, então vamos que vamos, porque a gente tem muita coisa pra ver mais pra frente.

---

← [Repositório](../m02-codigo-fonte/f302-m02-a01-repositorio.md) · [Executando Ubuntu](../m03-iniciando-com-docker/f302-m03-a02-executando-ubuntu.md) →
