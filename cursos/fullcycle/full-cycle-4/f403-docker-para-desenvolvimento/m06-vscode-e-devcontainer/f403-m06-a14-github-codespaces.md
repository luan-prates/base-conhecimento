---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 14
titulo: "Github Codespaces"
duracao: "16:28"
status: transcrita
conteudo_id: 14723
video_id: "b4817fd4-a760-469b-a48e-bc66f8ba4223"
temas: []
---

# Github Codespaces

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Fazendo debug](../m06-vscode-e-devcontainer/f403-m06-a13-fazendo-debug.md) · [Integracao básica com Docker](../m07-integracao-com-outras-ide/f403-m07-a01-integracao-basica-com-docker.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa série aqui do nosso curso de Docker para desenvolvimento. Nós vamos falar de uma ferramenta fantástica criada pelo GitHub, chamada GitHub Codespaces, que nada mais é do que o VS Code funcionando em uma máquina remota, ali do lado, com aquele VS Code Server disponibilizando para você o ambiente com containers.

Você pode alugar uma máquina com tanto de cores e memória para poder desenvolver o seu projeto sem que você tenha que hospedar isso na sua própria máquina. Uma vez que eu trabalho com containers, eu posso desenvolver remoto, totalmente fora da minha máquina.

O que nós vamos ter que fazer é pegar esse projeto com o Docker Compose e jogar ele para um repositório ali do GitHub. Eu não posso jogar o projeto dessa forma, porque, para ele poder identificar o DevContainer, eu tenho que ter a pasta devcontainer aqui na raiz. 

A gente vai fazer o seguinte aqui. Eu vou entrar em mais exemplos, DevContainer com Docker Compose, certo? Então aqui eu vou criar um Git. Esse vai ser provisório, depois eu vou remover.

E eu faço um git add., git commit -m. Vou colocar aqui um *first commit*. E vou criar aqui um novo repositório. Vou colocar docker-para-desenvolvimento-test. E eu mando esses arquivos para lá. E eu estou na main. Então tem esse projeto já lá.

Agora eu venho aqui na parte de Codespaces. Você pode digitar Codespaces GitHub e vai acabar vindo aqui para github.com/codespaces. Então nós temos aqui vários templates para criar o nosso ambiente de desenvolvimento. No final das contas, tudo vai ser DevContainer. Ele vai rodar ali um container Docker e vai entregar para você. Você pode não ter criado, mas tem um container rolando ali por trás.

Eu vou aqui em New Codespace. Eu vou selecionar aqui o repositório docker-para-desenvolvimento-test, que é o repositório que a gente tem. E ele vai identificar aqui a branch main já com o dev container configuration. Se ele não identificar esse dev container configuration, ele vai usar um container padrão dele. Você pode desenvolver ali, mas o container vem todo limpo.

Então, se você não tiver isso aqui, tem alguma coisa errada. Vou marcar com o Docker Compose próprio, dev. E tem a região que vai ficar a máquina e os recursos da máquina. Por padrão, uma máquina com dois cores, de 8 até 32 GB. Está bem legal.

Vamos criar esse Codespace aqui. E ele vai abrir uma instância do VS Code online. A gente vai ter um erro aqui, exatamente porque, quando ele for subir o Docker Compose, não vai ter o .env. Inclusive, acho que tem o errinho aqui. Ele precisa daquele .env. Até é bom acontecer esse erro para não dar certo de primeira.

Cadê? Depois ele acaba mostrando o erro também, e a gente acaba vendo aqui. Mas deixa ele terminar o processo. O que ele vai fazer? Como ele deu erro, ele vai pegar um container base Alpine e jogar o seu projeto ali para que você possa corrigir e tentar novamente. Esse processo aqui é padrão.

Vai abrir aqui o projeto. Já está conectando… então o container está levantado. Está vendo esse workspaces docker-para-desenvolvimento-test? Então ele está falando: não consegui achar o workspace porque ele abriu no outro container.

Vamos abrir aqui o workspace, que vai ser /workspaces. E, se eu colocar aqui depois... Deixa eu adicionar essa parte aqui para não perder. Ele vai jogar o projeto aqui. Nosso projeto está aqui. Está vendo que eu consigo ver ali o devcontainer, .docker, a API, etc.

Mas vamos dar uma olhada aqui, sem fechar essa tela, justamente para ver se a gente consegue achar o problema aqui em relação ao .env. Mas dá para abrir depois também.

Vamos dar um Enter aqui. E ele vai reabrir agora nesse container básico. Aqui é o Codespaces. Só falta abrir o projeto. Então o projeto foi aberto.

Vamos ver aqui os logs. Ele está ativando algumas extensões. Deixa eu achar aqui o lance do .env. Aqui, justamente, o Docker Compose pede, porque a gente colocou ele como obrigatório. Poderia ter colocado como required: false, mas aí também não ia adiantar.

E é a situação que acontece. Eu tenho aqui, na verdade, no common, que está o required. Quando eu coloco assim, ele está required: true.

Então o que a gente vai fazer aqui? Eu vou chegar... Primeiro dar permissão aqui para ele, para ele poder manipular o clipboard. E agora eu vou criar o meu arquivo .env.

E agora depende da sua internet, da velocidade da sua internet, que vai fazer com que a manipulação no browser seja rápida ou lenta. A gente tem aqui as variáveis. Vou usar como exemplo isso aqui. Vou jogar para cá. Então vou salvar esse arquivo. Deixa ele salvar aqui.

E agora, como se fosse o DevContainer, nós podemos fazer um rebuild. Mas existem dois modos de rebuild. Ele vai falar assim: olha, eu posso fazer um rebuild em que eu mantenho os seus arquivos, vai preservar o seu código e qualquer mudança. Mas o full rebuild tenta fazer tudo do zero. Isso aqui não vai dar certo, porque aí ele vai descartar esse .env.

Então a gente vai fazer esse rebuild aqui, porque aí ele vai manter esse .env. Ele vai tentar iniciar o Docker Compose de novo, mantendo o .env. E observe que interessante, esse .env está criado nesse projeto, mas ele não está no controle de versão. Eu estou desenvolvendo online. É como se eu estivesse desenvolvendo ali quase no repositório do GitHub.

Agora o procedimento aqui vai ser mais rápido, como ele já tinha criado as coisas. Também, dentro do servidor, a internet é bem mais rápida. Eu vou deixar o processo de rebuild para vocês verem como está funcionando aqui. Não vou cortar o vídeo.

Está fazendo algumas instalações. E aqui ele está pegando justamente a imagem do Node 22.8.0. E aqui agora depende da boa vontade dele para poder fazer a finalização.

Demorou para aparecer, mas foi. Inclusive, esse resultado que tem aqui é antigo. Vamos ver aqui o terminal. Ele vai abrir o terminal lá naquela workspace ainda. Mas se a gente for para /home/node/app, temos o nosso projeto lá.

E agora, se eu quisesse desenvolver aqui, vou colocar workspace para mudar, senão ele fica abrindo o terminal naquela parte ali. Eu acho que essa opção aqui... Eu vou mudar para como a gente fez local lá. Se tivesse dado tudo certo de primeira, não teria que fazer isso aqui.

Pronto. Então eu vou dar um Enter aqui. Na verdade, eu não quero workspace, eu quero abrir a pasta. Abrir a preferência aqui. /home/node/app/. Agora sim.

Ele vai fazer aqui o reset. E às vezes pode ter algum cache, alguma coisa que ele continua abrindo. E é só tentar novamente até que ele faça um full refresh para que o terminal abra bonito ali.

Deixa ele ativar aqui as extensões e etc. É o que eu falei. A gente tenta fazer aqui a questão do workspace. Está vendo que às vezes ele volta aqui para a pasta? E dá para fazer o rebuild também depois de colocar essa opção aqui.

Coloquei ele. Vamos fazer aqui o rebuild. Mas, obviamente, é muito melhor fazer o desenvolvimento no próprio VS Code Desktop. Muito melhor, porque no browser a gente está limitado. Determinadas extensões não vão funcionar. Ele até pega o seu perfil que você grava hoje na sua conta do GitHub ou da própria Microsoft, mas muitas coisas não vão poder ser habilitadas. O browser ainda é muito limitado.

Ele está subindo aqui de novo agora. Agora é bem mais rápido. Só o banco de dados ali que tem a parte do health, então ele demora um pouco. Porque senão o container web aqui nem é iniciado. Ele só foi criado, mas ainda não está iniciado.

Ele demora aqui acho que uns um minuto, mais ou menos, para disponibilizar para a gente. Vou deixar todo esse processo para ver como funciona. Tudo depende também do tipo da máquina que você tem. A gente poderia pegar uma máquina um pouco melhor ali, se for o caso, dependendo do projeto.

Enfim, está chegando aqui a um minuto. Ele já vai disponibilizar aqui para a gente. Pronto. Passou. Conectando no workspace.

Então nós já temos aqui o nosso projeto disponível. Vamos ver agora se ele... E está vendo que ele dá a opção ali de qual workspace eu quero colocar? E ele vai abrir aqui agora a minha pasta.

E, se eu quiser fazer aqui um link para o desktop, abrir no VS Code Desktop, ele vai pedir permissão aqui e vai abrir uma nova aba. Então ele vai fazer aqui a conexão. Ele vai recarregar. E aquela extensão do Remote Containers, do DevContainer, vai ser utilizada para fazer a conexão lá na máquina.

Está aqui. Codespaces. Vai aparecer o projeto. É bem rápido, porque a máquina já está rodando lá. E aqui a gente vê que eu estou no Codespaces. Eu tenho aqui acesso às informações da máquina e etc. E eu consigo abrir o meu terminal. Estou abrindo tudo remoto.

Isso aqui você não precisa de Docker na sua máquina. Deixa aqui a boa vontade da internet abrir. Vou aguardar a paciência aqui da minha internet.

Pronto. Depois de eu ter apertado aqui o teclado várias vezes, agora eu tenho aqui a minha aplicação. Então aqui o contexto é um pouquinho diferente, porque eu não tenho acesso ao Docker que está rodando. Eu só tenho os containers que estão rodando.

Mas, uma vez que a gente colocou o arquivinho aqui do .env, vamos fazer aqui o npm start. Ele está dando aqui as extensões que ele não instalou ainda. E, se eu estivesse totalmente online, já apareceria lá um endereço para eu poder acessar.

Mas aqui eu posso colocar que eu quero acessar na minha máquina, instalando o Copilot. Então eu quero a porta 3000 com a 3000 aqui. Ele já faz esse forward com o localhost da sua máquina.

Vamos pegar aqui o localhost na porta 3000. Eu já consigo acessar aqui a minha aplicação. Vamos fazer aqui um teste com o banco de dados. Olha só, estou conectado no banco de dados que está rolando em um servidor com Docker que eu nem sei onde está, mas já está funcionando.

Inclusive, dá para a gente chegar aqui no port forward também, mudar a visibilidade para público. E ele gera esse endereço aqui. Vamos abrir aqui no browser. E pode ser que o endereço esteja querendo fazer alguma coisa com você. E aqui o teste DB funcionando também.

Tem uma outra dinâmica para poder desenvolver. Consigo liberar o endereço para que outras pessoas consigam testar. E tudo vai ficando aqui online. Mas eu uso a minha própria UI local para poder fazer o meu desenvolvimento.

Uma vez que estou com o DevContainer, ele já vai instalar todas as extensões e dar tudo que a gente precisa. E a questão é que justamente eu não sou obrigado a usar o GitHub Codespaces. Eu posso usar outros concorrentes também que estão utilizando esse DevContainer.

Mas tem também concorrentes que não utilizam o DevContainer e que dão uma dinâmica parecida. Mas o DevContainer é a ferramenta que melhor, no momento, se integra a containers. Não somente Docker, porque ela consegue trabalhar também com outros concorrentes do Docker.

Mas o DevContainer é altamente recomendado se você quer ter esse ambiente bacana. Você vai poder esquecer que você está usando Docker, fazer os commits dentro do seu container, ter a sua IDE enxergando o container. Isso não tem preço.

Porque senão, muitas vezes, dependendo até do ambiente da linguagem, isso pode ficar complicado.

Então fizemos aqui uma visão geral do DevContainer. Ficou bem bacana. E agora vamos para outras ideias. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, 10, beleza? Continuamos a nossa série aqui do nosso curso de Docker para desenvolvimento. Nós vamos falar de uma ferramenta fantástica criada pela GitHub, chamada de GitHub Codespaces, que nada mais é do que o VS Code funcionando numa máquina remota, ali do lá, aquele VS Code Server, disponibilizando para você o ambiente com containers. Então você pode alugar uma máquina com tanto de cores e memória para poder desenvolver o seu projeto sem que você tenha que hospedar isso na sua própria máquina. Uma vez que eu trabalho com containers, eu posso desenvolver remoto totalmente fora da minha máquina. Então o que nós vamos ter que fazer é pegar esse projeto com o docker-compose e jogar ele para um repositório ali do github.

**[00:52]** Eu não posso jogar o projeto dessa forma, porque para ele poder identificar o dev container, eu tenho que ter a pastinha dev container aqui na raiz. container aqui na raiz, tá? Então a gente vai fazer o seguinte aqui, eu vou entrar em mais exemplos, dev container com docker-compose, certo? Então aqui eu vou criar um git, esse vai ser provisório, depois eu vou remover, né? Aí eu faço um git add.git commit-m, vou colocar aqui um first commit, e vou criar aqui um novo repositório, vou colocar docker para desenvolvimento test. Aí eu mando esses arquivos para lá, aí que eu estou na main, né?

**[01:45]** Show de bola. Então tem esse projeto já lá. Agora eu venho aqui na parte de Codespaces. Você pode digitar Codespaces GitHub e vai acabar vindo aqui para GitHub barra Codespaces. Então, nós temos aqui vários templates para já criar o nosso ambiente de desenvolvimento. No final das contas, tudo vai ser DevContainer. Ele vai rodar ali um container Docker e vai entregar para você. Você pode não ter criado, mas tem um container rolando ali por trás. Então, eu vou aqui em New Codespace. Eu vou selecionar aqui o repositório Docker para desenvolvimento teste, que é o repositório que a gente tem.

**[02:32]** Aí ele vai identificar aqui a branch main já com o dev container configuration. Se ele não identificar esse dev container configuration, ele vai usar um container padrão dele. Você pode desenvolver ali, mas o container vem todo limpo. Então, se você não tiver isso aqui, tem alguma coisa errada. Então, vou marcar com o Docker Compose próprio, dev, aí tem a região que vai ficar a máquina e os recursos da máquina. Por padrão, uma máquina com dois cores de 8 até 32 GB, poxa, está bem legal né então vamos criar esse code space aqui e ele vai abrir uma instância do vs code online a gente vai ter um erro aqui exatamente porque quando ele for subir o docker compose não vai ter o env inclusive acho que tem o errinho aqui ele precisa daquele .env até bom acontecer esse erro pra não dar certo de primeira cadê depois ele acaba mostrando o erro também a gente acaba vendo aqui mas deixa ele terminar o processo o que ele vai fazer como mostrando o erro também, a gente acaba vendo aqui, mas deixa ele terminar o processo.

**[03:47]** O que ele vai fazer? Como ele deu erro, ele vai pegar um container base alpine e jogar o seu projeto ali para que você possa corrigir e tentar novamente. Esse processo aqui é padrão. Então, vai abrir aqui o projeto, já está conectando, então o container está levantado. Está vendo esse workspaces doc para desenvolvimento teste? Então ele está falando, opa, não consegui achar o workspace porque ele abriu no outro container. Então vamos abrir aqui o workspace que vai ser barra workspaces aí se eu colocar aqui depois eu quero, deixa eu adicionar essa partezinha aqui pra não perder ele vai jogar o projeto aqui, nosso projeto tá aqui tá vendo que eu consigo ver ali o dev container, ponto docker no API e etc.

**[04:48]** Mas vamos dar uma olhada aqui, sem fechar essa telinha, pra justamente se a gente consegue achar o probleminha aqui em relação ao env. Mas dá pra abrir depois também. Vamos dar um enter aqui. E aí ele vai reabrir agora nesse container básico. Aqui é o Codespaces, só falta abrir o projeto. Então o projeto foi aberto. só falta abrir o projeto, então o projeto foi aberto vamos ver aqui os logs ele está ativando algumas extensões então, deixa eu achar que é o lance do Envy aqui aqui justamente o Docker Compose Pad porque a gente colocou ele como obrigatório, né?

**[05:46]** Poderia ter colocado o required-false. Mas aí também não ia adiantar. E é a situação que acontece, né? Eu tenho aqui, na verdade, no common que está o required. Quando eu coloco assim, ele está required-true. Tá, então o que a gente vai fazer aqui? Eu vou chegar... Primeiro dar permissão aqui para ele. Para ele poder manipular o ClipBird. E agora eu vou criar o meu arquivo de Envy. Aí agora depende da sua internet, da velocidade da sua internet, que vai fazer com que a manipulação no browser seja rápida ou lenta. A gente tem aqui as variáveis, vou usar como exemplo isso aqui, vou jogar para cá.

**[06:36]** Então vou salvar esse arquivo, deixa ele salvar aqui. E agora, como se fosse o dev container, nós podemos fazer um rebuild, mas aí existem dois modos de rebuild, ele vai falar assim, olha, eu posso fazer um rebuild em que eu mantenho os seus arquivos, vai preservar o seu código e qualquer mudança, mas o full rebuild ele tenta fazer tudo do zero, isso aqui não vai dar certo, porque aí ele vai descartar esse env, então a gente vai fazer esse rebuild aqui, porque aí ele vai descartar esse Envy. Então a gente vai fazer esse rebuild aqui. Ele vai tentar iniciar o Docker Compose de novo, mantendo o Envy. E olha que legal, esse Envy está criado nesse projeto, mas ele não está no controle de versão, eu estou desenvolvendo online.

**[07:22]** É como se eu estivesse desenvolvendo ali quase no repositório do GitHub. Agora o procedimento aqui vai ser mais rápido, como ele já tinha criado as coisas. Também dentro do servidor a internet é bem mais rápida. Eu vou deixar o processo de rebuild para vocês verem como está funcionando aqui. Não vou cortar o vídeo. Estou fazendo algumas instalações. O pacote só. E aqui ele está pegando justamente a imagem do Node 22.8.0 E aqui agora depende da boa vontade dele Para poder fazer a finalização Demorou para aparecer, mas foi Inclusive esse resultado que tem aqui é antigo Vamos ver aqui o terminal Ele vai abrir o terminal lá naquela workspace ainda mas se a gente for para barra home, barra node, barra app temos o nosso projeto lá aí agora, se eu quisesse desenvolver aqui, vou colocar workspaces pra mudar, senão ele fica abrindo o terminal naquela parte ali é...

**[08:49]** eu acho que essa opção aqui ó eu vou mudar para é como a gente fez local lá se tivesse dado tudo certo de primeira, aí não teria que fazer isso aqui né pronto então é... eu vou dar um enter aqui. Na verdade eu não quero works, eu quero abrir a pasta na verdade. Abrir a preferência aqui. Barra home, barra node, barra app, barra.

**[09:44]** Agora sim. Ele vai fazer aqui o reset. E às vezes pode ter algum cache, alguma coisa que ele continua abrindo. Aí é só retentar até que ele... Faz aqui o full refresh. Para que o terminal abra bonitinho ali. Deixa ele ativar aqui as extensões e etc. É o que eu falei, né? A gente tenta fazer aqui a questão do workspace. Tá vendo que às vezes ele volta aqui pra pasta? Aí dá pra fazer o rebuild também, depois de colocar essa opção aqui. Coloquei ele, vamos fazer aqui o rebuild. Mas obviamente é muito melhor fazer o desenvolvimento no próprio VS Code Desktop, né? Muito melhor, porque no browser a gente está limitado, determinadas extensões não vão funcionar, ele até pega o seu perfil que você grava hoje na sua conta aí do GitHub ou da própria Microsoft, mas muitas coisas não vão poder ser habilitadas, né?

**[10:58]** O browser ainda é muito limitado, ele está subindo aqui de novo agora. Agora é bem mais rápido, né? Só o banco de dados ali que tem que ter a parte do health, então ele demora um pouquinho, porque senão o container web aqui, ele nem é iniciado, ele só foi criado, mas ele ainda não está iniciado. Ele demora aqui acho que uns um minuto, mais ou menos, para disponibilizar para a gente. Vou deixar todo esse processo pra ver como que funciona tudo depende também do tipo da máquina que você tem a gente poderia pegar uma máquina também um pouco melhor ali, se for o caso, dependendo do projeto enfim tá chegando aqui a a um minuto ele já vai disponibilizar aqui pra gente, pronto.

**[11:49]** Passou, beleza. Conectando no workspace, beleza. Então nós já temos aqui o nosso projeto disponível, vamos ver agora se ele... Aí tá vendo que ele dá a opção ali de qual workspace que eu quero colocar? Aí ele vai abrir aqui agora a minha pastinha, beleza, né? E aí se eu quiser fazer aqui um link para o desktop, abrir no VS Code Desktop, aí ele vai pedir permissão aqui e vai abrir uma nova abinha. Então ele vai fazer aqui a conexão, ele vai recarregar e aquela extensão do remote container que vai ser utilizada melhor, do dev container que vai ser utilizada para fazer a conexão lá na máquina então está aqui, code spaces vai aparecer o projeto porque é bem rápido que a máquina já está rodando lá e aqui a gente vê que eu estou no Codespaces.

**[12:46]** Eu tenho aqui acesso às informações da máquina e etc. E eu consigo abrir o meu terminal. Estou abrindo tudo remoto. Isso aqui você não precisa de docking na sua máquina. Deixa aqui a boa vontade da internet abrir. Vou aguardar a paciência aqui da minha internet. Pronto, depois de eu ter apertado aqui o teclado várias vezes, agora eu tenho aqui a minha aplicação. a minha aplicação. Então, aqui o contexto é um pouquinho diferente, porque eu não tenho acesso ao docker que está rodando, só tenho os containers que estão rodando. Mas, uma vez que a gente colocou o arquivinho aqui de env, vamos fazer aqui o npm start ele está dando aqui as extensões que ele não instalou ainda e aí se eu tivesse até online já apareceria lá um endereço para eu poder acessar mas aqui eu posso colocar que eu quero acessar na minha máquina, instalando o Co-Pilot.

**[14:10]** Então, eu quero a porta 3000 com a 3000 aqui. Ele já faz esse forward com o localhost da sua máquina. Então, vamos pegar aqui o localhost na porta 3000. Eu já consigo acessar aqui a minha aplicação. Vamos fazer aqui um teste com o banco de dados. Olha só, estou conectado no banco de dados que está rolando num servidor com o docker que eu nem sei aonde está, mas já está funcionando. Inclusive, dá para a gente poder chegar aqui no port forward também, mudar a visibilidade para público. E aí, ele gera esse endereço aqui. Então, vamos abrir aqui no browser.

**[15:00]** Aí, pode ser que o endereço esteja querendo fazer alguma coisa com você e aqui o teste DB funcionando também então tem uma outra dinâmica para poder desenvolver consigo liberar o endereço para que outras pessoas consigam testar e tudo vai ficando aqui online, mas eu uso a minha própria UI local para poder fazer o meu desenvolvimento uma vez que estou com o DevContainer, ele já vai instalar todas as extensões e dar tudo que a gente precisa. E a questão é que justamente eu não sou obrigado a usar o GitHub e o Codespaces. Eu posso usar outros concorrentes também que estão utilizando esse DevContainer, mas tem também concorrentes que não utilizam o DevContainer e que dão uma dinâmica parecida, mas o DevContainer é a ferramenta que melhor no momento se integra a containers, não somente Docker, que ela consegue trabalhar também com outros concorrentes do Docker.

**[15:57]** Mas DevContainer é altamente recomendado se você quer ter esse ambiente bacana. Você vai poder esquecer que você está usando o Docker, fazer os commits dentro do seu container, ter a sua ideia enxergando o container. Isso não tem preço. Porque senão, muitas vezes, dependendo até do ambiente que você tenha da linguagem, isso pode ficar complicado. Show de bola, pessoal. Então, fizemos aqui uma visão geral do DevContainer. Ficou bem bacana. E agora vamos para outras ideias. Então, é isso aí. E até a

---

← [Fazendo debug](../m06-vscode-e-devcontainer/f403-m06-a13-fazendo-debug.md) · [Integracao básica com Docker](../m07-integracao-com-outras-ide/f403-m07-a01-integracao-basica-com-docker.md) →
