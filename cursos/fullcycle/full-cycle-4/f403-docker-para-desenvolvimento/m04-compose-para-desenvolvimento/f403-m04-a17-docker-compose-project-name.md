---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 17
titulo: "Docker compose project name"
duracao: "10:25"
status: transcrita
conteudo_id: 14701
video_id: "9c1a4670-57c5-4868-8d39-95fffc3806af"
temas: []
---

# Docker compose project name

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Docker compose override](../m04-compose-para-desenvolvimento/f403-m04-a16-docker-compose-override.md) · [Como resolver problemas gerais que acontecem no Docker](../m05-comandos-no-dia-a-dia/f403-m05-a01-como-resolver-problemas-gerais-que-acontecem-no.md) →

## Transcrição revisada pela plataforma

Continuando a nossa série aqui no nosso curso de Docker para desenvolvimento, essa aula vai ser muito importante para resolver problemas do dia a dia em que você tem a necessidade de rodar os seus containers em branches diferentes.

Porque, em determinado momento, vamos supor que você está ali na main ou em uma branch sua, desenvolvendo normalmente. Mas o cenário de desenvolvimento acaba ficando caótico. De repente, você precisa mudar para outra branch, pegar uma pull request de alguém para testar alguma coisa. Aí você para os containers que estavam rodando, sobe outros containers e, às vezes, o seu código começa a se misturar com outras coisas. Conflitos de container começam a acontecer por conta dos nomes, das redes, e vira uma bagunça.

E o que a gente acaba fazendo? Destrói todos os containers e levanta tudo do zero. No fim das contas, você perde o trabalho que estava fazendo em outras branches. Eu vou explicar isso na prática, mas essa aula tem muito a ver com eficiência na hora de rodar containers em branches diferentes.

Esse recurso de *project name* que a gente vai ver aqui ajuda exatamente nesse ponto. Ele permite isolar esses containers, criando nomes diferentes e containers diferentes também.

Então, vamos para o VS Code. Estou aqui na main, desenvolvendo normalmente. Aí surge uma nova necessidade. Vamos criar aqui uma feature-xpto. Eu preciso pegar essa feature para avaliar alguma coisa.

E entra o problema. Eu já tenho containers criados. Vamos pegar o caso do próprio Node.js. Eu já tenho a minha aplicação Node.js rodando dentro de um container que foi criado anteriormente. Esse container não morreu, ele está vivo. Se eu rodar apenas um docker-compose up, eu vou reaproveitar esse container existente.

Só que pode ser que, dentro desse container, eu já tenha feito modificações locais. Talvez eu tenha acessado como root, instalado outras ferramentas, feito ajustes específicos. E agora eu estaria subindo essa nova feature reutilizando esse mesmo container, o que pode causar problemas nos testes que eu deveria estar fazendo.

Aí você pode pensar: “Não, então eu quero reutilizar um container limpo”. Se você fizer um docker-compose up --build, alguém pode ter mudado alguma coisa no Dockerfile de desenvolvimento, mas isso vai acabar matando o container que você estava usando para desenvolver outra feature. Quando você voltar para aquela branch anterior, vai ter que refazer tudo de novo. Você perde tempo, fica improdutivo e o fluxo vira uma confusão.

A lição aqui é clara: não tenha dó de container. Container é efêmero, container é temporário, container vai morrer. Não tenha dó de matar containers e nem de criar réplicas desses containers. É exatamente aí que entra o *project name*.

Por exemplo, eu tenho o container da main, mas posso subir outro conjunto de containers passando o parâmetro -p. Vou colocar aqui feature-xpto. Não use barra, tem que ser tudo em minúsculo. As regras são letras minúsculas, números, hífen e underscore. Não pode usar barra.

Então eu rodo o docker-compose -p feature-xpto up. Não tem problema nenhum, posso até rodar com --build se eu quiser. Nesse caso, ele não vai conflitar com os containers da main, porque ele cria um projeto completamente separado.

Ele vai subir o banco de dados, o External API e depois a aplicação. O banco pode demorar um pouquinho mais para subir, porque está criando tudo do zero. E aqui, nessa aula, eu não estou aplicando override porque eu removi aquele export anterior.

