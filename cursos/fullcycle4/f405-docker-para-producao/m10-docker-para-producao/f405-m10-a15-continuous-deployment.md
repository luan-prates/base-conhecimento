---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 15
titulo: "Continuous Deployment"
duracao: "05:16"
status: transcrita
conteudo_id: 16903
video_id: "54586d4d-c7c1-418d-9ec6-0728ecb8a8a0"
temas: []
---

# Continuous Deployment

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Atualização e rollbacks em containers](../m10-docker-para-producao/f405-m10-a14-atualizacao-e-rollbacks-em-containers.md) · [Conclusões](../m10-docker-para-producao/f405-m10-a16-conclusoes.md) →

## Transcrição

**[00:00]** Nesta aula eu vou falar sobre Continuous Deployment ou Deploy Contínuo. Apesar de não ser um assunto do curso, ele é importante porque se nós temos um CI, queremos também ter um processo para publicar essa release. E agora as coisas já vão ficando mais claras. Então eu elenquei Etapas para se fazer o CD com o Docker Compose e para o Swarm. Obviamente, nós podemos rodar os comandos manuais. Chega lá no arquivo, muda a tag, roda o comando para poder parar o container, subir novamente no caso do Compose, e o Stack Deploy ou Service Update com o Swarm. São essas dicas que estão presentes aqui. Você pode trabalhar com latest ou não. Mas a questão é a forma de fazer. Porque nós podemos talvez não automatizar 100% essa publicação. Ainda poderemos dar um enter ou clicar em alguma coisa que talvez seria o ideal. Porque nós podemos querer verificar algumas coisas antes de fazer o deploy no final das contas. Mas em muitos projetos isso pode ser totalmente automatizado. Então temos possibilidade de rodar os comandos manuais. Uma vez que gerou a release, você teve a notificação ali na sua esteira de CI, vai lá no servidor e roda os comandos pertinentes. Ou é possível fazer um acesso via SSH, que eu vou até colocar, no caso, acessando SSH, de forma automatizada.

**[01:44]** isso é possível com qualquer esteira de CI, com GitHub Actions temos uma action que você coloca ali o seu certificado, na verdade sua chave para poder acessar com o SSH, e você poderia colocar, ah, vai fazer essa sequência de comandos, dentre eles, um docker stop, docker compose stop, docker compose up, ou senão, o stack deploy e o service update. Ok, já subiria. Você teria acesso ali, coil digest, se você quer manter uma versão mutável, ou algo assim. Ou poderíamos utilizar isso, na verdade, serve tanto para o Docker Compose ou para o Suave, dá para expor o seu Docker que está no seu servidor via TCP, para que o CLI na sua máquina de deploy, ou que você está rodando com GitHub Actions, que o deploy contínuo seria ali, do seu CLI acessar o servidor, e ali você já faz os comandos. Aí você tem que tomar cuidado, porque essa exposição tem que ser de forma segura, tem que usar certificado, para que somente aquela máquina tenha acesso, mas nós temos que ter consciência que isso também é possível. Enfim, nós temos muitas possibilidades. Na parte de ferramentas, eu coloquei algumas ferramentas que vão nos ajudar a organizar melhor essa publicação do software. Todas essas que estão em links são ferramentas que vão identificar mudanças quando você tem uma nova release no seu registro, por exemplo, no Docker Hub.

**[03:18]** ou até mesmo uma tag mutável, que você publica a imagem na tag, ela tem o digest. Você pode atualizar a mesma tag, vai mudar o digest, então a ferramenta vai lá, identifica e faz de all deploy pra você. O Watchtower trabalha com o Docker Compose, ele fica como um container rodando, ele faz esse serviço de atualizar os outros que estão rodando junto com ele, que é o seu projeto. Esse Shepard também faz isso, mas só que para o Docker Suomi. Ele vai lá e te ajuda a atualizar. Tem esse Dioom que trabalha tanto com Compose quanto com Suomi. E o Renovate ajuda a atualizar as versões dos arquivos. Se você está buscando algo como atualizar, a tag já nos arquivos para refazer a publicação, então pode ser uma boa opção também. Nós temos hoje uma infinidade de ferramentas, apenas eu coloquei aqui algumas que eu já testei e que já trabalhei. Mas existe M ferramentas, funcionalidades que podem te ajudar nesse processo, inclusive até o Portainer, que faz muito sucesso nesse ambiente de containers, que ele permite que você gerencie os containers, também faça as suas atualizações. Você consegue gerenciar um Docker Compose, um Docker Swarm, um Kubernetes. Você pode testá-lo de forma gratuita e tem também a versão paga. Enfim, aqui é um caminho que você vê uma vasta floresta para trilhar.

**[04:46]** Nunca você vai conhecer todas as ferramentas. A questão é que, quando nós temos um deploy contínuo, nós temos que tornar esse processo também automatizado, que tenha monitoramento e que nós consigamos um feedback do que está acontecendo para voltar ao estágio de desenvolvimento novamente, iniciar e voltar para cá. Então, é aquele ciclo do DevOps que nós temos. Então, fica aqui dicas para que vocês possam praticar e estudar além do curso.

---

← [Atualização e rollbacks em containers](../m10-docker-para-producao/f405-m10-a14-atualizacao-e-rollbacks-em-containers.md) · [Conclusões](../m10-docker-para-producao/f405-m10-a16-conclusoes.md) →
