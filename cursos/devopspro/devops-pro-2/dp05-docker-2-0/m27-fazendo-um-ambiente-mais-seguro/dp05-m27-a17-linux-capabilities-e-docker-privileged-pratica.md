---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 17
titulo: "Linux Capabilities e Docker Privileged - Prática"
duracao: "05:38"
status: transcrita
conteudo_id: 608
video_id: "ff45bc2f-976e-4847-be08-672725f22e4c"
temas: []
---

# Linux Capabilities e Docker Privileged - Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Linux Capabilities e Docker Privileged - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a16-linux-capabilities-e-docker-privileged-introducao.md) · [Imagens Distroless Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a18-imagens-distroless-introducao.md) →

## Transcrição

**[00:00]** Vamos lá, para o nosso exemplo aqui, eu vou criar um container, vou entrar em modo interativo nele e vou tentar montar um diretório. Vamos ver o que vai acontecer. Eu aqui estou com o meu Docker executando aqui nenhum container. Opa, menos S não, menos A, certo? E eu vou criar aqui um container. Docker container run run menos it vou utilizar aqui a imagem do Ubuntu, que o exemplo aqui vai ser simples, opa, botei aqui a barra Ubuntu, e aí sim eu vou botar aqui, ó, barra bin, barra bash, né, e ele vai pegar aqui a imagem e a gente vai habilitar aqui o terminal pra poder trabalhar aqui no exemplo.

**[00:45]** Beleza, lá, criei. Agora, o que eu vou fazer? Eu vou fazer uma execução aqui de um comando para montar um diretório aqui. Eu vou montar o diretório barra etc no barra mount. É uma operação bem simples. Para isso, eu vou executar aqui mount-o bind vou botar aqui barra etc barra mnt. Executo. Ah, permissão negada. E aí você repara que mesmo estando como usuário root no meu container, eu não tenho aqui a permissão para executar essa operação. Por que isso? Porque aqui eu sou o usuário root do meu container.

**[01:31]** Eu estou no contexto do meu container. E o container, a gente sabe que ele isola o processo, isola ali a network, isola o usuário, e eu também posso isolar as capabilities. Então, por isso que mesmo como usuário root aqui, eu não consigo executar essa operação. Então, para conseguir executar essa operação realmente, eu vou ter que adicionar a capability na hora de criar o meu container, porque aí, na hora que eu isolo o meu processo, eu amplio também as capacidades desse processo ou eu posso executar em modo privilegiado e aí brother esse usuário root aqui do container vai ter aí é todas as permissões de um usuário root realmente certo mas isso não exclui o fato de você ter que colocar aqui um usuário mais restrito também no container.

**[02:26]** Porque mesmo esse usuário root aqui pode fazer muito estrago, certo? Então, fica atento, fica atento aí em relação a isso. Então, eu vou sair aqui desse container. E agora, eu vou fazer o seguinte. Eu vou executar aqui o mesmo comando, docker container run. eu vou executar aqui o mesmo comando, docker-container-run, mas aqui, junto com o "-it", eu vou botar aqui o cap-ad, para adicionar a capability, e aí eu vou botar aqui, sys-admin. Esse cara aqui vai me dar a permissão para montar o diretório. Esse cara, na verdade, ele me dá permissão para montar o diretório. Esse cara, na verdade, me dá permissões de administrador. É uma permissão muito ampla e até perigosa de colocar aqui. Mas vamos lá.

**[03:12]** Vamos trabalhar aqui com esse carinha. Executo. Beleza. Criou um outro container. E agora eu vou executar aqui o comando de novo. o comando de novo, mount, menos o, bind, barra etc, barra mnt. Se eu executo, agora funcionou. Se eu der um ls aqui, barra mnt, eu tenho o barra etc vinculado aqui, montado no meu diretório mnt. Então, adicionando assim a capa bit, ele já funciona. E agora, eu também posso fazer a execução em modo privilegiado, que coloca tudo lá, todas as capas bits, eu tenho ali um acesso praticamente como root. Para fazer isso, eu vou utilizar aqui o mesmo comando, e aqui, ao invés de adicionar a capa bit eu boto aqui ó privilegiado, execut a mesma coisa, eu consigo fazer aqui o mesmo processo.

**[04:32]** Então, cara, você tem essas duas formas de trabalhar com adição de capability ou executando de modo privilegiado, ou executando de modo privilegiado, mas, de novo, toma cuidado, não coloca ali por padrão, tenta entender a operação que você vai ter que fazer nesse processo, que precisa de uma permissão adicional, verifica qual a capability que você precisa, adiciona apenas ela, faz um controle refinado dos processos que você vai executar em container. Ah, pô Fabrício, eu preciso de criar funções administrativas, gerenciar o meu sistema operacional a muito baixo nível, estou criando um daemon aqui para manipular certos recursos.

**[05:20]** Aí não tem jeito, executa em modo privilegiado, mas quanto menos processos você tiver nesse modo, mais seguro vai ser o seu ambiente. Então tenha muito em mente qual vai ser a função de cada um, que aí você consegue garantir as boas práticas de segurança.

---

← [Linux Capabilities e Docker Privileged - Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a16-linux-capabilities-e-docker-privileged-introducao.md) · [Imagens Distroless Introdução](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a18-imagens-distroless-introducao.md) →
