---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 9
titulo: "Arquitetura do projeto que usaremos com Docker Swarm"
duracao: "04:39"
status: transcrita
conteudo_id: 16897
video_id: "c5f4c7c1-b0d4-4cf9-9926-322bfcb3714f"
temas: []
---

# Arquitetura do projeto que usaremos com Docker Swarm

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Arquitetura do Docker Swarm](../m10-docker-para-producao/f405-m10-a08-arquitetura-do-docker-swarm.md) · [Criando cluster do Docker Swarm](../m10-docker-para-producao/f405-m10-a10-criando-cluster-do-docker-swarm.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos entender a arquitetura da solução com o Docker Swarm. Nós vamos implementar o mesmo exemplo que usamos com o Docker Compose, com o Nginx, com o Node.js e com o Postgres, agora num cluster de Docker Swarm, que daqui a pouco nós vamos criar com a DigitalOcean. Logo de cara, nós já vemos uma diferença. Agora tem o tal do Ingress. que é um componente nativo do cluster do Swarm. Todos nós temos esse ingress. Para que eu possa expor qualquer serviço, terá que ser exposto via esse componente. Então, o mundo externo não se comunica mais diretamente com qualquer container que seja. Ele vai passar por esse ingress. E ele vai se comportar como um load balancer.

**[00:59]** então ele tem regras para fazer esse redirecionamento de tráfego internamente e isso vai ser muito interessante porque nós vamos na verdade implementar um indinex mais complexo porque antes nós poderíamos criar réplicas dele mas aí teria que ficar expondo a porta 80, 80, 8.000 na máquina para 80 da outra réplica, 8.001 para 80. Complicando a configuração de acesso. Mas agora eu falo que quem acessar a porta 80 do Ingress vai para o serviço nginx que tem três réplicas.

**[01:54]** Aqui vai ser a porta 80 também. E a configuração é muito simples. Então eu posso escalar o meu nginx, e aí essas três réplicas vão ter acesso ao Node.js, que também vai se comportar mais agora como um serviço. O Postgres também vai ser um serviço. Então tudo isso aqui são serviços. E é dessa forma que nós temos aquele zero downtime. Vai ficar mais claro agora. Porque vamos imaginar que aquele cenário que nós falamos na última aula... Estou fazendo um novo deploy aqui do Node.js. Então, esses contêineres antigos continuam de pé, enquanto ele está subindo novos do Node.js, né? Estou colocando o app1 como nome.

**[03:02]** Quando o Nginx vai acessar esses serviços aqui, nós programamos lá para ele acessar app na porta 3.000. Antes com o Docker Compose já não era acessado diretamente, mas, veja, nós estamos acessando como serviço. Então, nesse caso, tem um sistema de roteamento do Swarm com o dns que vai fazer com que chegue somente nos containers antigos enquanto o estado do novo container não está saudável. Então aqui nós temos um routing, é chamado de routing mesh.

**[04:02]** O Nginx continua se comportando aqui da mesma forma, mas é bem diferente. E, obviamente, todos os benefícios que nós vamos ter ao gerenciar tudo isso. mais disponibilidade, mais escalabilidade, mais redundância, mais tolerância a erros. Na verdade, mais tolerância a erros em comparação com o Docker Compose. Nós não temos tolerância a erros. Se acontecer erro, a aplicação vai ficar totalmente fora do ar. Então, aqui está a nossa arquitetura de solução com o Docker Compose.

---

← [Arquitetura do Docker Swarm](../m10-docker-para-producao/f405-m10-a08-arquitetura-do-docker-swarm.md) · [Criando cluster do Docker Swarm](../m10-docker-para-producao/f405-m10-a10-criando-cluster-do-docker-swarm.md) →
