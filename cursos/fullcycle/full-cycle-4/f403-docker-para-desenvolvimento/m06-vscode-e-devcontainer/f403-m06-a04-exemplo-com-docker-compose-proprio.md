---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 4
titulo: "Exemplo com Docker Compose proprio"
duracao: "12:30"
status: transcrita
conteudo_id: 14713
video_id: "53c10f30-8cc8-48f3-877a-dbc287194a2f"
temas: []
---

# Exemplo com Docker Compose proprio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Exemplo com Dockerfile proprio](../m06-vscode-e-devcontainer/f403-m06-a03-exemplo-com-dockerfile-proprio.md) · [Arquitetura do DevContainer](../m06-vscode-e-devcontainer/f403-m06-a05-arquitetura-do-devcontainer.md) →

## Transcrição revisada pela plataforma

Continuamos essa saga aqui no nosso curso de Docker para desenvolvimento. Agora vamos ver um exemplo com o Docker Compose propriamente dito. Então, bora aqui para o VS Code.

Nós fizemos, na última aula, com o Dockerfile. Foi bem interessante os desafios que nós encontramos. Então, agora vamos fazer com o Docker Compose. Vou colocar mais uma pastinha aqui. A ideia vai ser a mesma que a gente fez com o Dockerfile, porém vão ser mais arquivos que nós devemos copiar.

Então, vou copiar esse package.json aqui. Vamos copiar o watch. Até é importante já lembrar aqui novamente, agora que a gente está nesse capítulo, no momento nós não temos nenhuma compatibilidade do modo watch do docker-compose com o dev container. Eu vou falar um pouquinho mais sobre isso, mas a gente já vai avisando.

Eu vou copiar esses arquivos todos aqui, o command também, e aqui. Acho que é tudo isso, apesar de que, na verdade, não é só isso aqui não. Tem que copiar aquela parte do VS Code lá com os terminais. Eu não vou copiar, mas aqui essa parte do Docker tem que copiar.

Até tem um volume aqui. Deixa eu fazer uma coisa antes. sudo rm -rf no mysql-data, senão vou acabar copiando coisa que não devia aqui. Então, copio aqui e venho para cá. Então tem o Docker, a source, variável de ambiente, beleza.

Então, o arquivo que eu vou jogar no momento vai ser esse dev.yml, porque ele gere o ambiente para a gente. Vamos fazer aqui o mesmo comando, Open Folder in Container. E eu vou apontar aqui para mais exemplos, DevContainer, Docker Compose.

Para você ver, isso é mais simples, porque você não… Às vezes você pode ter um projeto que, inclusive eu vou falar sobre isso, você pode às vezes querer desenvolver múltiplas perspectivas. Vai ser um assunto das próximas aulas também. Mas quando você for fazer o exemplo, vai ser mais simples.

Aí ele identificou todos os Docker Composes que eu tenho: o common, o dev, o variety, o test e o watch. Então eu vou selecionar esse aqui. E ele vai perguntar qual vai ser o serviço que você vai desenvolver. Você tem que escolher um. No caso nosso, vai ser o web1.

E ele pergunta lá sobre ferramentas que devem ser instaladas. Depende da stack. Eu não quero nada disso. Então deixa ele reiniciar aqui.

Ele criou aqui o dev container e ele morreu. O que aconteceu com ele? Ele criou o dev container e morreu. Vamos abrir aqui novamente. Mais exemplos, DevContainer, Docker Compose. Pronto. Ele simplesmente se negou a trabalhar.

E ele deu aqui um erro. Vamos ver o que aconteceu. Ele deu um erro porque o nosso external API. Então, deixa eu voltar aqui para o meu projeto. Faltou copiar isso. Sempre falta um detalhe. Mas é bom a gente ver os erros acontecendo ali, porque esses erros vão acontecer, acontecem sempre. A gente precisa saber resolver.

O external API tinha faltado também. Open Folder in Container, mais exemplos, DevContainer, Docker Compose.

Deu outro erro. Ele está chiando aqui ainda comigo sobre esse… se foi o external API de novo. Ele não conseguiu achar o… pior que não copiou o Dockerfile. Não copiou o Dockerfile. Pior que não copiei mesmo.