Agora vamos dar uma olhada em outro terminal. Vou rodar um docker-compose ps.

Sabe por que ele não aparece? Ah, está certo isso. Por quê? Se eu faço um ps sem o *project name*, é como se ele não conseguisse identificar os containers. Agora, se eu coloco aqui -p feature-xpto, olha só: o nome dos containers fica totalmente diferente.

Isso não significa que vai afetar na hora que você for utilizar a aplicação. Por exemplo, eu tenho aqui a minha aplicação Node que se conecta com o banco de dados, e eu tenho o apontamento da variável de ambiente com o host como db. Inclusive isso está definido no arquivo de configuração. Continua funcionando da mesma forma.

Vamos fazer um teste. Eu executo exec web1 bash, depois faço npm start. Ele vai rodar a aplicação normalmente. Aí eu acesso na porta 3000, testo o banco de dados e está conectado. Eles estão dentro da mesma rede, conseguem se identificar da mesma forma, mas são containers totalmente diferentes.

Vamos olhar isso pelo Docker Desktop para ficar mais claro. Aqui aparece o projeto feature-xpto. O Docker Compose organiza os containers com base no *project name*. Quando você não define um *project name*, ele usa o nome da pasta como padrão. Quando você define, ele cria um agrupamento separado.

Se eu marcar para visualizar containers que não estão sendo executados, eu vejo que o feature-xpto está coexistindo com o ambiente de Docker para desenvolvimento. São containers completamente diferentes. A qualquer momento, eu posso parar de rodar com esse *project name*, voltar para a branch main e rodar exatamente o comando de novo. Ele vai levantar outro conjunto de containers.

Então, eu posso ter versões diferentes do ambiente rodando em paralelo. Quando esse recurso de *project name* foi lançado, eu pensei: isso aqui vai ser muito bom. E realmente é. Acaba fugindo um pouco do padrão que a gente está acostumado, de simplesmente executar o comando e pronto, mas esse pequeno cuidado faz uma diferença enorme.

Esse isolamento permite que você mantenha múltiplos ambientes coexistindo. Você pode testar coisas diferentes em cada um, porque uma feature pode ter configurações ou dependências diferentes. Você não confunde com o que já está pronto e não perde o trabalho que já fez. Você pode criar quantos *project names* quiser.

O único ponto é que toda vez que você for executar um comando, precisa passar o -p, assim como acontece com profiles. Mas também existe a variável de ambiente para isso. Por exemplo, eu posso definir a variável COMPOSE_PROJECT_NAME com o valor feature-xpto. A partir desse momento, eu não preciso mais passar o -p nos comandos.

Depois de definir essa variável, qualquer docker-compose up, ps, exec ou outro comando vai usar automaticamente esse *project name*. Se eu exportar isso corretamente no terminal, fica ainda mais simples de trabalhar.

Essa dica é muito importante. Você vai conviver bastante com esse cenário no dia a dia e não precisa ficar destruindo tudo o tempo inteiro. Container é efêmero, temporário, e a gente acaba matando containers com o tempo, mas nem sempre precisa ser assim. Resetar tudo do zero o tempo todo é como formatar a máquina inteira para resolver um problema simples.

Com o *project name*, você consegue isolar ambientes, evitar conflitos entre branches e trabalhar de forma muito mais eficiente. Eu tenho utilizado bastante esse recurso exatamente para evitar esse tipo de problema no dia a dia.

Vamos seguir na nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve Deus, beleza? Continuando a nossa série aqui no nosso curso de Docker para Desenvolvimento, essa aula aqui vai ser muito importante para poder resolver problemas do dia a dia em que você tem a necessidade ali de rodar os seus containers em branches diferentes. Porque no momento, vamos supor, você está ali na main, ou você está na sua branch e você está fazendo alguma coisa, mas o cenário de desenvolvimento é caótico, aí você já vai ter que mexer para uma outra branch, pegar uma pull request de alguém para poder testar alguma coisa, e aí você para os containers que você está rodando ali, roda outros containers, e aí às vezes o código seu começa a misturar com outras coisas, e conflitos de container começam a acontecer por conta dos nomes, enfim, vira uma bagunça, e aí a gente acaba fazendo o quê? Destrói todos os containers e levanta tudo do zero, e acaba que você perde o trabalho que você estava fazendo em outras branches.

