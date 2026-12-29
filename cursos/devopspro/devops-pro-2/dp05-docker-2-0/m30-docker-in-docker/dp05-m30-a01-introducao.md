---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker in Docker"
aula: 1
titulo: "Introdução"
duracao: "04:44"
status: transcrita
conteudo_id: 617
video_id: "57955ae1-f89a-467c-9051-eeaa891a47e8"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker in Docker](dp05-m30-docker-in-docker.md)

← [Projeto Prático - Introdução](../m29-docker-api-e-docker-sdk/dp05-m29-a06-projeto-pratico-introducao.md) · [Docker in Docker com o docker.sock](../m30-docker-in-docker/dp05-m30-a02-docker-in-docker-com-o-docker-sock.md) →

## Transcrição

**[00:00]** Fala aí, beleza? Bom, nesse capítulo aqui eu vou falar com você sobre um conceito irado que você vai utilizar muito em conjunto com o capítulo anterior, onde você acessou a API do Docker, utilizou o código para acessar o Docker. Nesse capítulo eu vou falar com você sobre Docker in Docker. O que é essa parada de Dockercker em docker? Que conceito é esse? Docker em docker é justamente você conseguir executar containers dentro de containers. Porque até agora nós criamos ali o docker daemon, o docker host e executamos containers dentro dele. Certo? Belezinha. Mas eu consigo também dentro de um container, sendo executado dentro do Docker, criar um outro Docker da E-Demon e executar containers dentro dele também.

**[00:51]** Então, eu tenho um outro nível de isolamento. Você já viu aquele filme Inception, com o Leonardo DiCaprio, onde ele entra dentro de um sonho, aí depois entra num outro nível de sonho e vai entrando em várias camadas e vários níveis de sonho. É mais ou menos essa a ideia. Você vai criando containers dentro de containers e você vai criando ambientes cada vez mais isolados. E aí você deve estar perguntando pra mim, pô Fabrício, legal, eu vou ter ali o docker em docker, eu vou ter um container sendo executado dentro de um container mas para que que eu vou utilizar isso você tem diversos cenários hoje que você pode utilizar o docker em docker primeiro deles é o uso de CI quando você tá trabalhando com pipeline de integração contínua quando você consegue criar container dentro de container, você consegue ter uma máquina host com todo o ambiente ali para executar aquela pipeline.

**[01:49]** E quando você for executar uma etapa ou um processo daquela pipeline, você consegue criar um ambiente isolado dentro desse executor para fazer com que você consiga executar de uma forma mais segura e mais confiável sem comprometer outras pipelines. Então você tem um ambiente Docker isolado dentro do Docker para garantir esse isolamento e esse reaproveitamento de ambientes. Outro cenário muito importante é quando você quer trabalhar com o ambiente sandbox, com aquelas caixas de areia, aquele ambiente onde você vai trabalhar ali, você vai fazer algumas Fox, vai fazer provas de conceitos, você pode destruir aquele ambiente ali por qualquer motivo que você está testando algo, pode fazer uma cagada ali, quem nunca fez isso? Pois é, então quando você utiliza o Dockering em Docker, você ao invés de utilizar os containers dentro do seu ambiente, dentro do seu host, você cria ali um container, coloca um daemon ali dentro, faz tudo que você tem que fazer, comete seus erros, faz aquelas cagadas que às vezes acontecem e mata esse container sandbox e cara, não tem problema nenhum, não afetou nada no seu sistema não afetou outros ambientes porque está tudo containerizado e executando containers dentro desse ambiente e um outro cenário muito legal é você criar um ambiente de isolamento para programar ambientes para desenvolvedores ou para plataformas por isso que eu falei que você pode utilizar em conjunto com o conceito de acesso via API e código ao Docker. Então, eu vou mostrar isso tudo para você aqui na prática. Mas antes,

**[03:32]** antes da gente continuar aqui, é importante você entender que eu posso utilizar o Docker em Docker de duas formas diferentes. Eu posso criar um container executando um processo e acessando o daemon do próprio container que foi criado e gerenciar os containers, as imagens que estão vinculadas àquele daemon. Ou eu posso fazer a execução de um container dentro de um Docker daemon e dentro desse container criar um outro docker daemon e criar containers ali dentro, certo? Eu vou mostrar as duas formas para você e no final a gente vai ver a aplicação que a gente fez no capítulo anterior, que eu mostrei para você no capítulo anterior, o db2dev, onde eu fiz ali um as a service de banco de dados, executei ele fora de container no capítulo anterior e a gente vai ver funcionando, executando em containers interagindo ali com o próprio Djimon, certo? Então vamos lá, vamos entender mais como trabalhar com o docker em docker utilizando esses dois conceitos que eu te falei.

---

← [Projeto Prático - Introdução](../m29-docker-api-e-docker-sdk/dp05-m29-a06-projeto-pratico-introducao.md) · [Docker in Docker com o docker.sock](../m30-docker-in-docker/dp05-m30-a02-docker-in-docker-com-o-docker-sock.md) →
