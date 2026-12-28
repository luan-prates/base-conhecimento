---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 5
titulo: "Criando VPS com Docker"
duracao: "04:54"
status: transcrita
conteudo_id: 16893
video_id: "fe2afd55-497c-44e1-856b-e71d7016c495"
temas: []
---

# Criando VPS com Docker

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Arquitetura do projeto que usaremos com Docker Compose](../m10-docker-para-producao/f405-m10-a04-arquitetura-do-projeto-que-usaremos-com-docker.md) · [Rodando Docker Compose em produção](../m10-docker-para-producao/f405-m10-a06-rodando-docker-compose-em-producao.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos criar uma VPS com o Docker disponível para que nós possamos brincar com o Docker Compose em produção. Eu vou utilizar a DigitalOcean, mas você pode escolher qualquer cloud que você quiser, desde que você tenha uma VPS que você possa instalar coisas dentro dela ou que já venha com o Docker disponível. Escolha alguma que já tenha um cupom de desconto, que te dê alguns dias ou algumas semanas para que você possa fazer um trial. Enfim, não importa. Na DigitalOcean as EPSs são chamadas de Droplet. Então eu já acessei esse menu e aqui eu tenho a minha Droplet que eu vou usar durante as próximas aulas, mas eu vou criar uma nova para quem se interessar em criar uma Droplet com a DigitalOcean. Não quero mudar a região.

**[00:52]** Na parte de escolha de imagem, tem os sistemas operacionais disponíveis por padrão, mas na parte do marketplace, podemos ter já uma VPS prontinha com o Docker usando o Ubuntu 22.04. Então, vou marcá-la. E na parte de recursos, eu vou utilizar 4GB de memória, isso não é necessário, mas é porque eu vou pegar o VSCode e conectar via SSH no servidor, então o VSCode fica rodando algumas coisas lá dentro, e eu quero que tenha um pouco mais de memória para não ter problema na hora de levantar os containers, apenas por isso. Ele vai ter duas vCPUs da Intel.

**[01:43]** Se você não quiser fazer dessa forma, pode pegar alguma outra mais modesta. Na verdade, o exemplo que nós vamos rodar, 1GB já daria tranquilamente. Aqui embaixo tem a forma de acessar. Você pode configurar um SSH aqui, configurar um SSH na sua máquina e colocar essa chave aqui. Ou via password, que vai ser mais simples. Eu vou usar essa opção. Então se preenche aqui e depois faz a criação da droplet aqui embaixo. Não tem mais nenhum outro detalhe que seria necessário. Aqui eu já tenho a minha droplet, que já está funcionando. Nós podemos acessar via o console que abre uma janelinha por aqui mesmo.

**[02:39]** Então, eu já tenho os comandos para poderem ser executados, enfim... E tenho aqui o meu doc EPS, que já está rodando com os projetos, que inclusive já está funcionando. Mas eu vou acessar isso diretamente pelo VSCode. O projeto, inclusive, já está aqui. Você pode instalar a extensão da Microsoft Remote SSH. E aí, na hora de conectar, digita aqui ssh connect to host coloca aqui qual é o host que você vai acessar depois ele vai te pedir a senha no caso como nós estamos utilizando a senha ele tá pedindo para eu reconectar aqui mas esse projeto ele está carregado dentro do próprio servidor então posso fazer as edições dentro para que a gente possa brincar E fazer todos os comandos com mais liberdade Então vai ser assim que a gente vai brincar com o Docker Compose em produção E também depois com o Docker Swarm Eu queria levantar também uma questão sobre aquele modo rootless Ao rodar o Docker Info o contexto que está aqui é default não é aquele rootless então isso aqui não seria recomendado você pode rodar o seu docker em produção dessa forma a questão é tudo depende do que você está rodando dessa forma que nós estamos com mais vetores de ataque inclusive também o usuário que está aqui é o root que eu estou manipulando e tudo mais então teria que fazer uma instalação manual ou desinstalar esse dock utilizando esse modo rootless se nós quisermos mais segurança agora nós já sabemos fazer essa verificação mas eu não quero chegar a esse ponto de configuração aqui porque senão nós vamos

**[04:42]** sair da linha que é justamente brincar com Docker Compose e Docker Swarm para ter essas noções básicas em relação a esse ambiente de produção com Docker.

---

← [Arquitetura do projeto que usaremos com Docker Compose](../m10-docker-para-producao/f405-m10-a04-arquitetura-do-projeto-que-usaremos-com-docker.md) · [Rodando Docker Compose em produção](../m10-docker-para-producao/f405-m10-a06-rodando-docker-compose-em-producao.md) →
