---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 7
titulo: "Healthcheck e depends_on"
duracao: "10:18"
status: transcrita
conteudo_id: 14691
video_id: "d33d5153-a832-4190-b2ba-f430b132c78b"
temas: []
---

# Healthcheck e depends_on

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Definição de variáveis de ambiente](../m04-compose-para-desenvolvimento/f403-m04-a06-definicao-de-variaveis-de-ambiente.md) · [Networks e host.docker.internal - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a08-networks-e-host-docker-internal-parte-1.md) →

## Transcrição revisada pela plataforma

Continuamos essa saga aqui do nosso curso de Docker para desenvolvimento. Vamos falar agora sobre Health Check e Depends On. Então, vamos ao nosso manifesto.

Num cenário em que essa aplicação Node subisse diretamente, é indispensável que uma SQL estivesse operacional. Agora, num cenário de desenvolvimento que já vimos, em que o start.sh apenas instala e permanece com o tail -f /dev/null, não necessariamente seria preciso ter um MySQL; entretanto, ao subir todos esses containers, é desejável que, se tudo estiver em ordem, o depends on auxilie, colocando um depends on db.

A ordem de subida desses containers será diferente, pois o banco de dados subirá primeiro para, em seguida, subir o web. Porém, o depends on não garante que, de fato, o MySQL esteja em pleno funcionamento; pode ter subido, mas o servidor do MySQL, por algum motivo, apresentou problemas e não conseguiu rodar, fazendo com que a aplicação não se comunique.

A definição de health check é, portanto, muito importante, mesmo em desenvolvimento. Foram incluídos comentários para que possamos nos habituar a essa prática; embora a configuração de health check nem sempre seja linear, hoje, com o auxílio de IA, chat apt, copilot, é possível defini-la com maior facilidade.

Assim, definiremos esse health check para garantir que o serviço do MySQL esteja em ordem. O health check possui um comando de teste, que será definido como "MySQL ping-h localhost", garantindo que o MySQL esteja operando corretamente.

Dessa forma, o depends on modifica a forma de trabalho, sendo configurado como "db condition service health". Agora, o node só subirá e permanecerá ativo se o banco de dados estiver saudável. Isso significa que o comando não será executado apenas no momento da subida, mas de forma contínua enquanto o container estiver ativo.

As configurações a seguir especificam como esse comando será executado: o intervalo indica a frequência de execução, definido para ocorrer a cada 30 segundos; o timeout indica o tempo máximo de execução do comando, considerado 5 segundos, pois se o comando ultrapassar esse tempo, indica um problema, já que está sendo executado dentro do próprio container. Caso haja falha, o sistema tentará cinco vezes antes de considerar o serviço como falho, baseando-se na experiência com as ferramentas disponíveis – esses números podem ser ajustados para 3, 2, 1, conforme necessário.

Por fim, o start period é o tempo de espera para iniciar o health check, considerando que o MySQL pode demorar alguns segundos para estar pronto quando o container é iniciado. Assim, temos as configurações: a cada 30 segundos, com timeout de 5 segundos, 5 tentativas e um período de espera inicial de 10 segundos.

Então agora veremos que, ao rodar o nosso node, ele demorará um pouco, pois somente após 5 segundos será verificado que está saudável e funcionando; se eu acessar o banco, não terei clareza sobre como proceder. Não há nem PS disponível no container para visualizar os processos; há o top, ao menos, mas não é possível utilizar o top para ver os processos em execução. Poderia ser utilizado um kill -9 para encerrar algum processo, mas não houve nenhum kill realizado de algo pertinente, e o node caiu.

O health check é muito importante, pois garante que o sistema continue operando quando os containers estiverem em boas condições. É necessário que a verificação seja sempre feita com menos F; ao executar o comando PS, é possível confirmar que ambos os containers estão em execução. O serviço será considerado healthy ao incluir essa informação.

