---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Compose"
aula: 4
titulo: "Variáveis de Ambiente"
duracao: "08:24"
status: transcrita
conteudo_id: 554
video_id: "2b2323d2-e0a7-4d30-8c1b-a5bb73c075a7"
temas: []
---

# Variáveis de Ambiente

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Compose](dp05-m22-docker-compose.md)

← [Criação básica de um Docker Compose](../m22-docker-compose/dp05-m22-a03-criacao-basica-de-um-docker-compose.md) · [Volume Bind Mount](../m22-docker-compose/dp05-m22-a05-volume-bind-mount.md) →

## Transcrição

**[00:00]** Pô, legal. Então você já conseguiu entender como é que funciona o Docker Compose, pelo menos aqui o conceito básico. Já criou aqui alguns containers, já executou aqui o Docker Compose Up, Docker Compose Down. Então vamos evoluir agora passando pelos principais conceitos do Docker Compose. E ao mesmo tempo a gente vai subir aqui a aplicação Kubinios no nosso stack aqui, rodando ele 100% em containers. Nós vamos fazer aqui as mesmas etapas. Criar o banco de dados Postgre, depois criar o volume, network e por aí vai. Certo? Então, o que eu vou fazer aqui? Eu vou matar aqui esses services que foram criados e a gente vai criar aqui o primeiro elemento dessa solução, que é o PostgreSQL.

**[00:51]** Então, vamos lá. Vamos fazer aqui a criação. Eu vou criar aqui o serviço como Postgre, certo? Vou definir aqui a imagem e eu vou criar com a mesma imagem que nós utilizamos antes, via linha de comando, fazendo a criação imperativa da nossa stack e eu vou botar aqui então, post-gri-s versão 12.17, que vai ser aqui a tag da nossa imagem, certo? Ou melhor, vai ser aqui, é exatamente, a tag da nossa imagem certo ou melhor vai ser aqui é exatamente a tag da nossa imagem legal então especifiquei aqui a imagem do postgre agora eu vou colocar aqui as portas né que eu vou utilizar no caso vai ser só uma vai ser a 5 4 3 2 aqui no caso 5 4 3 2 né e agora tem um ponto muito importante se eu rodar esse cara assim rodando aqui doc compose up menos d ele vai fazer o processo aqui ele vai rodar aqui só que eu não especifiquei as variáveis de ambiente toda a configuração que eu fiz do banco de dados, onde eu coloco lá o usuário, coloco a senha e o database inicial para rodar ali o banco de dados.

**[02:15]** Se eu pegar aqui, doc container ls, ele está aqui rodando os containers, inclusive a gente vai ver isso daqui a pouquinho, mas o nosso PostGri SQL, opa, "-a", ele não está rodando porque eu não especifiquei isso aqui. E quando eu criei lá o container do PostGri, eu utilizei o docker container run menos z para especificar a variável de ambiente. Eu tenho que fazer a mesma coisa aqui também. E aí, para fazer isso no compose, eu tenho aqui o environment, onde eu especifico as variáveis de ambientes no docker compose.

**[03:02]** E aí, eu vou colocar aqui todas as variáveis de ambiente que eu utilizei lá via comando, da forma imperativa. E aí vamos dar uma olhada lá na documentação, né? Mais fácil. Vem aqui, ó, hub.docker.com. Vou procurar aqui postgri SQL, certo? E a gente vai pegar aqui as variáveis de ambiente, da mesma forma que a gente fez antes. Inclusive, aqui, ó, tem um exemplo com o Docker Compose aqui, ó, bonitinho, né? Mas a gente vai fazer algo até mais complexo daquilo ali. Eu vou pegar aqui, ó, postgri password, que vai ser a senha, e aí eu vou colocar aqui, ó, pg123, vou pegar aqui, ó, pg123. Vou pegar aqui, ó, o postgreuser, certo?

