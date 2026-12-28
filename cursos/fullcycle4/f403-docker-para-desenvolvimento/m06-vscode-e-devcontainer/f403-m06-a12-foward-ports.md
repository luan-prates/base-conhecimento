---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "VSCode e Devcontainer"
aula: 12
titulo: "Foward ports"
duracao: "04:15"
status: transcrita
conteudo_id: 14721
video_id: "4aacee39-6ab8-4d3a-9b4f-57694901cdc5"
temas: []
---

# Foward ports

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [VSCode e Devcontainer](f403-m06-vscode-e-devcontainer.md)

← [Lidando com múltiplos ambientes e profiles](../m06-vscode-e-devcontainer/f403-m06-a11-lidando-com-multiplos-ambientes-e-profiles.md) · [Fazendo debug](../m06-vscode-e-devcontainer/f403-m06-a13-fazendo-debug.md) →

## Transcrição revisada pela plataforma

Continuamos a nossa saga aqui no nosso curso de Docker para desenvolvimento. Nós vamos agora trabalhar com o conceito de forward ports.

Vamos aqui para o VS Code. A gente já sabe que, para que eu acesse uma aplicação que está rodando em uma porta lá no container, eu tenho que fazer o bind com a porta da minha máquina. No caso dessa aplicação Node aqui, eu estou fazendo o bind com a porta 3000. Tem lá o Nginx também, que roda na porta 4000.

A gente não tinha feito esse teste ainda. Vamos fazer aqui então o npm start. E eu vou pegar aqui, pode ser essa aba mesmo. Coloca o host na porta 3000. E um teste DB. Que eu consegui comunicar. 

Obviamente, eu vou querer sempre especificar as portas. Essa aqui é outra... Se eu tiver as coisas que eu estou abertas ali, sim, o DevContainer. Eu vou querer sempre especificar as portas para que eu possa me comunicar.

Aqui na aba Ports, nós conseguimos ver esse bind que já está feito por conta da configuração do Docker. Mas o DevContainer permite que você faça um bind dinâmico. Isso é muito legal.

Vamos supor que, muitas vezes, você está testando alguma coisa no seu container e você quer rodar alguma coisa em uma outra porta. Você quer expor, às vezes, essa aplicação em uma outra porta. O que você teria que fazer? Parar o container e rodar novamente, para que ele atualize as informações conforme o manifesto ali do YAML. Mas a gente não precisa fazer isso.

Aqui na aba Ports, nós vamos adicionar a porta dentro do container que eu quero vigiar. Vou mudar aqui, vou colocar 8000, e ele jogou aqui para cima. Posso tanto mudar a porta de novo como mudar essa aqui que eu vou acessar na minha máquina. Então vai ser 5001, para ter uma mudança aqui.

Então está vendo que ele colocou aqui que é uma mudança definida pelo usuário. Eu não tive que fazer nada. Essas mudanças são dinâmicas, são possíveis de acontecer. Eu vou acessar aqui na porta 5001.

E eu esqueci de fazer uma coisa. Aqui eu tenho que colocar 8000. Agora foi. Então posso acessar aqui o teste DB. Enfim.

E, a qualquer momento que eu quiser tirar esse bind, eu tiro. Eu não vou conseguir acessar mais. Ele vai mostrar um erro agora. Eu consigo fazer esses binds dinâmicos. Isso aqui é muito bom.

Por exemplo, quando eu estou utilizando o banco de dados, eu posso chegar... Vai que, às vezes, a minha configuração do MySQL, deixa eu ver qual que é o DB aqui, esse aqui. Eu faço um Attach in New Window. E eu poderia colocar aqui uma porta para poder apontar para 3306. Se eu já estou apontando para 3306, já está ok, eu já poderia comunicar.

Mas é aquela situação. Não tenho nenhuma porta ali com o bind. Eu faço o bind aqui e conecto com o que eu quiser. Enfim.