Existe, ainda, uma outra situação: se o container do node detectar que o DB falhou, é possível configurar uma regra de restart true. Essa configuração fará com que, se o container do MySQL falhar, ele reinicie para tentar se recuperar. Essa é uma opção interessante, mas, a princípio, ela não será ativada, pois não é necessária neste caso. Outras condições específicas podem ser consultadas na documentação.

Há também uma opção interessante, não relacionada ao health check, que serve para organizar as dependências dos containers e garantir que estes iniciem corretamente. Considere o caso do MySQL: utilizamos a imagem diretamente e definimos as variáveis de ambiente. Suponha que o MySQL dependa de um XPTO; há uma imagem XPTO disponível, e seria possível configurar um health check para ela, mas, para determinadas aplicações, não é viável avaliar se estão saudáveis ou essa avaliação é complexa. Nesse caso, o MySQL depende dessa aplicação.

Se o MySQL subir sem esse XPTO, isso não impedirá seu funcionamento; é possível, inclusive, definir um depends on XPTO, mas essa configuração apenas fará com que o MySQL suba após o XPTO, o que pode levar alguns segundos para estar disponível. Tal situação pode complicar o processo, pois estamos tratando do protocolo TCP, que é mais simples de testar, enquanto outros containers podem demandar métodos de avaliação diferentes.

Portanto, é possível configurar o restart always, que fará com que, toda vez que o container do MySQL falhar, ele seja reiniciado automaticamente, reiniciando continuamente. Essa configuração garante que, sempre que a máquina for desligada e o Docker reiniciado — seja o Docker Engine ou o Desktop —, o banco de dados estará disponível. Essa é uma consequência da configuração do restart always, que garante que, a cada inicialização do serviço do Docker, o container seja iniciado também.

Mas há aqui um caso que é one failure. Eu poderia colocar que quero que ele reinicie eternamente, mas até um número de tentativas que seria 5. Então, você pode colocar essa instrução aqui pensando assim: "depois de 5 tentativas, sendo que esse XPTO já iniciou, está bom", e então ele pode falhar definitivamente. Ao invés de colocar o always, talvez eu possa colocar essa instrução aqui.

Então, vamos colocar isso aqui comentado. Isso também eu vou colocar comentado, porque estamos criando a nossa aplicação para propósitos didáticos; toda vez que você bater o olho, você vai lembrar da aula que fiz sobre isso. Inclusive, vou colocar aqui, apenas para exemplificar o uso do restart no container do MySQL.

Sempre defina health check. Na verdade, antes, acabávamos utilizando coisas como dockerizing — que isso inclusive existe —, waitFor, que é para verificar de fato se a dependência está ok, mas isso acaba exigindo que você instale mais coisas na imagem, uma vez que o waitFor é apenas um shell script, e você tem que fazer algumas configurações. O health check é leve, já é nativo do Docker, e é a melhor coisa que você encontra para a saúde do container.

Essas outras duas instruções aqui servem apenas para quando o container inicia; elas não continuam verificando se o container está saudável. Então, vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuamos essa saga aqui do nosso curso de Docker para desenvolvimento. Vamos falar agora sobre Health Check e Depends On. Então, vamos aqui para o nosso manifesto. Num cenário em que eu tivesse essa aplicação Node subindo ali diretamente, é indispensável que uma SQL estivesse de pé. Agora, num cenário de desenvolvimento que a gente já viu, que aqui no start.sh, só vai instalar e vai ficar ali com o t-f barra f barra nu não necessariamente eu precisaria ter uma SQL ok mas claro que se eu estou subindo todos esses containers eu quero que eu desenvolva se tudo estiver ok então, mesmo assim o depends on já ajudaria bastante, porque eu coloco aqui um depends on db.