**[00:54]** Eu vou explicar isso na prática, mas essa aula aqui tem muito a ver com essa questão de ser eficiente na hora de você rodar os seus containers através de branches diferentes. Esse recurso de project name que a gente vai ver aqui ajuda nesse ponto, tá? Ele vai ajudar a gente a isolar esses containers, criando nomes diferentes e containers diferentes também. Então, bora aqui pro VS Code. Tô aqui na main, tô desenvolvendo aqui, tal, tranquilo. Aí chegou uma nova necessidade pra mim. E aí vamos criar aqui um feature XPTO. Ah, eu tenho que pegar essa feature XPTO pra poder avaliar alguma coisa e etc. E aí, como eu já tenho um container criado, vamos pegar o caso do próprio Node.js. Eu já tenho a caso do próprio Node.js.

**[01:45]** Eu já tenho a minha aplicação Node.js dentro de um container que já está previamente criado ali. O container não morreu, está vivo. Se eu rodar apenas um docker-compose up, eu reaproveito o container já existente, reaproveito o container já existente, mas pode ser que dentro desse container, localmente, eu já fiz algumas modificações, já acessei ele como root lá, instalei outras ferramentas, fiz algumas mudanças, e eu estaria subindo essa nova feature, reusando o meu container podendo causar questões no meu teste, que eu deveria estar fazendo. Fora que, aí você pensa assim, não, eu quero reusar um container zeradinho.

**[02:36]** Se você fizer um up menos menos build, alguém pode ter mudado alguma coisa no dockerfile de dev e tal mas é uma feature que está sendo desenvolvida ainda você vai acabar matando o container que você estava desenvolvendo em uma outra feature que tem uma outra perspectiva para poder reusar essa nova e aí quando você voltar de novo, você vai ter que fazer isso e você perde tempo e acaba se tornando complicado, porque se você tinha esse container aí com algumas ferramentas, aí você vai ter que fazer as coisas de novo, enfim. container só. Então, a ideia quando você tem essa outra feature aqui, não tenha isso vem uma lição, não tenha dó de container container é efêmero, container é temporário container vai morrer, não tenha dó de matar containers, ou não tenha dó também de criar réplicas desses containers e aí que entra esse project name.

**[03:46]** Então, por exemplo, eu tenho lá o meu container da main, mas eu posso passar aqui "-p", eu vou colocar aqui feature, aí não coloque com barra, tá? Eu colocaria aqui feature xpto, ele tem que ser tudo no minúsculo, inclusive a regra que está aqui, que eu não lembro de cabeça, a questão do nome, eles precisam ser minúsculos, letras, dígitos, dashes, underscore. Então eu não posso colocar barra. Então eu colocaria aqui o meu up, pronto. Inclusive não tem problema, eu posso até fazer o build aqui se eu quiser, pronto inclusive não tem problema eu posso até fazer o build aqui se eu quiser mas enfim aí aqui, ele só não vai conseguir coexistir com o meu para o meu container que está rodando, né porque ele já estava rodando aqui e tem a questão da porta pronto então vamos rodar ele aqui novamente.

**[04:48]** Beleza, ele vai subir o banco de dados, o external API e depois a nossa aplicação. Depois que o banco de dados estiver disponível, ele sobe ali o... Até o banco demora um pouquinho mais para poder subir, porque ele está criando exatamente do zero, apesar que acho que... Ah não, no caso override eu não estou aplicando, né? Nessa aula, porque eu tirei aquele export lá, mas vamos dar uma olhadinha agora. Vou botar o outro terminal aqui. Eu vou fazer um docker-compose ps. Sabe por que ele não... Ah, está certo isso. Por quê? Se eu faço um ps sem o project name, é como se ele não conseguisse identificar os containers.