Então, esse forward ports é muito legal, e você pode apagar e fazer quantas vezes você quiser. E, uma vez que você fechou, por exemplo, eu fechei esse VS Code aqui, ele para com esse bind. Ele só fica ativo enquanto você está com a IDE em aberto.

Vamos seguir a nossa saga. É isso. E até a próxima.

## Transcrição

**[00:00]** Salve, Deus, beleza? Continuamos a nossa saga aqui no nosso curso de Docker para desenvolvimento. Nós vamos agora trabalhar com o conceito de forward ports. Vamos aqui para o VS Code. A gente já sabe que para que eu acesse uma aplicação que está rodando em uma porta lá no container, eu tenho que fazer o bind com a porta da minha máquina. Então, no caso dessa aplicação Node aqui, eu estou fazendo o bind com a porta 3000, tem lá o Nginx também que roda na porta 4000. A gente não tinha feito esse teste ainda, vamos fazer aqui então o npm start, aí eu vou pegar aqui, pode ser essa aba mesmo, Coloca o host na porta 3000.

**[00:48]** E um teste DB. Que eu consegui comunicar. Beleza. Obviamente eu vou querer sempre especificar as portas. Essa aqui é outra... Se eu tiver as coisas que eu estou aberta ali, sim, o dev container. Eu vou querer sempre especificar as portas para que eu possa me comunicar. Aqui na aba Ports, nós conseguimos ver esse bind que já está feito por conta da configuração do dock. Mas o DevContainer permite que você faça um bind dinâmico. Isso é muito legal. Vamos supor que muitas vezes você está testando alguma coisa no seu container e aí você quer rodar alguma coisa numa outra porta, você quer expor às vezes essa aplicação numa outra porta, o que você teria que fazer? Parar o container e rodar novamente para que ele atualize as informações conforme o manifesto aqui do YAML. Mas a gente não precisa fazer isso. Então aqui na aba Portes, nós vamos adicionar a porta dentro do container que eu quero vigiar, vou mudar aqui, vou colocar 8000 e aí ele jogou aqui pra cima. Posso tanto mudar a porta de novo como mudar essa aqui que eu vou acessar na minha máquina. Então vai ser 5001 pra ter uma mudança aqui, né? Então tá vendo que ele colocou aqui que é uma mudança definida pelo usuário.

**[02:08]** Então eu não tive que fazer nada, essas mudanças são dinâmicas, são possíveis de acontecer. Então eu vou acessar aqui na porta 5001. E eu esqueci de fazer uma coisa, né? Aqui eu tenho que colocar 8000. Agora foi. Então posso acessar aqui o teste DB. Enfim. E a qualquer momento que eu quiser tirar esse bind Eu tiro Eu não vou conseguir acessar mais Ele vai mostrar um erro agora Então eu consigo fazer esses binds dinâmicos Isso aqui é muito bom Por exemplo, quando eu estou utilizando o banco de dados Eu posso chegar Vai que às vezes a minha configuração do MySQL, deixa eu ver qual que é o DB aqui, esse aqui, eu faço uma teste em new window, e aí eu poderia colocar aqui uma porta para poder apontar para 3306, se eu já estou apontando para 3306 já está ok, eu já poderia comunicar, mas é aquela situação, não tenho nenhuma porta ali com o bind, eu faço o bind aqui e conecto com o que eu quiser, enfim então, esse forward

**[03:50]** ports é muito legal e você pode apagar e fazer quantas vezes você quiser e uma vez que você fechou por exemplo, eu fechei esse VS Code aqui, ele para com esse bind, né? Ele só fica ativo enquanto você está com a ideia em aberto. Maravilha, pessoal. Então, vamos seguir a nossa saga. É isso aí. E até a próxima.

---

← [Lidando com múltiplos ambientes e profiles](../m06-vscode-e-devcontainer/f403-m06-a11-lidando-com-multiplos-ambientes-e-profiles.md) · [Fazendo debug](../m06-vscode-e-devcontainer/f403-m06-a13-fazendo-debug.md) →