**[00:50]** Então, agora, a ordem de subida desses containers vai ser diferente, porque ele vai subir primeiro o banco de dados para depois subir o web, mas o depends on não garante que, de fato, o MySQL está ok, porque ele pode ter subido, mas o servidor do MySQL por algum motivo deu alguma zica, não conseguiu rodar, então a minha aplicação não vai conseguir se comunicar. Então, a definição de health check ela é muito importante, tá? Mesmo para desenvolvimento. Então, eu coloquei aqui, inclusive com comentários para que a gente já se habitue a isso muitas vezes a configuração de health check pode não ser muito linear, mas hoje principalmente com IA, chat apt, copilot você consegue definir isso mais facilmente. Então nós vamos definir aqui esse health check para garantir que esse serviço do MySQL esteja ok.

**[01:46]** Então, o health check tem um comando de teste. Nós vamos definir aqui esse MySQL ping-h localhost. Esse comando que vai garantir que o MySQL esteja ok. Então, logo aqui no depends on vai mudar um pouquinho a forma que a gente vai trabalhar. Então aqui eu coloco db condition service health. Então agora, esse node só vai subir e continuar de pé, não é só subir, se o meu banco de dados estiver saudável. Então significa que esse comando aqui, ele não vai ser executado somente ali na hora que eu estiver subindo. Esse comando vai ficar sendo executado enquanto o meu container estiver de pé.

**[02:34]** E essas informações aqui abaixo, é a forma com qual esse comando vai ser executado. Então, o intervalo é o tempo que a frequência que ele vai ser executado, então a gente está colocando aqui de 30 em 30 segundos. Eu coloquei sempre um comentário aqui para poder deixar claro o que é. O timeout é que eu posso executar esse comando, mas qual é o tempo para eu considerar que o health check falhou, ou seja, que não está saudável. 5 segundos, porque se esse comando demorar mais que cinco segundos, tem algum problema. Eu estou executando dentro do próprio container. Caso dê falha, ele vai tentar cinco vezes para considerar como falhado, que às vezes pode ser que tenha algum problema, que se eu retentar de novo, pode dar certo.

**[03:24]** Então, esses números aqui são baseados que tenha algum problema, que se eu retentar de novo, pode dar certo. Então, esses números aqui são baseados na experiência que você tem com as suas ferramentas. Não estou colocando aqui 5, poderia ser 3, 2, 1, enfim. E o start period, que é o tempo que ele vai esperar para poder iniciar a half- check, porque às vezes vamos pensar que o MySQL, quando o container está iniciando ali, ele demora alguns segundos até que a gente possa testar, não adianta ficar rodando esse comando. Então, tem essas configurações aqui, ou seja, a cada 30 segundos com timeout de 5 segundos, 5 tentativas e um tempo de espera inicial de 10 segundos, que é o que a gente tem aqui, tá? Então agora a gente vai ver que ao rodar o nosso node, né ele vai demorar um pouquinho agora porque aconteceu depois de 5 segundos aí sim, ele viu que tá saudável e tá ok se eu chegar e fizer aqui um alguma coisa no meu banco eu nem tenho ideia do que fazer.

**[04:30]** Será que a gente tem um... Ah, não tem nem PS aqui dentro. Pra poder ver o... Eu tenho top, pelo menos. Ah, não tem nem top pra poder ver os processos que estão rodando. Mas poderia fazer um kill aqui, menos 9, sei lá, tentando fazer um kill de alguma coisa, mas acho que eu não fiz um kill de nada que fosse pertinente. O meu node cai. O health check é muito importante porque ele garante que eu continue operando com o meu sistema quando os containers estão ok. Aqui agora tem que ser sempre com menos F, né? Então eu rodo aqui um PS, eu sei que os meus dois estão up.

**[05:16]** Inclusive aqui, o meu serviço está healthy quando eu acrescento essa informação. essa informação. Agora, existe aqui também uma outra situação que, às vezes, se o meu container node ver que o DB falhou, eu poderia colocar aqui uma regra de restart true. Isso aqui também é possível. Isso vai fazer com que se o container do MySQL falhar, então ele vai reiniciar para tentar recuperar. Então essa é uma outra situação também interessante.

