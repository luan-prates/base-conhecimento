---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 4
titulo: "Docker in Docker com DinD"
duracao: "02:09"
status: transcrita
conteudo_id: 620
video_id: "0aa6bf80-9fac-4144-a754-b05d7b143a77"
temas: []
---

# Docker in Docker com DinD

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Docker in Docker com o docker.sock na prática](../m30-docker-in-docker/dp05-m30-a03-docker-in-docker-com-o-docker-sock-na-pratica.md) · [Docker in Docker com DinD na prática](../m30-docker-in-docker/dp05-m30-a05-docker-in-docker-com-dind-na-pratica.md) →

## Transcrição

**[00:00]** Agora vamos entender como é que funciona a segunda abordagem do Docker em Docker. Eu vou pegar aqui o mesmo cenário que eu mostrei para você antes, onde eu tenho o Docker Host, o Docker Daemon e tenho os containers em execução. E agora eu quero rodar um Docker em Docker nesse ambiente, nessa abordagem que o Daemon fica dentro do container. O que vai acontecer aqui? Eu vou criar um container dentro desse Docker Daon que está executando ali no meu host. Só que o que vai rolar? Dentro dele, aqui dentro desse container, eu vou ter aqui um docker-demon. Então eu passo a ter um ambiente totalmente isolado. Aqui eu vou ter um docker-D, que é o DockerDemon.

**[00:49]** E aqui, no caso, acabou que eu não coloquei, vai ser o container. Então, dentro do container, eu vou ter um DockerD sendo executado. Essa abordagem aqui, ela precisa que que esse container ele seja executado em modo privilegiado onde eu tenho ali todas as capabilities do Linux habilitadas mas eu tenho a vantagem também de que eu tenho um ambiente 100% isolado nada que for criado aqui nesse Docker G vai ser enxergado pelo Docker daemon. É claro que eu tenho aqui o isolamento do processo do container e aqui eu vou ter outro container sendo criado e por aí vai. Então aqui eu tenho um ambiente 100% isolado. Eu não estou simplesmente manipulando o docker da mão do meu rosto criando um outro do que roxa que dentro desse contêiner certo então se você está montando um ambiente de sandbox onde você quer e fazer cara várias experiências e não quer que comprometa o seu sistema você vai utilizar essa abordagem que você vai ter um ambiente totalmente isolado dentro do contêiner certo então agora vamos ver como fazer isso na prática

---

← [Docker in Docker com o docker.sock na prática](../m30-docker-in-docker/dp05-m30-a03-docker-in-docker-com-o-docker-sock-na-pratica.md) · [Docker in Docker com DinD na prática](../m30-docker-in-docker/dp05-m30-a05-docker-in-docker-com-dind-na-pratica.md) →
