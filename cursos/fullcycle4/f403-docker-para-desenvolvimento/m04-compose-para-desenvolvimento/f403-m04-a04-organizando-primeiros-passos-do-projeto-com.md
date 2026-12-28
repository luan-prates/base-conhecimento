---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 4
titulo: "Organizando primeiros passos do projeto com Docker Compose"
duracao: "05:32"
status: transcrita
conteudo_id: 14688
video_id: "4fe161e2-fa7c-4983-9fac-7ff75c621aca"
temas: []
---

# Organizando primeiros passos do projeto com Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [CMD e Entrypoint no Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a03-cmd-e-entrypoint-no-docker-compose.md) · [Definição de argumentos](../m04-compose-para-desenvolvimento/f403-m04-a05-definicao-de-argumentos.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora eu quero mostrar para vocês o projeto que vai ser desenvolvido. Vocês já viram que é uma aplicação Node, mas nós vamos subir um pequeno projetinho com o Node usando o Express para servir uma API. Não é nada sofisticado; isto aqui não é um curso de desenvolvimento, estamos focados apenas em Docker, mas eu gostaria que vocês entendessem o contexto.

Eu adicionei aqui um banco de dados, também como um container que nós vamos utilizar na nossa aplicação web, apenas pegando uma SQL versão específica, e aqui vem até um detalhe, aproveitando que eu lembrei da imagem do MySQL. Muitas vezes pode-se deixar apenas "MySQL" ou utilizar "latest". Isto não é muito adequado, pois a "latest" no momento pode ser a versão 8.0.50, mas se for publicada a versão 60 e você solicitar que o container seja criado do zero, ele pegará essa última. E, sempre que estivermos trabalhando com a nossa aplicação, utilizamos uma versão específica de algum componente. Portanto, defina a versão de forma adequada para evitar problemas.

Tenho aqui o meu banco de dados com a senha do meu usuário root e um banco de dados padrão que será criado. Eu não pretendo conectar e testar isso exatamente nesta aula, mas vamos rodar o nosso exemplo. Mas vou rodar um docker-compose up e devo sempre lembrar de rodar apontando para o arquivo. Inclusive, aqui eu tinha feito, na última aula, a mudança, e eu apaguei e não fiz o build novamente. Ele está apontando para o Node-V; portanto, é necessário executar com o "--build", pois retornei o meu Dockerfile anterior. Assim, ele subiu o banco de dados, pois essa imagem estava na minha máquina, e aqui o Node já está totalmente com as bibliotecas, na verdade, somente o Express está instalado, e ele rodou o "tail -f /dev/null". Assim, entro no webbash; é importante que se passe o "-f", caso contrário o arquivo não será encontrado e eu não conseguirei fazer login.

Eu realizei o login dentro do container. Há uma biblioteca que precisarei na minha aplicação. Ela terá apenas este index.js na source. Em seguida, há a chamada do Express, que se inicia, possui uma rota de Hello World, uma rota para chamar uma API externa — que iremos experimentar algumas coisas — e, para conectar ao banco de dados, há a biblioteca MySQL 2, que eu já a deixarei instalada. Isso ocorre de forma bastante rápida. Agora, o meu Docker JSON, ou melhor, o meu package JSON, está com a versão do MySQL 2, que é utilizada para conectar. Aqui, estamos utilizando variáveis de ambiente, que é outro aspecto que iremos abordar.

