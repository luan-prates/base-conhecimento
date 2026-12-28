---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Cenários de uso avançados"
aula: 1
titulo: "Introdução à cenários avançados"
duracao: "03:58"
status: transcrita
conteudo_id: 17138
video_id: "6e26cc57-ecca-462b-97e1-eb3b6480eb27"
temas: []
---

# Introdução à cenários avançados

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Cenários de uso avançados](f412-m08-cenarios-de-uso-avancados.md)

← [Prática - Reuso de containers com Docker Compose](../m07-reuso-de-containers/f412-m07-a05-pratica-reuso-de-containers-com-docker-compose.md) · [Docker outside of Docker](../m08-cenarios-de-uso-avancados/f412-m08-a02-docker-outside-of-docker.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos iniciar um novo capítulo dedicado a ver cenários de uso diferentes do teste containers. A forma que nós estamos utilizando durante todo o curso é apenas uma das formas de utilizar o teste containers. Existem várias outras. Inclusive, eu posso utilizar o teste containers que não é necessariamente somente para testar as aplicações. Então, nós vamos ter algumas aulas mostrando algumas dessas opções. O que nós utilizamos durante todo o curso é essa primeira opção, que são as dependências do projeto, instaladas na máquina, sua linguagem de programação, qualquer outra coisa. Então, nós temos uma dependência maior da máquina. E o Docker, também instalado na máquina. Poderia, nesse caso, ser um Docker remoto. Nós já falamos disso durante o curso.

**[00:50]** Mas quando nós estamos falando de Docker, temos o incentivo também de desenvolver dentro de um container. Então, nós podemos utilizar essas duas opções também para que nós usemos um container para poder rodar todo o projeto e rodar todos os testes, mas aí muda um pouco a forma que o teste containers vai trabalhar, porque essas duas formas vão ter... como base o ambiente dentro de um container a primeira delas é o docker outside docker ou apenas chamado de docker dood que é o container acessando o docker da sua máquina Ele é levantado pelo docker da sua máquina, mas ele tem uma comunicação, porque é ele que vai ser o mestre dos outros containers, ele que vai fazer a criação, fazer qualquer comunicação e organizar tudo. Também temos o docker dint, ou docker em docker. Inclusive tem uma imagem dentro do docker hub que você pode pesquisar assim, docker dint.

**[02:03]** Ela vai vir com o docker daemon dentro do próprio container. Para rodá-lo tem que ser com uma instrução de privilégio, o que traz um pouco de risco, mas nós estamos em ambiente de desenvolvimento. Então, todos os containers que vão ser levantados estão dentro do próprio container. Isso aqui é um cenário mais especial. Imagina que você pode rodar vários containers com o seu Docker Daemon lá dentro e levantar os containers dentro de cada um de forma totalmente isolada. Em questão para desenvolvimento, isso aqui é o mais comum. Se nós não estivermos utilizando essa primeira opção, o Docker Dude vai ser mais comum. Então nós vamos ver essa opção também.

**[02:50]** Mas nós podemos usá-lo como ambiente de desenvolvimento. Essa aqui é uma sacada muito interessante porque uma vez que o meu código controla os containers, eu posso subir os containers de forma manual, como nós já fizemos, ou até mesmo o meu próprio código pode fazer um Docker Compose up, e até acessar os containers, preparar alguma coisa que seja necessária, apesar que, se eu estiver trabalhando com Docker Compose, já dá para poder fazer praticamente tudo dentro dos próprios YAMLs e dos Dockerfiles, mas nós podemos rodar qualquer coisa antes de... estar com esse ambiente totalmente preparado, depois levanta-se a aplicação e pronto. Depois que se faz um Ctrl-C, você para todos os containers, enfim. Apesar da ferramenta estar focada em testes, lembre-se, o cerne dela é você ter o controle dos containers no próprio código. Então, ela pode ser aplicada em várias outras situações.

---

← [Prática - Reuso de containers com Docker Compose](../m07-reuso-de-containers/f412-m07-a05-pratica-reuso-de-containers-com-docker-compose.md) · [Docker outside of Docker](../m08-cenarios-de-uso-avancados/f412-m08-a02-docker-outside-of-docker.md) →
