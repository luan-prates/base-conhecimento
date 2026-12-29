---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 2
titulo: "Docker in Docker com o docker.sock"
duracao: "04:06"
status: transcrita
conteudo_id: 618
video_id: "48660a65-e2be-4c11-b09e-cc35f8d237d3"
temas: []
---

# Docker in Docker com o docker.sock

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Introdução](../m30-docker-in-docker/dp05-m30-a01-introducao.md) · [Docker in Docker com o docker.sock na prática](../m30-docker-in-docker/dp05-m30-a03-docker-in-docker-com-o-docker-sock-na-pratica.md) →

## Transcrição

**[00:00]** A primeira forma que eu tenho de trabalhar com o Docker em Docker é utilizando o Docker Sock, onde eu crio um container, isolo o processo e ele interage com o próprio Docker Daemon que criou ele. É mais ou menos dessa forma aqui. Deixa eu compartilhar aqui a tela. E eu vou ter aqui o seguinte, eu tenho aqui um Docker Host, certo? Esse carinha aqui, Docker Host, que é a máquina que executa o docker daemon. Deixa eu botar esse carinha aqui como marronzinho aqui, certo? E aí, dentro dele, opa, faz certo que dá certo. Dentro dele, eu vou ter aqui o meu docker daemon, certo? Vou ter aqui o meu docker daemon. E aí, dentro do docker da daemon eu crio os meus containers vou ter aqui um container rodando beleza? deixa eu mudar aqui vou ter aqui o meu container rodando e mais containers deixa eu diminuir aqui um pouquinho eu vou ter aqui vários containers sendo executados aqui no ambiente um desses containers ele por algum motivo precisa interagir ali com esse próprio docker da vinheta linguagem de programação como a gente viu utilizando o SDK ou via API REST. O que vai acontecer aqui?

**[01:26]** Esse container que precisa interagir, vou colocar ele aqui como, sei lá, esse rosa ou vermelho, muito claro, não sei. Mas esse container precisa manipular o Docker Demon. Precisa criar containers, precisa criar volumes, precisa, enfim, precisa executar comandos e instruções no docker-demon. Essa vai ser a abordagem que é utilizando o docker-soc. O que vai acontecer? Eu vou compartilhar o meu arquivo docker-soc, que vai estar lá em var, barra, run, barra, docker.soc, como um volume nesse container, certo? E aí, o que vai acontecer? O container vai conseguir manipular o próprio Docker Demon, vai poder fazer todas as operações necessárias.

**[02:16]** O que acontece nesse modelo de docker em docker? Esse modelo, ele não é 100% isolado, isso é um problema, né? Esse modelo, ele não é 100% isolado. Isso é um problema. Porque eu, na verdade, eu estou executando de forma isolada o processo que vai manipular o daemon. Mas não é um outro daemon que eu criei. É o próprio daemon que eu tenho no meu Docker Host. Certo? Então, esse cara, ele não é 100% isolado. Mas, por outro lado, eu não preciso executar ele num modo privilegiado. Lembra quando eu falei lá em execução de containers com segurança sobre o modo privilegiado com as capabilities do Linux? Pois é, aqui eu não preciso executar de forma privilegiada porque eu não preciso de todas as capabilities ali do Linux habilitada. Então se eu preciso de uma abordagem onde eu preciso executar a aplicação que vai interagir ali com o daemon sem criar um outro ambiente isolado com outro daemon, esse cara pode ser uma boa abordagem, porque ele é mais seguro, porque eu não executo de forma privilegiada, mas ele não é 100% isolado.

**[03:30]** E eu também tenho um problema que é o seguinte, caso alguém entre dentro desse container e invada esse container, essa pessoa vai ter ali total controle sobre o meu host, sobre o meu docker daemon e o meu docker host. Então é importante saber dessas vulnerabilidades mas também saber dos benefícios e como fazer. É simplesmente compartilhando aqui o docker só que você vai conseguir utilizar essa abordagem de docker em docker. Bom, entendido aqui como ele funciona vamos ver na prática como fazer.

---

← [Introdução](../m30-docker-in-docker/dp05-m30-a01-introducao.md) · [Docker in Docker com o docker.sock na prática](../m30-docker-in-docker/dp05-m30-a03-docker-in-docker-com-o-docker-sock-na-pratica.md) →
