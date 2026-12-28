---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Compose para desenvolvimento"
aula: 10
titulo: "Includes"
duracao: "05:30"
status: transcrita
conteudo_id: 14694
video_id: "2aa474da-1a33-4328-bf9b-5d3477c9389e"
temas: []
---

# Includes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Compose para desenvolvimento](f403-m04-compose-para-desenvolvimento.md)

← [Networks e host.docker.internal - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a09-networks-e-host-docker-internal-parte-2.md) · [Extends](../m04-compose-para-desenvolvimento/f403-m04-a11-extends.md) →

## Transcrição revisada pela plataforma

Continuando a nossa saga aqui no nosso curso de Docker para desenvolvimento, vamos pegar a situação que nós estávamos vendo nas últimas aulas em relação à aplicação Node e aquela outra aplicação externa, que é a nossa dependência, onde eu preciso fazer uma chamada HTTP para ela.

Tudo bem, nós conseguimos ver Network e host.docker.internal para poder simplificar a comunicação entre as duas aplicações. Mas, em um cenário em que todos os dias você precisa levantar essa aplicação, você precisa fazer um docker compose up na sua aplicação e na aplicação externa.

E, às vezes, não é só essa aplicação externa que você tem que levantar. Às vezes, tem vários outros Docker Compose. Então, imagina um cenário em que você tem que ficar levantando isso todo santo dia. Quantos erros não podem acontecer? Você acaba esquecendo alguma coisa, enfim. A gente vai perdendo um monte de tempo e isso acaba ficando meio complicado.

Existe um recurso, vou dizer que ele é relativamente novo, porque foi adicionado em 2023 no Docker Compose, chamado include. Na verdade, isso até demorou para vir. O pessoal da Docker podia ter incluído isso antes.

O include, não sei se você já mexeu com PHP, funciona igual aos includes que a gente fazia. Isso até existe hoje, você inclui um arquivo dentro de outro para carregar o que está dentro desse arquivo. E agora nós conseguimos fazer isso com os nossos Docker Compose.

Então, vamos aqui para a tela. A nossa aplicação Node depende do external API, que está aqui em cima. Então, eu posso colocar aqui um include: ./external-api/docker-compose.external-api.yaml, que é justamente o nome do arquivo.

Agora, quando a gente subir tudo, inclusive deixa eu parar tudo que a gente tem aqui, parar tudo aqui também, vai ficar muito simples. Toda vez que eu fizer um docker compose up na minha aplicação, ele vai subir também o external API.

Então, da minha pasta, eu não preciso entrar lá no external API. Eu consigo logar também nesse external API, se eu quiser. Consegui logar nele. Consigo controlar todos os containers em um lugar só. Então, ele já sobe tudo junto.

E aqui nós temos uma facilidade, porque antes esses dois containers estariam em redes diferentes, por estarem em Docker Compose diferentes. Mas agora eles estão na mesma rede. Assim, eu consigo voltar aquele host.docker.internal para o external API.

Eu vou deixar aqui, no momento, dado que a gente está fazendo isso, eu vou deixar o endereço como external-api e vamos rodar a nossa aplicação novamente. Então, npm start, localhost na porta 3000 barra external-api. Está aí funcionando normalmente.

Eu consigo organizar no meu Docker Compose outras dependências que eu tenho. E, às vezes, pode até ter um cenário, inclusive a gente tem mostrado isso muito nos eventos da Imersão Full Cycle, que é criar um Docker Compose mestre para apontar para vários diferentes.

Porque acaba que, na imersão, nós temos vários microsserviços. Eu tenho micro 1, micro 2 e etc. Eu acabo criando aqui um docker-compose geralzão e ele tem apenas o include. Isso é perfeitamente possível. Ele aponta lá para ./micro-1/docker-compose, ./micro-2/docker-compose, e assim por diante.

É possível fazer isso também. Eu não sou obrigado a ter tudo declarado em um único service.

Nós temos isso aqui, que facilita demais a vida. E você pode usar conforme for necessário. Às vezes você não quer que, sempre quando você for rodar o seu Docker Compose, tenha que levantar o serviço. É só em determinados momentos. Enfim, aí você escolhe como você vai fazer. A questão é que esse recurso existe e ele facilita demais.

Agora, a gente tem que tomar o devido cuidado, porque, na hora que ele faz o include, se tiver algum container cujas configurações entrem em conflito com o que você está puxando, ele vai dar erro também. Então, garanta que o que você está importando tenha essas devidas diferenças.

Então, a gente volta para esse cenário aqui, que seria bem mais rápido, mas aquela regra do host.docker.internal continua. Porque, muitas vezes, a gente não usa o include, a aplicação não está rodando necessariamente no container, está rodando no localhost da nossa máquina.

Então, a gente vai agregando os conhecimentos aqui, mas é um recurso muito poderoso que existe no Docker Compose. 

