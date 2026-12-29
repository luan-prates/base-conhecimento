---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Introdução a Containers e Docker"
aula: 12
titulo: "Projetos Open Source do Docker"
duracao: "05:26"
status: transcrita
conteudo_id: 458
video_id: "0586cbd9-5d33-4195-9689-a7d3de4a54c7"
temas: []
---

# Projetos Open Source do Docker

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Introdução a Containers e Docker](dp05-m01-introducao-a-containers-e-docker.md)

← [Arquitetura do Docker mais a fundo](../m01-introducao-a-containers-e-docker/dp05-m01-a11-arquitetura-do-docker-mais-a-fundo.md) · [Introdução](../m02-instalacao-do-docker/dp05-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, show de bola, você viu aí como é que o Docker evoluiu. Mas quando a gente fala em Docker, tem muito projeto open source também envolvido, porque boa parte das tecnologias que são utilizadas no Docker, por mais que tenham sido criadas por ela, hoje fazem parte da comunidade. São padrões que são abertos, open source, e a Docker simplesmente adota. Então eu quero falar com você sobre alguns projetos. O primeiro é o projeto Mob. Deixa eu mostrar aqui para você. O projeto Mob é justamente esses módulos que são utilizados pelo Docker G. Conforme a Docker foi evoluindo e a comunidade foi adotando, eles resolveram criar o MobProject para separar essas soluções de gerenciamento de containers do projeto Docker em si.

**[00:53]** Falando um pouquinho, comparando um pouco com outros elementos de mercado, a gente pode comparar com a própria Red Hat, que tem lá o Fedora, que é uma distribuição Linux utilizada pela comunidade OpenSource, onde a Red Hat utiliza para testar o que vai ser inserido ali na sua solução Linux, na sua distribuição Red Hat. A Docker faz mais ou menos a mesma coisa aqui com o MobProject. a mesma coisa aqui com o MobProject. E tem aqui os projetos que fazem parte da comunidade, que são OpenSource, onde define padrões de execução de containers. Então, eu tenho aqui, ó, orquestração, gerenciamento de imagens, segredos, configuração, network. E, por conta disso, eu tenho diversos projetos envolvidos, que são esses módulos utilizados pelo Docker Dima.

**[01:50]** Eu tenho aqui o ContainerD, o Notori, eu tenho o LinuxKit, eu tenho o DataKit, eu tenho aqui o BuildKit, que a gente vai falar quando for falar de criação de imagens de containers. Então, esses módulos que são utilizados pela docker fazem parte do mobproject e aqui são inseridos sempre experimentações e definições no mercado quando a gente fala em execução de containers e o mobproject ele é utilizado como base para o docker community edition que é a edição de comunidade da docker onde você tem ali o código aberto e qualquer um pode utilizar sem pagar nada por isso. A Red Hat hoje tem o CentOS, que é justamente a distribuição baseada no Fedora, que é a Community Driven, guiado pela comunidade que tem ali como base as implementações que são inseridas no Red Hat, que é a solução Enterprise da Red Hat, onde tem todo o suporte da Red Hat e soluções fechadas.

**[02:50]** E a Docker tem isso também, que é o Docker Enterprise. Então, o MobProject, ele é o projeto que é a base do uso ali da execução do DockerD, certo? E eu tenho também o containerd. O containerd, ele é também uma solução para execução de containers, de container runtime. Inclusive, ele é utilizado junto com o Kubernetes. Quando a gente for falar de Kubernetes, quando você for estudar mais sobre Kubernetes, você vai ver muito o containerd que hoje ele é a principal solução de container runtime utilizada junto com o kubernetes certo? é um projeto open source faz parte da cloud native computing foundation a cncf e você também pode utilizar sem problema nenhum eu vou colocar no módulo extra de Docker um pouco sobre o Container de como trabalhar com o Container de. Então no final aqui do curso, nos módulos extras, vai ter lá um tópico sobre Container de, certo? E para ajudar a padronizar o mercado, porque junto com o Docker, outras soluções de containers vieram também para o mercado.

**[04:05]** Mas, cara, isso daí começou a ficar muito confuso, né? Você ter aí padrões diferentes e aí a adoção de cada um deles acaba segregando muito. E quando a gente fala em mercado, quanto mais ferramentas, melhor. Mas quando a gente fala em padronização, quando você começa a criar padronizações diferentes, fica muito confuso. E aí foi criada a Open Container Initiative, que é uma fundação que está abaixo da Linux Foundation, que tem como objetivo padronizar a criação de imagens de containers e também a execução de containers. Para que todas as ferramentas que têm como objetivo criar imagens de containers e executar containers, sigam a mesma linha para ter compatibilidade entre si.

**[04:53]** Inclusive, a solução de execução de containers que é utilizada como base na OCI, na Open Container Initiative, é o Run-C. E o Run-C acaba sendo utilizado por diversas soluções de containers hoje no mercado. Então, é por isso que quando a gente fala em execução de containers, criação de imagens, as ferramentas, Docker, Podman e outras que existem, são compatíveis entre si por conta justamente disso, por conta dessa padronização que é criada pela Open Container Initiative.

---

← [Arquitetura do Docker mais a fundo](../m01-introducao-a-containers-e-docker/dp05-m01-a11-arquitetura-do-docker-mais-a-fundo.md) · [Introdução](../m02-instalacao-do-docker/dp05-m02-a01-introducao.md) →