**[03:52]** Vou colocar aqui o kubenews, beleza? Aqui o postgreedb, mesma coisa. Vou colocar aqui kubenews, certo? E, opa, e beleza, tá aqui configurado. Vamos ver se vai funcionar. Deixa eu vir aqui, né, executar docker compose up menos d e, ah lá, ó, agora tá rodando, certo? Vamos ver aqui, vamos abrir aqui o debiver. Opa, vou botar aqui o debiver. Vamos abrir aqui o DeBiver. Opa. Vou botar aqui o DeBiver. Vamos lá. Deixei ele abrir aqui. Show de bola. Vamos lá, ó. Banco de dados.

**[04:38]** Beleza, ó. Cube News. Schema. Public. Tabela. Beleza, ó. Tá sem tabela aqui, né? Porque eu acabei de criar mas tá lá, ó, cubenews as credenciais já estavam aqui eu consegui conectar no meu banco de dados se eu remover esse cara aqui, ó, se eu remover as portas colocar aqui um comentário e remover esse carinha e aplicar de novo eu não vou ter a conexão. Olha lá. Espera aí. Aqui, ó. Deixa eu atualizar. Deixa eu ver aqui, ó. Vou atualizar. Se eu expandir aqui. Opa. Eu apliquei aqui. Ahn. Apliquei. Beleza. Vamos verificar aqui. Olha lá, ó. Ele estava com um delayzinho, mas aqui, ele já não conectou, porque eu fechei aqui a porta, eu fechei aqui o port bind, o publish de porta aqui no Compose.

**[05:35]** Se eu rodar de novo, está aqui, olha lá, beleza, criou. criou. Agora, tem um detalhe muito importante. Quando eu executo aqui um docker-compose app-d, ele fala que ele encontrou alguns containers órfãos, aqui o nginx e o nginx2 para esse projeto. O que isso significa? Lá atrás, eu utilizei aqui o mesmo compose para criar o nginx1 e o nginx 2. E aqui eu simplesmente sobrescrevi tudo, utilizando o mesmo Compose e recriei o projeto só com o PostGrim. Não tem o Nginx e nem o Nginx 2. Quando eu faço aqui o Docker Compose Up, ele verifica que tem ali containers novos, que no caso é o Postgre, e tem aqui containers que não estão mais referenciados no projeto.

**[06:31]** Só que por padrão, o Docker não elimina esses containers. Ele deixa eles em execução. Tanto que se eu vir aqui, Docker Container LS, a gente já viu que eu tenho aqui os dois ainda em execução, mas ele avisa, olha, eu encontrei aqui alguns containers órfãos que não estão mais sendo referenciados nesse projeto se você quiser remover, você coloca aqui remove orphans, para ele limpar esses containers, então se eu executar aqui docker compose up menos d e colocar aqui, remove orphans, ele vai atualizar aqui o meu compose, removendo os containers que não tem mais referência.

**[07:18]** Container nginx2 e o nginx. Então, é uma boa prática você fazer isso quando você muda muito a estrutura de containers aqui no seu compose, você vai ter containers que vão deixar de ser referenciados, que aí o doc vai verificar isso e vai remover, que aí você não vai ter aqui containers em execução sem fazer sentido. Então, aqui você viu, além desse recurso aqui do removeOrphans, como definir variáveis de ambiente aqui criando o container com o PostgreSQL. Então, agora, vamos dar mais um passo aqui para subir a nossa stack, o nosso kube news utilizando os conceitos do docker compose. O próximo passo vai ser inserir volume porque aqui se eu eliminar aqui o meu container eu vou perder todas as informações. Vamos agora entender como declarar volume aqui no docker compose.

---

← [Criação básica de um Docker Compose](../m22-docker-compose/dp05-m22-a03-criacao-basica-de-um-docker-compose.md) · [Volume Bind Mount](../m22-docker-compose/dp05-m22-a05-volume-bind-mount.md) →
