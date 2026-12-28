---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Comandos no dia a dia"
aula: 5
titulo: "Logando no container com usuário root"
duracao: "02:55"
status: transcrita
conteudo_id: 14706
video_id: "0be220b4-9e7e-4c65-9f0b-5a4dc3d0c1fe"
temas: []
---

# Logando no container com usuário root

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Comandos no dia a dia](f403-m05-comandos-no-dia-a-dia.md)

← [Docker compose build](../m05-comandos-no-dia-a-dia/f403-m05-a04-docker-compose-build.md) · [Docker compose config](../m05-comandos-no-dia-a-dia/f403-m05-a06-docker-compose-config.md) →

## Transcrição revisada pela plataforma

Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos usar aquele comando exec com docker-compose e usando o usuário root. Mas a gente precisa entender o contexto disso. Isso vai da boa prática que a gente está utilizando em não criar um Dockerfile, principalmente para desenvolvimento, usando o usuário root. Nós vamos sempre trabalhar limitados para poder estar acostumados com isso e ser mais seguros também.

Inclusive, aquela outra imagem que eu criei com mais exemplos aqui com o Nest, ela também está especificando o usuário node. Então, em um cenário em que, às vezes, você está fazendo a execução da sua aplicação, faz ali o docker-compose, vamos fazer com o -d agora, e você pensa assim: poxa, eu tenho que instalar alguma coisa dentro do meu container.

A gente não vai ficar mudando o Dockerfile toda hora, isso aqui não vai ser produtivo. Às vezes você precisa só fazer algum teste, alguma mudança ali. Você precisa do usuário root. Pode-se passar aqui o -u root, pode ficar tudo juntinho aqui, como pode ficar separado. Eu estou acostumado a digitar tudo junto.

E você coloca não só o bash, mas você pode executar qualquer comando que você queira para poder fazer alguma coisa aqui que o usuário root teria que ser atribuído ali como padrão. Então, dessa forma aqui, o que eu esqueci de passar é o web1, que é o container que eu quero entrar.

Então, olha quem está aqui agora como usuário. Eu posso fazer aqui um update, se eu quiser. Por exemplo, instalar, acho que o wget. O wget não vem nessas imagens. Ah, eu quero fazer um install, coisa que eu não conseguiria fazer com o meu usuário padrão. Quero fazer um wget. Às vezes eu instalo alguma coisa como o iputils, para ter ali, eu acho que é o ping.

Enfim, poderia instalar. Na verdade, acho que não é, eu não lembro o nome da ferramenta. Você pode fazer qualquer coisa que for necessária no root, e o seu container continua rodando. Se você tiver logado em um outro terminal com o usuário padrão, não tem problema nenhum.

Se você fizer aqui a instalação em outro terminal com o usuário padrão, não tem problema nenhum. Se você fizer aqui a instalação do wget, o wget aqui já vai estar disponível para esse usuário. Então, isso é muito comum.

Vamos sempre colocar a exceção de usar o usuário root. Ele nunca vai ser o padrão. A gente sempre vai tentar não usá-lo, mas a qualquer momento você pode logar aqui com o usuário root ou qualquer outro usuário que você queira para poder testar qualquer coisa, e isso é muito importante ali no dia a dia do nosso desenvolvimento.

Então, vamos seguir a nossa saga. É isso e até a próxima.

## Transcrição

**[00:00]** Salve, 10 beleza? Continuamos a passar aqui o nosso curso de Docker para desenvolvimento. Agora nós vamos usar aquele comando exec com docker-compose e usando o usuário root. Mas a gente precisa entender o contexto disso. Isso vai da boa prática que a gente está utilizando em não criar um docker file principalmente para desenvolvimento usando usuário root. Nós vamos sempre trabalhar limitados para poder estar acostumados com isso e ser mais seguros também. Inclusive aquela outra imagem que eu criei com mais exemplos aqui com o nest, ela também está especificando usuário node. Então num cenário em que às vezes você está fazendo a execução da sua aplicação, faz ali o docker-compose, vamos fazer com menos D agora, e aí você pensa assim, poxa, eu tenho que instalar alguma coisa dentro do meu container.

**[01:00]** A gente não vai ficar mudando o docker-file toda hora, isso aqui não vai ser produtivo, às vezes você precisa só fazer algum teste, alguma mudança ali. Você precisa do usuário root, pode-se passar aqui o "-root", pode ficar tudo juntinho aqui, como pode ficar separado, eu estou acostumado a digitar tudo junto. E aí você coloca não só o bash, mas você pode executar qualquer comando que você queira para poder fazer alguma coisa aqui que o usuário root teria que ser atribuído ali como padrão. Então, dessa forma aqui, o que eu esqueci de passar é o web1, que é o container que eu quero entrar. Então, olha quem está aqui agora como usuário. Então, eu posso fazer aqui um update, se eu quiser por exemplo instalar acho que o wget eu não tenho, wget não vem nessas imagens, ah eu quero fazer um install, coisa que eu não conseguiria fazer com o meu usuário padrão, quero fazer um wget, às vezes eu instalo alguma coisa como o API Utils Tools, para ter ali, eu acho que é o ping, né?

**[02:08]** Enfim, poderia instalar, na verdade, acho que não é, eu não lembro o nome da ferramenta, você pode fazer qualquer coisa que for necessária no root, e o seu container continua rodando, se você tiver logado em um outro terminal com usuário padrão, não tem problema nenhum, tá? Se você fizer aqui a inst outro terminal com usuário padrão, não tem problema nenhum. Se você fizer aqui a instalação do wget, o wget aqui já vai estar disponível para esse usuário. Então, isso é muito comum. Vamos sempre colocar a exceção de usar o usuário root. Ele nunca vai ser o padrão. A gente sempre vai tentar não usá-lo, mas a qualquer momento você pode logar aqui com o usuário root ou qualquer outro usuário que você queira pra poder testar qualquer coisa, e isso é muito importante ali no dia a dia do nosso desenvolvimento maravilha pessoal, então vamos seguir a nossa saga, é isso aí e até a próxima

---

← [Docker compose build](../m05-comandos-no-dia-a-dia/f403-m05-a04-docker-compose-build.md) · [Docker compose config](../m05-comandos-no-dia-a-dia/f403-m05-a06-docker-compose-config.md) →
