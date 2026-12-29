---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Resiliência e Gerenciamento de Recursos"
aula: 11
titulo: "Gerenciamento de Recurso - Introdução"
duracao: "02:58"
status: transcrita
conteudo_id: 586
video_id: "6aa692e4-a0ee-4d53-a91d-f2879f310d0a"
temas: []
---

# Gerenciamento de Recurso - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Resiliência e Gerenciamento de Recursos](dp05-m25-resiliencia-e-gerenciamento-de-recursos.md)

← [Healthcheck - Direto na Imagem](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a10-healthcheck-direto-na-imagem.md) · [Gerenciamento de Recurso - Como gerenciar CPU](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a12-gerenciamento-de-recurso-como-gerenciar-cpu.md) →

## Transcrição

**[00:00]** Olha, agora a gente vai falar aqui sobre um ponto muito delicado que muita gente que desenvolve software ou que coloca uma aplicação em um ambiente ignora, que é o consumo de recurso de uma aplicação ou de um processo. Você tem ideia de quanto consome de CPU ou memória a aplicação que você está desenvolvendo? ou memória, a aplicação que você está desenvolvendo, ou a aplicação que você acabou de colocar no servidor, ou no seu cluster Kubernetes, ou num container, num ambiente de nuvem, enfim, você sabe quanto consome de recurso? Pois é, isso é um ponto muito importante quando a gente fala em rodar microserviços, ou até monolitos em um ambiente computacional on-premise, cloud, enfim.

**[00:53]** Porque isso se resume em consumo de recurso computacional, que a gente também fala em grana. Porque sempre que a gente sobe uma aplicação no ambiente de cloud e até on-premise, ele vai consumir recurso e a gente paga por esse recurso. E saber otimizar da melhor maneira as aplicações e o que você está rodando no ambiente faz com que você consiga economizar recurso financeiro, recurso computacional, mas garantir o mesmo desempenho da aplicação. E o Docker tem ali um recurso que ajuda muito nesse sentido, E o Docker, ele tem ali um recurso que ajuda muito nesse sentido, porque você consegue, na hora de executar containers, limitar o consumo de CPU e de memória de cada container. E aí, quando a gente fala no ambiente de desenvolvimento, você pode desenvolver a aplicação, rodar no container, no seu ambiente local, com as limitações de recurso computacional que ele vai ter no ambiente de produção.

**[01:49]** Então mesmo na sua máquina que está rodando aí, mega processador, disponível aí, todo o recurso computacional disponível para aplicação, você consegue limitar e saber exatamente qual vai ser o comportamento ali no ambiente de produção com o mesmo recurso computacional que vai estar rodando lá. E da mesma forma, se você está utilizando o Docker para rodar a sua aplicação no ambiente de produção e homologação, você limitar o recurso computacional de cada container, você faz com que as aplicações não fiquem brigando o tempo todo por CPU e memória, fazendo com que a performance de uma aplicação seja comprometida por conta de uma outra aplicação que está com alto consumo de CPU de memória. E aí você consegue garantir um ecossistema para rodar as suas aplicações muito mais confiável, estável e seguro.

**[02:48]** Certo? Então, agora, os próximos vídeos vão ser justamente sobre recurso de CPU e recurso de memória em ambiente Docker. Vamos lá!

---

← [Healthcheck - Direto na Imagem](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a10-healthcheck-direto-na-imagem.md) · [Gerenciamento de Recurso - Como gerenciar CPU](../m25-resiliencia-e-gerenciamento-de-recursos/dp05-m25-a12-gerenciamento-de-recurso-como-gerenciar-cpu.md) →
