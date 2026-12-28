---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 11
titulo: "Config e secret do Swarm"
duracao: "06:17"
status: transcrita
conteudo_id: 16899
video_id: "b5208da4-bf9d-4008-b0e6-f81b912932a4"
temas: []
---

# Config e secret do Swarm

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Criando cluster do Docker Swarm](../m10-docker-para-producao/f405-m10-a10-criando-cluster-do-docker-swarm.md) · [Deploy do projeto com Swarm](../m10-docker-para-producao/f405-m10-a12-deploy-do-projeto-com-swarm.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos trabalhar com configurações e secrets. São dois recursos do Docker Swarm e são necessários para o nosso ambiente. Eu quero que você entenda o porquê que nós precisamos fazer essas duas configurações do config e do secret, que, na verdade, o secret meio que nós já sabemos o que é. Pegando o caso do Docker Compose para o Nginx, Nós fizemos a criação de alguns volumes, exceto o HTML. Vamos tirar esse HTML daqui. Certificado, o config dele. Tem a pasta config e esse arquivo aqui. Na verdade, esse volume está sendo usado para transmitir esses arquivos para dentro do container.

**[01:01]** Mas quando eu tenho o Docker Swarm, eu tenho várias máquinas. E se eu não tiver esse projeto aqui, o volume só vai funcionar para a primeira máquina que eu rodar o comando de deploy. Nas outras, ele vai tentar montar o volume, mas tudo isso aqui vai ser vazio. E, obviamente, o nginx vai subir com o erro. E não é assim, a gente não tem que pegar o projeto e ficar compartilhando com outras máquinas. Imagine que você tenha um nó... Agora eu quero subir mais um novo nó. Então você vai lá, cria a droplet, vai ter que baixar o projeto na máquina pra poder subir. Estranho, né? A gente já vê que algo não está certo. Então a parte de configurações vai ser um serviço que permite que nós coloquemos informações não sensíveis ou arquivos como JSON, YAML, um arquivo do NGINX, que fica autogerenciado pelo próprio Docker Swarm, eu posso montá-lo em um container facilmente. Então, ele fica sob domínio do próprio Docker Swarm. Não fica em um volume. Já a questão da Secret vai ser o mesmo conceito.

**[02:22]** Eu espero não ter estragado nada nesse arquivo, vou fazer o ctrl-z pra voltar tudo ao que estava antes. Na parte de secrets é a mesma coisa. Porque se nós usarmos a secret dessa forma, os arquivos tem que estar disponíveis na máquina. Então nas outras máquinas eu não vou ter o projeto lá, ele não vai conseguir posicionar a secret, eu não vou conseguir comunicar com o banco de dados. Então, a secret é a mesma coisa do config, porém voltado para armazenar essas informações sensíveis. Essas informações são criptografadas e montadas de forma segura no container. Então, o que nós temos que fazer é a configuração de secrets para o dbPerson, dbUser e jwtSecret.

**[03:17]** E cadê o volume? Passei. E fazer a configuração de config para esses dois arquivos. Assim, nós vamos fazer as apontações no próximo arquivo, que vai ser o de swarm, permitindo que todas as máquinas acessem os arquivos necessários e os secrets necessários. nós precisamos rodar estes comandos. Primeiro para os secrets, depois para os configs. Então, tem o gerenciamento de secrets e configs pelo próprio Docker CLI. Docker secret create, passando o nome do secret, que tem que ser exatamente o mesmo. Depois eu vou mostrar o arquivo do docker swarm, que ele está aqui em cima.

**[04:09]** Mas eu vou usar db-password, db-user, jwt-secret. Então, todos os nomes apontando para os caminhos. Entre na raiz do projeto e execute esses comandos. Depois, para o nginx. Eu já vou mostrar, na verdade, o arquivo, que você já tem uma ideia da configuração. Então, na parte de secrets, o que mudou? é que cada secret é externa, ela então já precisa existir. Nós não fizemos deploy ainda. E na parte de configurações, ela fica dentro de cada service. Então eu estou falando, olha, o nginx-conf, ele vai para esse determinado caminho.

**[05:00]** o nginx-default-conf vai pra determinado caminho, você pode colocar ali um modo de permissão que é somente uma leitura. Então, nginx-conf, nginx-default-conf apontando pra esses dois caminhos. Nós podemos fazer um secret ls que inclusive eu tenho que executar, eu tinha esquecido que eu desfiz o meu cluster. Ele mostra ali um hash em relação à execução. Então agora, docker secret ls, eu tenho as duas configurações, nós podemos atualizá-la, remover, enfim. E agora, dos dois arquivos. Então, docker config ls.

**[06:04]** Pronto, então com essas duas configurações nós já vimos aqui como que se faz dentro do Compose nós já estamos prontos para fazer a nossa brincadeira em produção

---

← [Criando cluster do Docker Swarm](../m10-docker-para-producao/f405-m10-a10-criando-cluster-do-docker-swarm.md) · [Deploy do projeto com Swarm](../m10-docker-para-producao/f405-m10-a12-deploy-do-projeto-com-swarm.md) →
