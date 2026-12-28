---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Otimização de imagens docker"
aula: 7
titulo: "Debugging de imagens com container"
duracao: "10:15"
status: transcrita
conteudo_id: 16637
video_id: "9b700b44-7eed-4e86-8452-5818dc250b01"
temas: []
---

# Debugging de imagens com container

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Otimização de imagens docker](f405-m05-otimizacao-de-imagens-docker.md)

← [Debugging com progress plain](../m05-otimizacao-de-imagens-docker/f405-m05-a06-debugging-com-progress-plain.md) · [Análise das camadas da imagem](../m05-otimizacao-de-imagens-docker/f405-m05-a08-analise-das-camadas-da-imagem.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar de debug de imagens usando containers Obviamente a imagem nada mais é do que um monte de arquivos Ela não roda nada, ela não é um programa Então se eu quero analisar a imagem final fora do inspect, eu vou ter que rodá-la, ou seja, vou ter que criar um container, então obviamente depois de fazer um build aqui da nossa imagem, não precisa colocar até o play nesse caso, vou fazer novamente aqui só porque eu não sei as modificações que eu tinha feito antes nós podemos fazer aquele run que estava sendo executado antes run-it --rm apenas para não ficar criando lixo de container quando o comando morrer ele exclui o container mais o sh os sh que você tem é fish não é muito comum imagem de produção é mais comum o shell ou bash no caso essa imagem só tem o shell e obviamente aqui eu consigo fazer o ls Ah, eu quero entrar na NodeMods, avaliar qualquer coisa, executar comandos, enfim... Aqui nós poderíamos avaliar lixos que possam estar dentro da imagem, conteúdos fazendo cat...

**[01:15]** Uma coisa também que poderia ser feita na aula anterior, se eu quisesse avaliar alguma coisa já no process de build, poderia fazer um catch aqui Também usando docker-compose nós podemos fazer um debug ou análise do que for necessário sem fazer o up-d O docker-compose tem o run dele inclusive nós podemos fazer aqui um "-rm", para que ele não fique gerando lixo aí você coloca exatamente o nome do serviço aqui como server e aí posso passar aqui o sh no caso aqui eu vou ter que mudar para dockerfile-prod, porque ele não identificou Pronto, é o mesmo resultado. Obviamente se eu tiver que subir todo o ambiente que eu quero verificar alguma coisa, aí eu posso fazer o docker exec server.sh no caso. Seriam as formas da gente criar esse container.

**[02:28]** Quando nós rodamos um docker run ou um docker compose run, com qualquer comando que seja, nós temos que ficar ligados exatamente com qual é o usuário corrente. Vou colocar aqui o who.ni, que vai mostrar como o usuário Node, com o catch, barra, etc, pswd, vai mostrar todos os usuários disponíveis, com algumas informações. Nós vemos aqui que o usuário Node é o 1000, como nós já tínhamos visto em outras aulas, rodando alguns outros comandos, pressionando a imagem e tudo mais. mas com esse usuário meu que até mesmo o usuário da minha máquina aqui também é o meu isso no ambiente Linux eu não consigo chegar aqui fazer um sudo apt-get install Ou melhor, sem o sudo eu não consigo fazer a instalação de um curr, ele vai colocar um permission denial, tem que ser um root. Então na hora de fazer um docker run apenas, se você fizer isso aqui você não vai conseguir instalar nada, provavelmente você vai querer instalar ferramentas como curr, wget, git, as vezes pra poder puxar alguma coisa, ferramentas como vim, eu acho que nem vim tem aqui nessa imagem, vim nem tem.

**[03:51]** Então, como que eu faria? Porque se eu fizer aqui, no caso, um apk add vim, não vai funcionar. Com o docker run eu posso passar a opção menos o root, mas eu gosto de passar junto que também funciona. Então, agora eu sou o root. E aí nós podemos fazer um apk update, obviamente para poder pegar os pacotes atualizados e apk add cur. Aí ele vai instalar aqui o curry e agora eu posso usar essa ferramenta, poder instalar o git ou qualquer outra coisa que seja. Então, essa opção aqui é muito importante pra essa situação de debug, porque nós queremos instalar, ter permissões pra poder mexer nesse ambiente que está acontecendo. Da mesma forma, serve se eu estiver fazendo aqui um docker compose run Aí eu passo aqui server, mas aí eu passo a opção e aqui o sh Aí, eu tenho aqui o root também. Da mesma forma, se eu estiver rodando antes, rodei antes os containers e tudo mais, eu faço um exec menos o root e aí o shbash ou qualquer coisa que seja. Então, essas aqui são as manhas para que a gente possa fazer o debug. Aí você vai usar as ferramentas conforme o seu conhecimento, a sua experiência. É bom que você vá adquirindo experiência se você não tem com o ambiente UNIX.

**[05:27]** com comandos como grep xargs, enfim, coisas de Linux que eu não vou focar exatamente aqui para que você possa filtrar saídas, gerar novas instruções dinâmicas baseado em algum contexto para poder avaliar qualquer coisa assim. Obviamente tem IA hoje para poder ajudar, mas seria dessa forma, sempre com o root para que você possa ter um acesso mais amplo. A questão é que muitas vezes a sua imagem não tem nem as vezes o usuário root. Pode ter restrições assim. Aí fica complicado fazer esse debug, você teria que gerar uma imagem nova baseado nessa que você tem para poder instalar essas ferramentas e aí sim subir tudo fazer um novo build para poder fazer debugs enfim seria mais ou menos essa pegada é essa questão de usar o container como o debug da imagem em si e até do próprio container também. Mas eu quero chamar a atenção justamente para a linha que vai ter o comando que vai deixar o container de pé ou que vai executar algo no container. O docker init acabou criando o command e é uma recomendação você deixar o command ao invés do entry point, tá? Temos a briga.

**[07:09]** Por que? Se você estiver rodando com o Docker Compose, aí você pode fazer o exec, por exemplo, server.sh Beleza, você pode rodar qualquer coisa aqui, na verdade. Mas se você fizer um docker-compose run ou um docker run e colocar o comando para poder ser executado, você está levantando um container do zero para poder executar exatamente este comando aqui. Se estiver com cmd, com comand, então o que você colocar ali sobrescreve essa parte. Então você pode colocar sh, bash, qualquer coisa que seja, até outro comando. Agora, se você coloca aqui entry point, muda. Vamos fazer aqui um teste.

**[08:09]** Vamos fazer o build novamente do arquivo. E agora o run. Olha só, ele vai dar um erro agora de Node.js, por quê? Aquele sh acaba sendo acrescentado aqui, o entry point fixa o comando. Você pode ver algumas outras imagens como Endinx, MySQL, Postgres, essas imagens que vão ter alguma ferramenta que vão executar, eles vão utilizar a combinação do cmd mais entry point. Mas eles fazem isso justamente por aqui, porque o entry point garante que vai ser executado independente do que você passa no command. Então, ele especifica lá um script.sh para poder fazer uma preparação, uma pré-preparação.

**[09:10]** E aí, isso é juntado, eu não vou mostrar exatamente isso nessa aula, no command ali você tem, por exemplo, o nginx, eu não lembro exatamente agora o comando para poder levantar totalmente de forma bacana o nginx, mas tem aqui o nginx. Mas tem esse script aqui. O que vai acontecer é que esse comando vai, acaba indo para dentro desse script com o parâmetro E no final lá vai ter um exec no finalzinho desse arquivo que vai executar esse parâmetro que foi passado, esse comando. Então no final das contas eu consigo manter o mesmo comportamento, mas executando esse script que antes desse exec vai ser executado várias coisas. Isso é para imagens públicas. Você quer distribuir essas imagens, as pessoas vão usar de várias formas.

**[10:00]** Mas se você não tiver essa necessidade, então dê preferência para o command, porque isso vai te ajudar na hora de você substituir qualquer comando que seja que você está livre para poder fazer isso.

---

← [Debugging com progress plain](../m05-otimizacao-de-imagens-docker/f405-m05-a06-debugging-com-progress-plain.md) · [Análise das camadas da imagem](../m05-otimizacao-de-imagens-docker/f405-m05-a08-analise-das-camadas-da-imagem.md) →
