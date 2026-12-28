---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 11
titulo: "Lidando com múltiplos ambientes e profiles"
duracao: "11:00"
status: transcrita
conteudo_id: 14720
video_id: "525bea50-9756-44b0-ad9b-53f0a565ae77"
temas: []
---

# Lidando com múltiplos ambientes e profiles

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Abrir novos devcontainers do serviço atual](../m06-vscode-e-devcontainer/f403-m06-a10-abrir-novos-devcontainers-do-servico-atual.md) · [Foward ports](../m06-vscode-e-devcontainer/f403-m06-a12-foward-ports.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa saga aqui no nosso curso de Docker para desenvolvimento. Agora nós vamos falar de um assunto que vai interessar muita gente. Eu tenho certeza de que muitas pessoas têm esses problemas para poder trabalhar em múltiplos ambientes, ou às vezes você tem monorepos e quer organizar isso dentro do seu DevContainer.

A gente vai falar aqui de perfis, e não só de perfis ligados ao Docker Compose, mas de múltiplos ambientes que você possa, às vezes, rodar na sua aplicação.

Vamos começar por uma coisa que a gente já aprendeu no capítulo anterior, que são aqueles profiles. Então, para já fazer aqui um disclaimer. O DevContainer, no momento em que eu estou gravando esse vídeo, e assim, eu venho acompanhando isso sempre, inclusive tem uma issue lá no repositório do DevContainer que eu fico observando. Você marca lá como watch. Ela não tem tido movimentação. Eu acredito que, se tiver suporte, vai acabar tendo movimentação nessa issue, porque ela ainda não foi encerrada, ela está aberta.

Não temos suporte a profiles, um suporte nativo. O que a gente tem que fazer é usar os próprios recursos do Docker Compose. Quando ele rodar, ele vai rodar com o perfil padrão. Nesse caso aqui, ele vai levantar o web, o web2 não, o Nginx não, vai levantar o banco de dados, PHP e MyAdmin não. Então, somente o web, DB e o external API.

E, se eu quiser trabalhar com os perfis do Docker Compose, na verdade, vão ter duas formas de a gente fazer isso. A primeira delas a gente já viu no capítulo anterior. Quando é rodado ali um Docker Compose, por padrão, ele vê se tem um .env ali na raiz e ele puxa as variáveis padrão. Eu posso fazer isso aqui, COMPOSE_PROFILES. Vamos fazer aqui o rebuild novamente.

O DevContainer em si não se preocupa, ele só pega o que é para poder rodar do Docker Compose. Aqui em cima a gente já... na verdade, ele mostrou tanta coisa que... mas eu já consegui captar. Eu já perdi aqui, vamos fazer a vistoria, como diria o outro, no Docker Desktop. Olha os containers que eu tenho aqui. O phpMyAdmin e o Nginx também estão aqui. Então eu já consegui fazer essa execução.

O que eu tenho que tomar cuidado, por exemplo, quando eu quiser voltar para o meu perfil habitual. Vamos supor que eu quero voltar para o meu perfil habitual e faço o rebuild aqui. E ele vai subir os containers. Também vai ser rápido. Ele já está executando de novo aqui. Estou aqui com a minha aplicação de novo.

Então, observe o que a gente tem aqui de containers. Eu estou lá com o Nginx e com o phpMyAdmin ainda. Está aqui. Quando eu faço esse rebuild, que eu deveria rodar menos containers, ele não vai parar os outros containers que estavam rodando com outro perfil.

A gente precisa, pelo menos aqui, fazer um stop, por questão de boa prática. Obviamente isso vai fazer com que o VS Code apite aqui para mim. Ele vai falar aqui, perdi comunicação lá com o container, justamente essa mensagem daqui. Então eu posso reconectar. E ele vai subir somente os containers desse perfil.

Vamos aguardar ele subir aqui novamente. Então, aqui nós só temos os três containers novamente. A dinâmica de mudança seria essa. Eu consigo mudar via env, fica fácil de fazer a mudança.

A outra forma é utilizando o próprio devcontainer.json. Nós temos uma instrução chamada runServices. Nós podemos passar aqui que eu quero rodar web, web2, vai colocar o DB, que é dependência, mas vou colocar aí o Nginx e o phpMyAdmin. E aqui em cima eu tenho que colocar uma vírgula para não quebrar o JSON. E essa vírgula aqui não precisa. Então pronto.

Vamos fazer aqui o rebuild novamente. E ali ele vai fazer o up especificando cada serviço. Vamos aguardar. Já estou com a tela aqui do Docker Desktop. Está aqui o Nginx e o phpMyAdmin também.

Isso aqui não seria muito usual, porque imagina, você vai ficar mudando isso aqui sempre. Mas é só saber que é possível fazer isso.

Mas aí que vem um outro recurso, que ele é relativamente... ele não é tão novo assim, mas não é antigo. Isso eu achei muito legal quando a Microsoft adicionou, que é justamente a possibilidade de você criar múltiplos perfis dentro do DevContainer.

Então vamos criar aqui uma pastinha dev. E eu posso pegar esses arquivos e jogar para cá. E eu tenho que tomar cuidado, porque uma vez que eu fiz essa mudança aqui, no caso do Dockerfile de dev, eu tenho que voltar mais um diretório. Porque eu estou colocando dentro de um, então eu tenho que voltar mais um.

E vamos supor que eu tenha aqui um teste. Eu tenho um outro ambiente aqui que vai ser para os meus testes. E aqui no meu devcontainer.json, eu passo aqui teste, e aqui eu posso colocar nesse aqui -test e nesse aqui -dev.

Agora vai ter uma diferença na hora que a gente for rodar isso aqui. Eu vou voltar para o modo normal, lá para o meu WSL, porém eu quero que ele saia aqui desse DevContainer. Já estava com ele aberto aqui.

Vamos fazer agora o seguinte. Open Folder in Container. E eu tenho que abrir mais exemplos, DevContainer, com Docker Compose, e agora eu vou dar Enter. E ele vai perguntar para mim qual dos dois eu quero abrir.

Agora eu posso abrir múltiplos ambientes. Vamos começar aqui pelo dev. O dev não mudou nada, só vai mudar um nomezinho aqui no final das contas. Vai mudar o nome aqui no final das contas. Mas, claro, que tenho que tirar aquele runServices de lá também. Senão vai ficar ruim.

Ele veio abrir, foi bem rápido. Então vamos tirar esse runServices. Eu vou deixar comentado, só para lembrar que a gente acabou utilizando isso aqui.

Aqui também fica comentado. Se eu passar o mouse aqui em cima, com o Docker Compose próprio, -dev. Eu tenho esses múltiplos ambientes e eu posso fazer aqui a mudança.

Tem DevContainer. Eu posso... Tem a parte aqui que eu vou... Inclusive dá até para adicionar essas configurações via essa opção aqui. Eu tenho a opção Switch Container. Eu posso mudar para o teste, por exemplo, se eu quiser.

Eu venho para cá, vou fazer o switch para teste. Ele vai subir aqui novamente. Vamos dar uma olhada aqui no Docker Desktop. Vamos ver se ele subiu certinho aqui. Então ele já subiu certinho.

E aqui eu começo a ganhar algumas vantagens, porque eu consigo ainda ter um outro Docker Compose para poder fazer outras configurações necessárias. Posso adicionar outras extensões para o meu ambiente de teste, outras features e outras configurações que a gente tem aqui também.

Nós temos várias outras configurações. Inclusive, se eu quiser, às vezes, depois que ele acabou de criar ali o container, eu posso executar alguma coisa, um pré-comando, para poder processar algo que eu necessite.

Você pode criar quantos perfis você quiser. Eu não aceito subperfis, é só dessa forma aqui. E para alguns cenários que você possa ter, eu prefiro sempre trabalhar dessa forma: dev, test, prod, e os profiles trabalhar com variáveis de ambiente.

Mas se você quiser, às vezes, criar algo assim, dev-nginx, aí você replica o devcontainer.json, vai lá e faz o seu runServices para poder suprir a falta de profiles, para você não ter que mudar o seu .env.

Você pode trabalhar de forma diversa aqui, mas às vezes pode complicar. Também, quando eu acabo tendo múltiplos ambientes, pode ficar às vezes difícil de manter, porque eu tenho esses arquivos aqui e eu sempre fico, às vezes, duplicando as coisas.

E em breve a gente vai ter uma extensão também desses arquivos. Eu já vi que está sendo trabalhado. Não sei quando vai ser lançado. Mas quando a gente puder fazer um extends vai ser muito bom. Provavelmente vai ser algo tipo, sei lá, eu passo aqui um extends. Inclusive isso tem no próprio TypeScript. Eu posso fazer extends de um outro test-config.json.

Mas, enfim, aí eu consigo ter esses múltiplos ambientes e executar de uma vez a minha aplicação sem ter que ficar rodando os comandos. Fica fácil para poder trocar. E aí você pode ir organizando tudo bonitinho com seus Docker Composes separados e integrados com o VS Code.

Isso aqui é fantástico. Então isso aqui, inclusive, é a dúvida de muita gente, se tinha como fazer isso.

Vamos seguir a nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, beleza? Continuamos a nossa saga aqui no nosso curso de Docker para desenvolvimento. Agora nós vamos falar de um assunto que vai interessar muita gente. Eu tenho certeza que muitas pessoas têm esses problemas para poder trabalhar em múltiplos ambientes ou às vezes você tem monorrepos e você quer organizar isso dentro do seu dev container. A gente vai falar aqui de perfis, e não só de perfis ligados ao Docker Compose, mas de múltiplos ambientes que você possa, às vezes, rodar na sua aplicação. Vamos começar por uma coisa que a gente já aprendeu no capítulo anterior, que são aqueles profiles. Então, para já fazer aqui um disclaimer. O DevContainer, no momento que eu estou gravando esse vídeo, e assim, eu venho acompanhando isso sempre, inclusive tem uma issue lá no repositório do DevContainer que eu fico observando ela, você marca lá como watch, ela não tem tido movimentação, eu acredito que se tiver suporte, vai acabar tendo movimentação nessa issue, que ela ainda não foi encerrada, ela está aberta, não temos suporte a profiles, um suporte nativo.

**[01:08]** O que a gente tem que fazer é usar os próprios recursos do Docker Compose. Então, quando ele rodar, ele vai rodar com o perfil padrão. Então, nesse caso aqui, ele vai levantar o web, o web2 não, o Nginx não, vai levantar o banco de dados, PHP e MyAdmin não. Então, somente o web, DB e o external API. Aí, se eu quiser trabalhar com os perfis do Docker Compose, na verdade, vão ter duas formas de a gente fazer isso. A primeira delas, a gente já viu no capítulo anterior, quando é rodado ali um Docker Compose, por padrão, ele vê se tem um env ali na raiz e ele puxa as variáveis padrões. Então eu posso fazer isso aqui, ó, compose-profiles, vamos fazer aqui o rebuild novamente. O dev-container em si ele não se preocupa, ele só pega o que é para poder rodar do Docker Compose.

**[02:11]** Aqui em cima a gente já... na verdade ele mostrou tanta coisa que... mas eu já consegui captar. Eu já perdi aqui, vamos fazer a vist vistoria como diria o outro no docker desktop olha os containers que eu tenho aqui, php-medmin o nginx também está aqui então eu já consegui fazer essa execução o que eu tenho que tomar cuidado por exemplo, quando eu quisesse voltar para o meu perfil habitual vamos supor eu quero voltar para o meu perfil habitual e faço o rebuild aqui. Aí ele vai subir os containers. Também vai ser rápido.

**[03:02]** Ele já está executando de novo aqui. Beleza, estou aqui com a minha aplicação de novo Então, olha só o que a gente tem aqui de containers Eu estou lá com o Indynex e com o PHP MyAdmin ainda Está aqui, né? Então, quando eu faço esse rebuild que eu deveria rodar menos containers Ele não vai parar os outros containers que estavam rodando com outro perfil, né? Então a gente precisa pelo menos aqui fazer um stop por questão de boa prática, né? Obviamente isso vai fazer com que o VS Code apite aqui pra mim, ele vai falar aqui, opa, perdi comunicação lá com o container, justamente essa mensagenzinha daqui. Beleza, então eu posso reconectar, aí ele vai subir somente os containers desse perfil.

**[03:53]** Então vamos aguardar ele subir aqui novamente, beleza, né? Então, aqui nós só temos os três containers novamente. Então a dinâmica de mudança seria essa. Eu consigo mudar via Envy, fica fácil de fazer a mudança. A outra forma é utilizando o próprio DevContainerJSON. Nós temos uma instrução chamada de RunServices. Nós podemos passar aqui, que eu quero rodar web web um web 2 vai colocar o db que essa é dependência mas vou colocar aí o endnex e php myadmin php myadmin aí phpMyAdmin.

**[04:48]** Aí aqui em cima eu tenho que colocar uma vírgula para não quebrar o JSON. E essa vírgula aqui não precisa. Então pronto, né? Vamos fazer aqui o rebuild novamente. E ali ele vai fazer o up especificando cada serviço. Vamos aguardar. Já estou com a tela aqui do... Do Arc, tá aqui o Nginx e o phpMyAdmin também. Isso aqui não seria muito usual, porque imagina, você vai ficar mudando isso aqui sempre, mas é só saber que é possível fazer isso. Mas aí que vem um outro recurso que ele é relativamente, ele não é tão novo assim, mas não é antigo. Isso eu achei muito legal quando a Microsoft adicionou, que é justamente a possibilidade de você criar múltiplos perfis dentro do DevContainer.

**[05:42]** Então, vamos criar aqui uma pastinha Dev, aí eu posso pegar esses arquivos e jogar para cá. Aí eu tenho que tomar cuidado, porque uma vez que eu fiz essa mudança aqui, aí no caso do Dockerfile de dev, eu tenho que voltar mais um diretório, né? Porque eu estou colocando dentro de um, então eu tenho que voltar mais um. Aí vamos supor que eu tenha aqui um teste, né? Eu tenho um outro ambiente aqui que vai ser para os meus testes. Aí aqui no meu dev container JSON, eu passo aqui teste, e aqui eu posso colocar nesse aqui traço teste, e nesse aqui traço dev. Então agora vai ter uma diferença na hora que a gente for rodar isso aqui. Eu vou voltar pro modo normal lá pro meu WSL, porém eu quero que ele saia aqui desse dev container. Já tava com ele aberto aqui, ó. Então vamos fazer agora o seguinte, ó.

**[06:43]** Open Folding Container, aí eu tenho que abrir mais exemplos, dev container, condocter compose, e agora eu vou dar enter. Aí ele vai perguntar para mim qual dos dois que eu quero abrir, então agora eu posso abrir múltiplos ambientes, vamos começar aqui pelo dev, o dev não mudou nada, só vai mudar um nomezinho aqui no final das contas, né? vai mudar o nomezinho aqui, no final das contas, né? Mas, claro que eu tenho que tirar aquele Run Services de lá também, né? Senão vai ficar ruim. Ele veio abrir o que é bem rapidinho, então vamos tirar esse Run Services. Eu vou deixar comentado, só para lembrar que a gente acabou utilizando isso aqui. Então, aqui também fica comentado, se eu passar um mousezinho aqui em cima, com o docker-compose próprio, traço o dev. Então eu tenho esses múltiplos ambientes e eu posso fazer aqui a mudança. Dev container, eu posso... tem DevContainer.

**[07:47]** Eu posso... Tem a parte aqui que eu vou... Inclusive dá até para adicionar essas configurações via essa opção aqui. Eu tenho a opção SwitchContainer. Eu posso mudar para o teste, por exemplo, se eu quiser. Então eu venho para cá. vou fazer o switch para teste. Ele vai subir aqui novamente. Vamos dar uma olhada aqui no... ...Docker Desktop. Vamos ver se ele subiu certinho aqui, então ele já subiu certinho e aqui eu começo a ganhar algumas vantagens, porque eu consigo ainda ter um outro docker compose para poder fazer outras configurações necessárias, posso adicionar outras extensões para o meu ambiente de teste, outras features e outras configurações que a gente tem aqui também.

**[08:53]** Nós temos várias outras configurações, inclusive se eu quiser, às vezes, depois que ele acabou de criar ali o container, eu posso executar alguma coisa, um pré-comando para poder processar algo que eu necessite. Então, você pode criar quantos perfis você quiser, é só, eu não aceito sub-perfis, é só dessa forma aqui. E para alguns cenários que você possa ter, eu prefiro sempre trabalhar dessa forma, dev, test, prod e os perfis trabalhar com variáveis de ambiente mas se você quiser, às vezes, criar algo assim dev enginex aí você replica o dev container json vai lá e faz o seu run server para poder suprir a falta de profiles, para você não ter que mudar o seu .env.

**[09:51]** Então, você pode trabalhar de forma diversa aqui, mas às vezes pode complicar. Também, quando eu acabo tendo múltiplos ambientes, pode ficar às vezes difícil de manter, porque eu tenho esses arquivos aqui que eu sempre fico às vezes duplicando as coisas e em breve a gente vai ter uma extensão também desses arquivos eu já vi que está sendo trabalhado, não sei quando vai ser lançado mas quando a gente puder fazer um extends vai ser muito bom provavelmente vai ser algo tipo, sei lá eu passo aqui um extends inclusive isso tem no próprio TypeScript, né? Eu posso fazer extends de um outro test-config.json. Mas, enfim, aí eu consigo ter esses múltiplos ambientes e executar de uma vez a minha aplicação sem ter que ficar rodando os comandos. Fica fácil pra poder trocar.

**[10:44]** E aí você pode ir organizando tudo bonitinho com seus Docker Composers separados e integrado com o VS Code. Isso aqui é fantástico, então, isso aqui inclusive é a dúvida de muita gente se tinha como fazer isso. Maravilha, pessoal, então vamos seguir a nossa saga, é isso aí e até a próxima.

---

← [Abrir novos devcontainers do serviço atual](../m06-vscode-e-devcontainer/f403-m06-a10-abrir-novos-devcontainers-do-servico-atual.md) · [Foward ports](../m06-vscode-e-devcontainer/f403-m06-a12-foward-ports.md) →