Mas vamos rodar aqui um index source, index.js. Ele está escutando na porta 8000; posso até abri-lo com o simple browser, sem trocar de tela, em[ http://localhost](http://localhost/) na porta 3000; ele deverá exibir um Hello World, e os outros endereços não serão testados, pois, pelo menos, deveria exibir um Hello World. Ao abrir, não exibirá, claro, porque não fiz o compartilhamento de porta, então o compartilhamento deverá ser configurado. É evidente que, sem o compartilhamento, não funcionaria.

Vamos interromper os containers e reiniciá-los. Podemos também criar um script para facilitar a execução quando necessário. Já há um exemplo definido anteriormente; portanto, criarei um script chamado "start" que aponte para "node source index.js".

Em seguida, acessamos o container com "docker-compose exec web bash" e executamos "npm start".

Posteriormente, testamos a aplicação no navegador. A aplicação está funcionando na porta 3000. Adicionalmente, existem duas rotas: a rota "teste db", que realiza operações no banco de dados sem retornar resultados, e outra que corresponde a um endpoint externo. Este último apresentará erro, pois o endereço não está configurado, ocasionando um carregamento contínuo.

Dessa forma, a aplicação está operando, permitindo a experimentação de suas funcionalidades. Trata-se de uma aplicação simples, e por esse motivo não pretendo focar em JavaScript, embora esta linguagem seja utilizada como exemplo. A biblioteca necessária já está instalada, a configuração inicial foi estabelecida e a porta já está definida.

Prosseguimos, então, com nossa jornada.

## Transcrição

**[00:00]** Salve, beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora eu quero mostrar para vocês o projeto que vai ser desenvolvido. Vocês já viram que é uma aplicação Node, mas nós vamos subir um pequeno projetinho com o Node usando o Express para servir ali uma API. É nada sofisticado, isso aqui não é um curso de desenvolvimento, a gente está focado apenas em Docker, mas eu queria que vocês entendessem aqui o contexto. de desenvolvimento, a gente está focado apenas em Docker, mas eu queria que vocês entendessem aqui o contexto. Então, eu adicionei aqui um banco de dados, também como um container que nós vamos utilizar aqui na nossa aplicação web, apenas pegando aqui uma SQL versão específica, e aqui vem até um detalhe, aproveitando que eu lembrei da imagem aqui do MySQL, muitas vezes a gente pode deixar apenas aqui MySQL ou colocar latest. Isso aqui não é muito legal, tá? Porque a latest no momento pode ser a versão lá 8.0.50, mas se for publicado a versão 60 e você pedir pra ele poder criar o container do zero, ele vai pegar essa última.

**[01:07]** E sempre quando a gente está trabalhando com a nossa aplicação ali, você vai usar uma versão específica de alguma coisa. Então, já coloque a versão free e ela para poder evitar problema. Então, eu tenho aqui o meu banco de dados com a senha do meu usuário root e um banco de dados padrão que vai ser criado. Eu não quero conectar e testar isso exatamente nessa aula, mas vamos rodar aqui o nosso exemplo. Então, vou rodar um docker-compose-up e eu tenho que sempre lembrar de rodar apontando para o arquivo. Inclusive aqui eu tinha feito na última aula a mudança E eu apaguei e não fiz o build novamente Ele está apontando ali para o Node-V, né?

**[01:53]** Então tem que fazer aqui com o "-build", porque eu voltei o meu Dockerfile que era Então ele subiu aqui o banco de dados, porque inclusive essa imagem estava na minha máquina E aqui já está com o Node totalmente com as bibliotecas, na verdade só o Express que está instalado, e ele rodou ali o tail-f barra dev barra null, né, então eu vou entrar aqui no webbash aí é importante, né, que a gente sempre passa aqui com o "-f", porque senão ele não vai conseguir achar o arquivo e eu não vou conseguir logar. Então eu loguei lá dentro do container. Tem uma lib que eu vou precisar aqui dentro da minha aplicação. Ela vai ter apenas esse index.js aqui na source.

**[02:41]** Aí aqui tem a chamada do express, inicia-se o Express, ele tem uma rota de Hello World Tem uma rota pra poder chamar uma API externa Que nós vamos brincar com algumas coisas sobre isso E pra poder conectar no banco de dados Pra poder conectar no banco de dados Tem essa lib de MySQL 2 Que eu já vou deixá-la instalada aqui É bem rápido também Então agora o meu Docker JSON, ou melhor, o meu package JSON, ele está com a versão aqui do MySQL 2, que é usada para poder conectar. Aqui a gente está usando variáveis de ambiente, que vai ser outra coisa também que a gente vai trabalhar. Mas vamos rodar aqui um index source, index.js. Ele está listando ali na porta 8000, eu posso até abrir com o simple browser aqui sem trocar de tela, http://localhost na porta 3000, ele vai mostrar aqui um hello world e os outros endereços eu não vou nem testar, pelo menos deveria mostrar um hello world aqui, né.

**[03:47]** testar, pelo menos deveria mostrar um Hello World aqui. Vamos abrir, ah, não vai mostrar claro porque eu não fiz o compartilhamento de porta, então já vamos deixar o compartilhamento aqui pronto. É óbvio que não ia funcionar. Então vamos parar aqui os containers, vou rodar de novo, aí eu posso até criar aqui inclusive um scripts, para poder ficar fácil a execução disso quando for necessário, então eu faço aqui, na verdade já tem ali em cima, então eu vou criar aqui um start, aí eu vou apontar para node source index.js. Pronto. Então agora a gente loga novamente com o exec webbash e faz um npm start. Pronto. E agora vamos testar aqui no browser.

**[04:36]** Então nós temos a nossa aplicação funcionando aqui na porta 3000. Eu tenho também outras duas rotas. O teste db que vai aplicar o banco de dados não vai retornar resultado nenhum, e tem uma outra aqui que é o endpoint externo, esse aqui também, ele vai dar erro porque a gente não tem esse endereço, não tem isso aqui funcionando também vai ficar aqui carregando eternamente onde eu estou com o mouse enfim, então nós temos aqui a nossa aplicação já funcionando, para a gente poder brincar com algumas coisas. É uma aplicação muito simples, por isso que eu falei que eu não quero focar aqui em JavaScript, apesar de usar essa linguagem como exemplo. Já temos a nossa lib instalada, e já temos essa configuração inicial, e até acrescentando já a porta aqui.

**[05:26]** Então pessoal, vamos continuando a nossa saga, é isso aí e até a próxima.

---

← [CMD e Entrypoint no Docker Compose](../m04-compose-para-desenvolvimento/f403-m04-a03-cmd-e-entrypoint-no-docker-compose.md) · [Definição de argumentos](../m04-compose-para-desenvolvimento/f403-m04-a05-definicao-de-argumentos.md) →