Vou voltar lá de novo. Aqui faltou o Dockerfile de dev.

Então, Open Folder in Container, com Docker Compose. Vamos ver aqui o terminal. Ele passou ali da parte. Está vendo que ele está executando o docker-compose e o que ele está esperando aqui é o db. O db demora um pouquinho para poder iniciar.

Inclusive esse db não tem como olhar aqui até que ele fique disponível ali. Ele tem que passar dessa parte, pelo menos. Ele está subindo o external API, que está com include, web1 e o db.

Pronto. Ele agarrou um pouco. É a primeira vez que ele está executando, mas subiu.

Então eu tenho toda a perspectiva somente aqui do meu projeto, mesma coisa que eu tive na aula anterior. E aqui eu vou ter o Bash também. E ele faz aquele compartilhamento com o workspace que ele acaba criando, com a pastinha.

Se eu voltar a um diretório aqui, está vendo que eu consigo acessar as outras pastas? Se eu voltar a um diretório, e eu estou lá na raiz aqui do Linux.

Aqui vai ser um pouco mais simples. Ele acaba criando um outro Docker Compose replicando o serviço que nós vamos trabalhar. Então, aqui no DevContainer ele vai colocar o que foi especificado e o Docker Compose dele, que é esse aqui que está sem o -a. É fácil de ver a diferença.

Ele faz essa replicação porque ele quer criar lá o volume bonitinho para poder apontar para o workspace. E ele coloca o command com um sleep infinito. Aqui já fica claro que ele está sobrescrevendo.

Eu não preciso chegar aqui e fazer o override do command igual a false. Então, a gente pode chegar aqui e fazer o seguinte: eu paro isso aqui. Eu não preciso, porque eu quero que o meu start.sh execute. Nesse caso aqui, o start é completamente subtraído.

Em termos aqui do nosso volume, eu posso colocar /home/node/app, o cached que a gente usou na última aula. E aqui é importante justamente para que a gente não tenha essa necessidade de fazer a sincronia ali na hora para o host.

O que interessa é que eu faça a modificação ali no container e já vá testando. Se ele demorar algum tempinho, não tem problema nenhum. Mas isso acaba sendo, normalmente, bem rápido também.

Aqui, a gente vai colocar ponto para normalizar o caminho. Então, esse volume vai acabar sobrescrevendo o que está aqui no common. Ele vai acabar sobrescrevendo o que está aqui no common, porque quando eu tenho essa mescla, teve aqui a colisão de duas informações iguais. Então, essa aqui que vem depois vai acabar sobrescrevendo.

O nosso start tem que ser executado. A gente viu que o node_modules não aconteceu e eu tenho que mudar aqui o workspace. Eu não preciso fazer aquele workspaceMount, porque já tem o próprio volume que já tem essa configuração.

Aqui ele coloca lá aquela workspace, ${localWorkspaceFolder}, que é a pastinha que ele pega ali com o nome, que é a raiz do projeto que está sendo executado aqui. Aqui vira /home/node/app.

Então, como eu fiz essa modificação aqui, inclusive fiz ali no Docker Compose, vamos fazer o rebuild. Rebuild também não vai demorar, porque a gente não mudou nada de imagem e tal.

E ele dá a mesma mensagem. Isso aqui já é categórico. Então vamos lá para /home/node/app. E, quando eu selecionar aqui, ele vai insistindo com o workspace. Eu tiro ela. Ele sempre insiste com essa workspace.

E ele compartilhou aqui o projeto novamente. Eu não tenho o Git aqui. Ele fica enchendo a paciência por conta de extensão. Então temos aqui a nossa configuração.

Quando eu abrir o terminal, estou aqui com todos os arquivos e o node_modules já está presente. Vamos fazer um inspect. Esse aqui que eu estou rodando, qual deles é esse aqui?

Vou fazer aqui o inspect. Está aqui os argumentos. Não, esse aqui é o external API, achei. E o mount que ele vai ter… cadê a parte dos mounts? Tem essa configuração aqui que é…