**[05:38]** Agora, se eu coloco aqui "-p picture-xpto", olha só o nome dos containers são totalmente diferentes isso não significa que vai afetar na hora que você for utilizar, por exemplo a eu tenho aqui a minha aplicação node lá, que se conecta com o banco de dados e eu tenho o apontamento aqui da variável de ambiente que está como db que é o host. Inclusive está no common aqui, né. Não, está nesse arquivo aqui. Está DB ali. Continua da mesma forma, tá? Vamos fazer um testezinho aqui, ó.

**[06:23]** exec web 1 bash, aí eu faço npm start, ele vai rodar ali a minha aplicação e aqui eu rodo porta 3000 test db, tá aí conectado. Eles estão dentro da mesma rede, eles vão conseguir ser identificados da mesma forma, mas são dois containers totalmente diferentes. Vamos pegar aqui a parte, inclusive, do Docker Desktop para poder ficar mais fácil. A tal é FeatureXPTO, na Docker Compose ele organiza, ele coloca o nome da pasta, quando você não tem um project name ali, então são containers totalmente diferentes. quando você não tem o project name ali, então são containers totalmente diferentes. Se eu marcar aqui containers que não estão sendo executados, eu vejo que o feature XPTO está coexistindo com o Docker para desenvolvimento.

**[07:18]** São containers totalmente diferentes. Então, a qualquer momento, eu posso parar de rodar com esse project name, voltar para minha branch main, rodar exatamente o comando de novo, ele vai levantar outros containers. Então, eu posso ter versões diferentes através desse cara. Esse project name, quando lançou, eu falei, poxa, isso aqui vai ser muito bom. Então, acabe utilizando isso, sai um pouco fora da curva de como a gente está acostumado a usar o doc, você sai executando o comando e esquece, mas esse pequeno esmero, ele vai fazer uma diferença enorme, porque esse isolamento vai permitir que você continue coexistindo os containers, faça coisas diferentes nesses containers tem os ambientes, porque o feature pode ter coisas diferentes, eu quero testar como está aquilo ali, não quero confundir com o meu não quero perder o que eu tenho do meu. Enfim, você pode criar quantos project names você tiver.

**[08:28]** É só o ponto que toda vez que você for executar um comando, aí você tem que passar esse "-p", como teria que passar também aquele do profile, sempre quando você está executando as coisas. Mas também tem a variável, né, que... Vamos pegar aqui esse que eu tinha rodado. Eu posso colocar aqui compose project name. E aí eu não preciso passar isso aqui. Então aqui eu passo feature traço xpto na verdade aqui é o up que eu quero, né? Feature-XPTO Na verdade aqui é o up que eu quero Na verdade eu poderia passar com o export Mas só para poder demonstrar mesmo Que ele vai subir, está vendo?

**[09:18]** Feature-XPTO Então se eu fizesse o export ali Bonitinho e tal Aqui eu poderia fazer a mesma coisa, etc. Então, qualquer coisa que eu fizesse a partir de agora, só passaria o "-f", que eu poderia definir aquela outra variável, aí ficaria mais simples para poder entrar no container, fazer o ps ou qualquer outra coisa. Maravilha, pessoal. Essa dica aqui é muito importante. Você vai conviver com isso aí e você não precisa ficar matando tudo o tempo inteiro. Container é efêmero, temporário, a gente vai matando as coisas no Docker com o tempo, mas nem sempre precisa ser assim. Porque se sempre você precisa resetar tudo do zero é aquela ideia que, ah, sua máquina pegou um vírus ali, você precisa trocar sua máquina inteira. A gente consegue justamente fazer esse isolamento e eu tenho utilizado bastante esse Project Name pra poder evitar esses problemas de conflitos com os meus projetos. Então vamos seguir na nossa saga, é isso aí e até a próxima.

---

← [Docker compose override](../m04-compose-para-desenvolvimento/f403-m04-a16-docker-compose-override.md) · [Como resolver problemas gerais que acontecem no Docker](../m05-comandos-no-dia-a-dia/f403-m05-a01-como-resolver-problemas-gerais-que-acontecem-no.md) →
