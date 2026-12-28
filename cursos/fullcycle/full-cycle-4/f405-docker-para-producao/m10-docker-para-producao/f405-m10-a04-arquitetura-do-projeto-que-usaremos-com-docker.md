---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 4
titulo: "Arquitetura do projeto que usaremos com Docker Compose"
duracao: "03:12"
status: transcrita
conteudo_id: 16892
video_id: "cdcce337-f920-4f1d-ba59-5ddb4769a432"
temas: []
---

# Arquitetura do projeto que usaremos com Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Recomendações sobre instalação e configurações do Docker em produção](../m10-docker-para-producao/f405-m10-a03-recomendacoes-sobre-instalacao-e-configuracoes-do.md) · [Criando VPS com Docker](../m10-docker-para-producao/f405-m10-a05-criando-vps-com-docker.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos entender a arquitetura de solução do projeto exemplo que nós utilizaremos com Docker Compose voltado para a produção, mas por enquanto sem Docker Swarm. Depois nós teremos essa arquitetura de solução com Docker Swarm, mas esse projeto funcionaria no Swarm da mesma forma. A ideia é ter uma aplicação web com Node.js, seja uma aplicação web convencional ou uma API, que rode com réplicas, que seja acessível ao mundo externo. Esse projeto se conecta a um banco de dados que vai ser o Postgres. Dessa forma, uma vez que eu tenho réplicas, o primeiro problema que nós teríamos seria o bind portas, o que eu poderia colocar no host, no servidor 3000, container 3000. Mas eu não posso repetir isso novamente, porque se eu tenho uma outra réplica, que no caso eu tenho três réplicas dessa aplicação, eu teria que colocar no servidor 3001 e depois 3002. Como fazer com que, ao acessar o IP ou domínio, se balancei entre as réplicas. Por isso que nós temos o nginx na porta 80, inclusive, facilitando o acesso. Somente ele que, na verdade, vai ser exposto. Ele vai fazer um papel de proxy reverso, porque ele redireciona para o Node.js, mas ele faz o papel também de load balancer, porque à medida que as solicitações vão chegando, ele faz o balanceamento entre as réplicas. No padrão, nós vamos ver o funcionamento de um round robin. Você configura isso no arquivo de configuração do nginx. Então, se tiver mil solicitações acontecendo, ele balanceia entre as três réplicas. Assim, eu não tenho esse problema que eu teria

**[02:04]** Criar réplica, na verdade, é muito fácil. E o Nginx, que é um especialista, é uma ferramenta leve e que aguenta um tranco muito grande, consegue fazer esse trabalho. Mas também não é recomendado, isso vale para muitos outros projetos, não é recomendado você expor o Node.js diretamente. Uma por questões de segurança, aumenta a chance de ataques, Mas também em questão de configuração de certificados, HTTPS, é muito mais seguro e simples fazer isso diretamente com o Nginx. Então, normalmente é feito assim. Isso também para outras aplicações. Mas vai ser interessante ver esse projeto funcionando, porque nós vamos configurar réplicas, conectando-as com o banco de dados, configuração no Nginx com proxy, reverse e load balancer, Aí vão entrar aqui configurações de rede, configuração de volumes, configuração de logins, e aí nós vamos ter esse exemplo rodando em produção.

---

← [Recomendações sobre instalação e configurações do Docker em produção](../m10-docker-para-producao/f405-m10-a03-recomendacoes-sobre-instalacao-e-configuracoes-do.md) · [Criando VPS com Docker](../m10-docker-para-producao/f405-m10-a05-criando-vps-com-docker.md) →