Ele sempre acaba fazendo isso por conta do VS Code. E aqui o que a gente tinha colocado. Tem esses dois mounts aqui.

Então pronto. Agora eu tenho meu ambiente para poder executar o meu trabalho. Fazer aqui um node -v.

Nesse nosso caso, ele não está rodando com profile. Inclusive o próprio dev container ainda não tem uma integração com profiles. Tem como a gente fazer ou forçar ele rodar os containers. Depois a gente vai ver isso.

Mas eu tenho aqui os meus containers. Então já pronto, esse ambiente aqui já seria bem melhor do que ficar fazendo os comandos. Imagina você poder fazer aqui o split de terminal já bonitinho, executar todos os seus comandos. Você esquece que está trabalhando com container.

Com Docker Compose fica melhor ainda. Ele sobe tudo de uma vez e fica fácil de reabrir o projeto. Porque se você abrir o projeto no modo normal, você faz aquele Open Folder in Container, ou você pode abrir os recentes. E quando você vê DevContainer, você já sabe que é.

A gente vai, na próxima aula, fazer uns ajustes básicos para conseguir identificar melhor, mas você já pode abrir direto.

E eu quero lembrar o que eu já tinha falado também sobre a questão do Close Remote Connection. Você faz um Close Remote Connection, os containers não são finalizados ali na hora. Eles demoram um pouquinho.

Então, às vezes você quer finalizar por algum motivo, quer levantar alguma outra coisa que vai usar a mesma porta. Lembre-se de parar esses containers antes. Você pode usar o próprio Docker Desktop, os comandos do Docker, e assim vai ficando bem mais fácil.

Agora o que a gente vai se concentrar aqui é ir avançando nesse DevContainer, se aprofundando mais e organizando essa questão de profiles, variáveis de ambiente e outras coisas também, como terminal, para que a gente tenha um ambiente melhor ainda.

Mas a gente já vê ali a facilidade que ele provê. 

Vamos continuar essa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos essa saga aqui no nosso curso de Docker para desenvolvimento. Agora vamos ver um exemplo com o Docker Compose próprio. Então, bora aqui para o VS Code. Nós fizemos na última aula aí com o Docker File, foi bem interessante os desafios que nós encontramos. Então, agora vamos fazer com o Docker Compose. Vou colocar mais uma pastinha aqui. Então, a ideia vai ser a mesma que a gente fez com o Dockerfile, porém vão ser mais arquivos que nós devemos copiar. Então, vou copiar esse package.json aqui. Vamos copiar o watch, até é importante já lembrar aqui novamente, agora que a gente está nesse capítulo, no momento nós não temos nenhuma compatibilidade do modo watch do docker-compose com o dev-container.

**[00:48]** Eu vou falar um pouquinho mais sobre isso, mas a gente já vai avisando. Eu vou copiar esses arquivos todos aqui, o command também, e aqui. Acho que é tudo isso apesar de que na verdade não é só isso aqui não, tem que copiar tem aquela parte do VS Code lá com os terminais, eu não vou copiar, mas aqui essa parte do Docker tem que copiar então até tem um volume aqui, né deixa eu fazer uma coisa antes sudo rm-rf no mysql data se não, vou acabar copiando coisa que não devia aqui, então, copio aqui e vem pra cá, tá, então tem a docker, a source, variável de ambiente, beleza. Então, o arquivo que eu vou jogar no momento vai ser esse dev.eml porque ele gere o ambiente pra gente.

**[02:00]** Então, vamos fazer aqui o mesmo comando, open folder container, aí eu vou apontar aqui para mais exemplos, DevContainer, ConductCompose, para você ver, isso é mais simples, que você não... Às vezes você pode ter um projeto que, inclusive eu vou falar sobre isso, você pode às vezes querer desenvolver múltiplas perspectivas, vai ser um assunto das próximas aulas também. Mas quando você for fazer o exemplo vai ser mais simples. Aí ele identificou todos os Docker Composers que eu tenho. O Common, o Dev, o Variety, o Test e o Watch. Então eu vou selecionar esse aqui. Aí ele vai perguntar qual vai ser o serviço que você vai desenvolver. Você tem que escolher um. No caso nosso vai ser o serviço que você vai desenvolver. Você tem que escolher um.

