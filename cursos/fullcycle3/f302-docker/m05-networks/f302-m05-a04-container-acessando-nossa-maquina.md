---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Networks"
aula: 4
titulo: "Container acessando nossa maquina"
duracao: "05:57"
status: transcrita
conteudo_id: 6718
video_id: "93e09d93-09f9-4bc7-8b2a-b602dddceb49"
temas: []
---

# Container acessando nossa maquina

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Networks](f302-m05-networks.md)

← [Trabalhando com host](../m05-networks/f302-m05-a03-trabalhando-com-host.md) · [Instalando framework em um container](../m06-colocando-em-pratica/f302-m06-a01-instalando-framework-em-um-container.md) →

## Transcrição

**[00:00]** Bom pessoal, agora o que eu vou falar com vocês tem a ver com o network, mas não com aquelas networks do tipo bridge, host e etc necessariamente. A parada é o seguinte, às vezes você vai estar utilizando o seu container docker, mas você lá do seu container, você precisa acessar alguma porta, algum recurso do docker host, e você precisa fazer isso. Como que você faz? Então eu vou dar um exemplo muito simples aqui pra você. Olha só o que eu vou fazer, aqui dentro dessa minha pasta html, onde a gente tinha o index full cycle aqui, eu vou subir um servidor php na porta 8000, mas sem entrar no docker, está na minha máquina.

**[00:55]** Eu tenho o php instalado, por isso que eu vou conseguir dar esse exemplo pra você. Vou dar um php-s 0.0.0.0 2.8000 E agora ele subiu aqui pra mim, o php rodando. Então quando eu chegar agora aqui e colocar localhost 2.8000, eu vou ter full cycle, mas lembre-se, isso aqui não é docker, é da minha máquina, é o php que está rodando local na minha máquina. Agora, e se eu precisasse fazer com que o meu container docker acessasse essa porta 8000 da minha máquina pra pegar esse hello aqui full cycle? Então perceba que a gente está invertendo agora. Naquele network host a gente juntava tudo. Aqui é um pouco diferente, o meu container precisa acessar o docker host, na realidade precisa acessar a minha máquina. Então isso aí é uma parada um pouco diferente e tem como a gente fazer sim. Eventualmente acredite, você pode precisar um dia desse recurso, eu já utilizei, inclusive a gente já teve algumas maratonas que a gente fez, nós utilizamos também. Então o que eu vou fazer? Eu vou dar um docker run --rm --name ubuntu e eu vou rodar um ubuntu aqui pra mim, legal?

**[02:38]** docker run --rm name ubuntu, ah, "-it", aqui estou dentro de um ubuntu. Agora, e se eu quisesse acessar aquela página aqui que eu fiz nessa porta 8000? Então essa aqui que é a nossa grande pegada. Então nesse caso, olha só que interessante, deixa eu ver se ele tem um curl aqui, ele não tem o curl, eu vou fazer o seguinte, na realidade, apt-get update apt-get install curl "-y", beleza. Primeira coisa que você tem que descartar é utilizar o localhost, porque o localhost nesse caso aqui é o meu próprio container, legal? Então nesse caso aqui, se você dá um ping, deixa eu ver se eu tenho o ping, eu não tenho ping também, dane-se. Então o que eu vou fazer? Eu vou dar um curl no camarada chamado de host.docker.internal 2.8080, e quando eu acessar agora esse cara, deixa eu ver, é 8000 mesmo, e quando eu acessar aqui, eu consigo acessar o meu full cycle, legal? Então aqui é o meu container acessando a minha máquina aonde eu tenho o php rodando.

**[04:25]** Às vezes, galera, isso é importante, às vezes você tem um recurso da sua máquina que não está usando o docker, mas você precisa que o seu ambiente docker acesse esse recurso para qualquer tipo de motivo, legal? Vamos imaginar que eu tenho uma aplicação php aqui, e essa aplicação a php não está rodando no docker, não interessa o motivo, e eu preciso que os meus containers docker acessem essa aplicação php para qualquer motivo, autenticação ou qualquer coisa assim. Então se você utilizar esse camarada aqui, host.internal.docker aqui, você consegue, e se eu não me engano, eu não tenho certeza, se eu não me engano o gateway também rola, ah, não rola.

**[05:11]** Então é somente host.docker.internal você vai conseguir ter esse efeito. Então você consegue acessar da sua máquina o seu container quando você expõe as portas, e você consegue acessar do container para a sua máquina quando você coloca host.docker.internal aí pra você, beleza? Essa aqui é uma dica interessante, é uma, entre aspas, malandragem, mas que ajuda demais, galera. Ajuda demais, fechou? Então vamos que vamos, porque a gente sempre vai ter mais coisa para aprender sobre docker.

---

← [Trabalhando com host](../m05-networks/f302-m05-a03-trabalhando-com-host.md) · [Instalando framework em um container](../m06-colocando-em-pratica/f302-m06-a01-instalando-framework-em-um-container.md) →
