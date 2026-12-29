---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 16
titulo: "Profiles"
duracao: "05:39"
status: transcrita
conteudo_id: 566
video_id: "88eda20e-dc35-4665-9d7b-6ecf47848c5c"
temas: []
---

# Profiles

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [****Include****](../m22-docker-compose/dp05-m22-a15-include.md) · [Comandos importantes do Docker Compose](../m22-docker-compose/dp05-m22-a17-comandos-importantes-do-docker-compose.md) →

## Transcrição

**[00:00]** Agora vamos falar sobre um recurso irado no Docker Compose, que é o Profile. Onde é que eu vou utilizar o Profile, para que ele serve e em que ele me ajuda? Vamos imaginar o seguinte, eu estou utilizando esse cara aqui no ambiente de desenvolvimento e homologação, criando aqui o Kubinios como serviço, como container, conectando com o serviço do PostGlick, criando o banco de dados aqui em container, beleza. Desenvolvimento, homologação, tudo rodando, show de bola. Mas, putz, produção, eu não utilizo aqui o serviço do PostGrid. Eu não vou rodar o container do meu banco de dados, eu não vou rodar o meu banco de dados em um container. Vou utilizar um RDS, vou utilizar um outro serviço, enfim.

**[00:45]** Esse cara aqui, ele não tem que ser criado no ambiente de homologação. É aí que entra o profile. O profile, eu consigo criar perfis de execução, onde eu garanto que alguns serviços ou elementos aqui do Docker Compose só vão ser criados caso eu esteja utilizando esse profile, esse perfil. Por exemplo, deixa eu refatorar aqui um pouquinho esse Compose, né? Voltar aqui para o Compose original, deixa eu matar aqui esse volume, matar esse cara aqui também. Na verdade, eu vou copiar aqui o Kubinios, tirar aqui esse include aqui, colocar mesmo nível beleza esse cubnews com pose aqui morre né eu vou salvar esse carinha beleza vamos rodar aqui só para garantir ver se tá tudo certo opa docker com pose up-d tá lá beleza e táriando aqui, então já tem aqui o meu perfil original, né, minha configuração original, e aí, vamos utilizar aqui o profile, né, nesse compose, eu quero garantir que o post-grey só vai ser criado em ambiente de desenvolvimento e homologação, em ambiente de desenvolvimento e homologação.

**[02:04]** O que eu vou fazer aqui? É muito fácil. Eu venho aqui e crio aqui, ó, profiles no meu compose, no meu serviço do Postgre, e digo, olha, esse container aqui, esse serviço, ele só vai ser executado em ambiente de dev ou de homolog. Eu defino aqui que eu só vou criar esse serviço do Postgre em ambiente de desenvolvimento ou homologação. E com isso, eu tenho que passar o profile na hora de executar o compose para falar, olha, eu estou criando nesse ambiente aqui. Dessa forma aqui. Se eu executar dessa forma, docker-compose-up, ele já dá até erro, que ele diz que o post-gri é requisito para o kubenews, mas está desabilitado porque eu estou rodando em dev-homolog, por que isso?

**[03:02]** Porque aqui eu botei o depend depend on, então eu tenho que tirar aí que entra a parada eu tenho que tirar o depend on, porque nem sempre eu vou ter esse container sendo criado, então tem que tomar cuidado com isso, então, beleza dou um up, ele só vai criar o kubenews, o postgreSQL já não vai executar e não vai criar aqui no ambiente porque eu tô rodando no ambiente de produção eu tô simulando aqui produção inclusive deu erro aqui eu executei sem o "-d", mas não tem problema eu saio aqui e aí para criar o meu container do postgree eu tenho que passar o profile de dev ou de homolog e aí eu faço dessa forma utiliza aqui docker-compose e aí eu passo aqui ó profile como dev né E aí eu boto aqui o up-d--build e aí ele vai criar os dois ó cria post.g e cria também o kubenews.

**[04:06]** Então eu tenho que passar tanto o dev aqui ou homolog. Homolog. Homolog também vai funcionar. Opa. Botei aqui alguma coisa errada. Profile. Ah não. Vou ter aqui homolog. Faz certo, dá certo. Executo aqui. Aí agora ele vai criar os dois. Então o profile ajuda na hora de criar os meus perfis de execução e garantir que certos containers e serviços só vão ser executados se eu estiver naquele profile. Mas é importante também tomar cuidado com o que a gente viu antes, com depend-on. Se você tem um container que depende de outro e esse container que é ali uma dependência de um serviço seu, está apenas em um profile, cara, não vai funcionar. Ele vai estar ali precisando de um serviço de um container que não vai estar ali precisando de um serviço de um container que não vai ser ali criado de forma garantida em todos os perfis. Então, você tem que tomar cuidado com isso, certo? Mas, definindo aqui os profiles, definindo aqui os múltiplos composes, tudo isso vai te ajudar a ter um setup muito mais otimizado, reaproveitável e também parametrizável.

**[05:28]** Então, cara, revisa aqui esses recursos do Docker Compose que eu tenho certeza que vai te ajudar no seu dia a dia desenvolvendo e trabalhando com o Docker.

---

← [****Include****](../m22-docker-compose/dp05-m22-a15-include.md) · [Comandos importantes do Docker Compose](../m22-docker-compose/dp05-m22-a17-comandos-importantes-do-docker-compose.md) →