**[02:46]** No caso nosso vai ser o Web1. E aí ele pergunta lá sobre ferramentas que devem ser instaladas, depende da bot, eu não quero nada disso. Então deixa ele reiniciar aqui. Ele criou aqui o dev container e ele morreu. O que aconteceu com ele? Ele criou o dev container e morreu. Vamos abrir aqui novamente, mais exemplos, dev container, docker compose pronto ele simplesmente se negou a trabalhar aí ele deu aqui um erro, vamos ver o que aconteceu ele deu um erro porque o nosso ah, o star external API, né?

**[03:45]** Então, deixa eu voltar aqui para o meu projeto. Faltou copiar isso, né? Sempre falta um detalhezinho. Mas é bom a gente ver os erros acontecendo ali, porque esses erros vão acontecer, acontecem sempre. A gente precisa saber resolver. Então, o external API tinha faltado também. Então, vamos lá. OpenFolding container, mais exemplos, Dev Container, Docker Compose. Então, deu outro erro. Ele está chiando aqui ainda comigo sobre esse... Se foi o Stern API de novo. Ele não conseguiu achar o...

**[04:36]** Pior que não copiou o Dockerfile. Não copiou o Dockerfile. Pior que não copiei mesmo. Então, vou voltar lá de novo. Então, aqui faltou o docker file de dev. Beleza. Então, open folder container. Com docker compose. com docker-compose e vamos ver aqui o terminal, ele passou ali da parte tá vendo que ele tá executando o docker-compose e qual que ele tá esperando aqui é o db, o d DB demora um pouquinho para poder iniciar.

**[05:33]** Inclusive esse DB, não tem como olhar aqui até que ele fique disponível ali. Ele tem que passar dessa parte, pelo menos. Ele está subindo o externo API Que está com include, web1 e o db Pronto Ele agarrou um pouquinho É a primeira vez que ele está executando Mas subiu Então eu tenho toda a perspectiva somente aqui do meu projeto Mesma coisa que eu tive na aula anterior E aqui eu vou ter o Bash também Aí ele faz aquele compartilhamento com coisa que eu tive na aula anterior, e aqui eu vou ter o bash também. Aí ele faz aquele compartilhamento com o workspace que ele acaba criando, com a pastinha. Se eu voltar um diretório aqui, está vendo que eu consigo acessar as outras pastas?

**[06:19]** Se eu voltar um diretório, aí eu estou lá na raiz aqui do Linux. Aqui vai ser um pouco mais simples. Ele acaba criando um outro Docker Compose replicando o serviço que nós vamos trabalhar. Então, aqui no DevContainer, ele vai colocar o que foi especificado e o Docker Compose dele, que é esse aqui que está sem o a é fácil de ver a diferença então ele faz essa replicação porque ele quer criar lá o volume bonitinho para poder apontar para o workspace e ele coloca o command com um sleep infinite, aqui já fica claro que ele está sobrescrevendo, eu não preciso chegar aqui e fazer o override do command lá igual a false, né?

**[07:09]** Então, a gente pode chegar aqui e fazer o seguinte, ó, eu paro isso aqui, eu não preciso, porque eu quero que o meu start sh execute, nesse caso aqui o start é completamente subtraído, né? Em termos aqui do nosso volume, eu posso colocar bar home, bar nodeode, barra app, o cached, que a gente usou na última aula e aqui é importante justamente para que a gente não tenha essa necessidade de fazer a sincronia ali na hora para o host. O que interessa é que eu faça a modificação ali no container e já vá testando, se ele demorar algum tempinho, não tem problema nenhum. Mas isso acaba sendo, normalmente, bem rápido também. Aqui, pessoal, a gente vai colocar ponto para normalizar o caminho.