**[06:06]** Mas essa aqui eu vou deixar desativada, que a princípio a gente não precisaria disso. Também existem outras condições que você pode dar uma olhada na documentação, situações mais específicas. Tem uma outra opção interessante que não é relacionada com o Health Check, mas ela serve para a gente poder organizar essas dependências dos containers e garantir que os containers vão subir corretamente. Vamos pegar aqui o caso do mysql, que a gente acaba utilizando a imagem direto, coloca as variáveis de ambiente, beleza, mas aí vamos supor que o mysql depende aqui de um XPTO da vida, né? Tem uma imagem XPTO ali, Eu tenho a imagem XPTO ali E eu até poderia colocar um health check aqui Mas às vezes para determinadas aplicações você não tem exatamente como avaliar se ela está saudável Ou isso é difícil e você não quer fazer isso Mas aqui no caso o MySQL depende dessa aplicação.

**[07:06]** E se esse MySQL subir sem esse XPTO está ok, você pode até colocar aqui, por exemplo, um depends on XPTO. Mas isso aqui não vai adiantar muita coisa, porque só vai fazer o MySQL subir depois desse XPTO e ele pode demorar alguns segundos ali para estar disponível. E isso aqui pode complicar muito porque aqui a gente está falando do protocolo TCP, que é mais simples para poder testar, mas às vezes o seu container ali, você tem outras formas de avaliar ele. Então, eu poderia colocar aqui um restart always.

**[07:55]** Um restart always vai fazer com que toda vez que esse container aqui do MySQL falhar, ele vai rebootar novamente. Ele vai ficar reiniciando eternamente. Inclusive, isso aqui faz com que toda vez que você desliga sua máquina e liga o Docker, isso tanto faz com que o Docker Engine ou o Desktop, vai fazer com que esse DB esteja disponível lá. Isso é uma consequência porque o Docker trabalha sempre naquela situação que você colocou um always aqui e você quer que toda vez que o serviço do doc é inicie, esse container inicie também. Mas tem aqui um caso que é one failure, tá? Eu poderia colocar que eu quero que ele reinicie eternamente, mas até um número de tentativas que seria 5.

**[08:41]** Então, você pode colocar essa instrução aqui pensando assim, ah, depois de 5 tentativas, sendo que esse XPTO já iniciou. Tá bom, né? Aí ele pode falhar definitivamente. Então, ao invés de colocar o always, talvez eu poderia colocar essa instrução aqui. Então, vamos colocar isso aqui comentado, tá? Isso aqui também eu vou colocar comentado, porque a gente está criando a nossa aplicação aqui para propósitos didáticos, toda vez que você bater o olho, você vai lembrar da aula que eu fiz aqui sobre isso, né? Inclusive eu vou colocar aqui, ó, apenas para exemplificar o uso do restart no container do MySQL.

**[09:29]** Show de bola. Então, sempre defina health check. Na verdade, antes, a gente até acabava utilizando coisas como dockerizing, que isso inclusive existe, waitFor, que é para poder ver de fato se a dependência está ok, mas isso aqui acaba tendo que você instalar mais coisas na imagem, até que o wait for é só um shell script, mas aí você tem que ficar fazendo algumas configurações. O health check é leve, já é nativo do dock, e é a melhor coisa que você encontra para a saúde do container. E também essas outras duas instruções aqui, elas só servem pra quando o container inicia. Elas não continuam verificando ali se o container está saudável. Show de bola, pessoal. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Definição de variáveis de ambiente](../m04-compose-para-desenvolvimento/f403-m04-a06-definicao-de-variaveis-de-ambiente.md) · [Networks e host.docker.internal - parte 1](../m04-compose-para-desenvolvimento/f403-m04-a08-networks-e-host-docker-internal-parte-1.md) →