Então, vamos seguir a nossa saga. É isso, e até a próxima.

## Transcrição

**[00:00]** Salve, beleza? Continuando a nossa saga aqui, o nosso curso de Docker para desenvolvimento, vamos pegar a situação que nós estávamos vendo nas últimas aulas em relação ali à aplicação Node e aquela outra aplicação externa que é nossa dependência, eu preciso fazer uma chamada HTTP para ela. Tudo bem, nós conseguimos ver Network e Host Docker interna para poder simplificar a comunicação entre as duas aplicações. Mas num cenário em que todos os dias você precisa levantar essa aplicação, você precisa fazer um docker compose up na sua aplicação e na aplicação externa. E às vezes não é só essa aplicação externa que você tem que levantar, às vezes tem vários outros docker compose. Então imagina um cenário que você tem que levantar, às vezes tem vários outros Docker Compose.

**[00:45]** Então, imagina um cenário que você tem que ficar levantando isso todo santo dia. Quantos erros não podem acontecer, você está esquecendo alguma coisa, enfim. A gente vai perdendo um monte de tempo e aí ficando meio complicado. Então, existe um recurso, vou falar que ele é relativamente novo, porque ele foi adicionado em 2023 no Docker Compose, chamado de include. Na verdade, isso aqui até demorou para vir. O pessoal da Docker podia ter incluído isso antes. O include, não sei se você já mexeu com PHP, ele vai funcionar igual a gente fazia os includes. Isso até existe hoje, mas você inclui em outro arquivo ali, enfim, para poder carregar o que está dentro desse arquivo. Então, nós conseguimos fazer isso com os nossos Docker Compose.

**[01:32]** Então, vamos aqui para a tela. A nossa aplicação Node depende aqui do external API, que está aqui em cima. Então, eu posso colocar aqui um include dois pontos, ponto barra external API, barra docker compose, ponto external, traço API, ponto yaml. Que é justamente o nome do arquivo aqui. Então agora quando a gente subir tudo, inclusive deixa eu parar tudo que a gente tem aqui parar tudo aqui também, agora vai ficar muito simples toda vez que eu fizer um docker compose na minha aplicação ele vai subir também o external API, tá aqui tá, então aqui da minha pasta, não preciso entrar lá no external API, eu consigo logar também nesse external API, se eu quiser.

**[02:34]** Consegui logar nele. Consigo controlar todos os containers num lugar só. Então, ele já sobe. E aqui nós temos uma facilidade, porque antes esses dois containers estariam em redes diferentes por estarem em Docker Compose diferentes, mas agora eles estão na mesma rede, então eu consigo voltar aquele host do Docker interno para o externo API. Então eu vou deixar aqui no momento, dado que a gente está fazendo isso, eu vou deixar o endereço aqui como external API e vamos rodar aqui a nossa aplicação novamente, então npm start aí localhost na porta 3000 barra externo API.

**[03:29]** Está aí funcionando normalmente. Então eu consigo organizar no meu Docker Compose outras dependências que eu tenho. E às vezes pode até ter um cenário, inclusive a gente tem mostrado isso muito nos eventos da imersão full cycle, que é criar um Docker Compose mestre ali para poder apontar para vários diferentes. Porque acaba que na imersão nós temos vários microserviços, eu tenho micro 1, micro 2 e etc. micro um, micro dois e etc, eu acabo criando aqui um docker-compose geralzão e ele tem apenas o include, isso é perfeitamente possível ele aponta lá para a barra, micro um, barra, docker-compose e é bom enfim, é possível fazer isso aqui também, não sou obrigado a ter um service, né?

**[04:25]** Então nós temos, isso aqui facilita demais a vida, né? Aí você pode usar conforme for necessário. Às vezes você não quer que sempre quando você vai rodar o seu Docker Compose tenha que levantar o serviço, é só em determinados momentos, enfim, aí você escolhe como você vai fazer. A questão é que esse recurso existe e ele facilita demais. Agora, a gente tem que tomar o devido cuidado, porque na hora que ele faz o include, se tiver algum container que as configurações aqui entram em conflito com o que você está puxando, ele dá erro também. Então, garanta que o que você está importando tem essas devidas diferenças. Então, a gente volta para esse cenário aqui que seria bem mais rápido mas aquela regra do host do Docker internal continua porque muitas vezes a gente não usa o include, a aplicação não está rodando necessariamente no container, está rodando no local host da nossa máquina, então a gente vai agregando os conhecimentos aqui, mas é um recurso muito poderoso que tem aí no Docker Compose.

**[05:26]** Show de bola, pessoal. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Networks e host.docker.internal - parte 2](../m04-compose-para-desenvolvimento/f403-m04-a09-networks-e-host-docker-internal-parte-2.md) · [Extends](../m04-compose-para-desenvolvimento/f403-m04-a11-extends.md) →