**[07:56]** Então, esse volume vai acabar sobrescrevendo o que está aqui no common. ele vai acabar sobrescrevendo o que está aqui no common porque quando eu tenho essa mescla teve aqui a colisão de duas informações iguais então essa aqui que vem depois vai acabar sobrescrevendo. Então o nosso start tem que ser executado, a gente viu que a NodeModius não aconteceu e eu tenho que mudar aqui o workspace, eu não preciso fazer aquele workspace mount, porque já tem o próprio volume que já tem essa configuração. Aqui ele coloca lá aquela workspace barra, um local workspace, folder base, que é a pastinha que ele pega ali com o nome, que é a raiz do projeto que está sendo executado aqui.

**[08:42]** Então aqui vira, home App. Show de bola. Então, como eu fiz essa modificação aqui, inclusive fiz ali no Docker Compose, vamos fazer o rebuild. Rebuild também não vai demorar, porque a gente não mudou nada de imagem e tal. Aí ele dá a mesma mensagenzinha. Isso aqui já é categórico. Então vamos lá para barra Home, barra Node, barra App, aí quando eu selecionar aqui ele vai insistindo com o workspace, eu tiro ela, ele sempre insiste com essa workspace e aí ele compartilhou aqui o projeto novamente, eu não tenho o git aqui, ele fica enchendo a paciência por conta de extensão então temos aqui a nossa configuração. Quando eu abrir o terminal, beleza, estou aqui com todos os arquivos e a NodeMod já está presente.

**[09:30]** Vamos fazer um inspect. Esse aqui que eu estou rodando, qual deles que é esse aqui? Vou fazer aqui o inspect, está aqui os argumentos, não esse aqui é o external API, achei E o mount que ele vai ter, cadê a parte dos mounts? Tem essa configuração aqui que é...

**[10:18]** Ele sempre acaba fazendo isso por conta do VS Code E aqui O que a gente tinha colocado tem esses dois modos aqui então pronto agora eu tenho meu ambiente para poder executar o meu trabalho fazer aqui um node-v então nesse nosso caso ele não está rodando com profile inclusive o próprio dev container não tem ainda uma integração com profile tem como a gente fazer ou forçar ele rodar os containers depois a gente vai ver isso, mas eu tenho aqui os meus containers então já pronto esse ambiente aqui já seria bem melhor do que ficar fazendo os comandos, imagina você pode fazer aqui o split de terminal já bonitinho, executar todos os seus comandos você esquece que você está trabalhando com container, com do você pode fazer aqui o split de terminal, já bonitinho, executar todos os seus comandos.

**[11:08]** Você esquece que você está trabalhando com container, né? Com Docker Compose fica melhor ainda, ele sobe tudo de uma vez e fica fácil de reabrir o projeto, porque se você abrir o projeto no modo normal, você faz aquele open folder em container, né? Você faz lá o open folder em container, ou você pode abrir os recentes, e quando você vê dev container, né? Você faz lá o open folder container, ou você pode abrir os recentes, e quando você vê dev container, você já sabe que é. A gente vai na próxima aula fazer uns ajustes básicos pra conseguir identificar melhor, mas aí você já pode abrir direto, né? E eu quero lembrar o que eu já tinha falado também sobre a questão do close remote connection. Você faz um close Remote Connection, os containers não são quicados ali na hora, eles demoram um pouquinho, então às vezes você quer quicar por algum motivo, quer levantar alguma outra coisa que vai usar a mesma porta, então lembre-se de parar esses containers antes aí, você pode usar o próprio Docker Desktop, os comandos do Docker, e assim vai ficando bem mais fácil.

**[12:06]** Show de bola, pessoal. Agora, o que a gente vai se concentrar aqui é ir avançando nesse DevContent, se aprofundando mais e organizando essa questão de profile, variáveis de ambiente e outras coisas também como terminal para que a gente tenha um ambiente melhor ainda. Mas a gente já vê ali a facilidade que ele provém. Então vamos continuar essa saga, é isso aí, e até a próxima.

---

← [Exemplo com Dockerfile proprio](../m06-vscode-e-devcontainer/f403-m06-a03-exemplo-com-dockerfile-proprio.md) · [Arquitetura do DevContainer](../m06-vscode-e-devcontainer/f403-m06-a05-arquitetura-do-devcontainer.md) →
