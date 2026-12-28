---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 10
titulo: "Criando cluster do Docker Swarm"
duracao: "07:45"
status: transcrita
conteudo_id: 16898
video_id: "7269dce9-f7f4-4a7d-a6dd-701a077a8fd1"
temas: []
---

# Criando cluster do Docker Swarm

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Arquitetura do projeto que usaremos com Docker Swarm](../m10-docker-para-producao/f405-m10-a09-arquitetura-do-projeto-que-usaremos-com-docker.md) · [Config e secret do Swarm](../m10-docker-para-producao/f405-m10-a11-config-e-secret-do-swarm.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos configurar o cluster de Docker Suave para que nós possamos fazer o deploy do projeto. A questão é que nós podemos usar o Docker Swarm apenas diretamente na máquina. Nem precisaríamos da DigitalOcean. Então, se você não quiser fazer em cloud, quiser testar apenas com o seu Docker Engine, Docker Desktop, esteja à vontade. Eu criei um tutorial que está também na parte de Docs, com os comandos necessários para que você possa montar o seu cluster de Swarm totalmente local Aí você vai criar containers que serão os nós, que serão as máquinas, usando uma imagem da própria docker, usando o docker dint, que é o docker dentro do docker, que é o container que pode controlar o docker que está fora. Tem também a opção usando docker desktop on engine com o swarm, se você quiser criar apenas um nó, pode ser até a primeira opção, mas aí nós não vamos ver a comunicação com os vários nós, você vai criar um exemplo como se fosse um docker compose, mas eu deixei essa opção também E tem a opção do cluster em cloud, usando o DigitalOcean, WS, GCP, qualquer coisa que você queira. Como eu falei, não importa qual é a cloud, desde que você consiga ter uma VPS com o Docker instalado. O Docker Swarm já vem embutido ou no Docker Desktop ou no Docker Swarm. Ou melhor, no Docker Desktop ou no Docker Engine.

**[01:41]** Você só vai rodar alguns comandos e ele já vai estar funcionando. Eu só peço que se você tiver uma versão mais desatualizada do desktop ou do engine, atualize-a. você vai ter uma experiência melhor ao lidar com essa ferramenta. Estou falando isso porque, às vezes, tem alunos que rodam versões muito antigas do Docker e você pode ter problemas para poder fazer toda essa configuração, compatibilidades, enfim. Mas, no nosso caso aqui da aula, nós vamos fazer tudo em Cloud. Usando a própria DigitalOcean, Eu vou seguir o mesmo exemplo que nós tínhamos feito antes, na verdade dá pra criar os 3 nós, nós vamos trabalhar neste exemplo aqui. Vamos criar um manager com o worker1 e o worker2. Eu já fiz isso aqui.

**[02:42]** Tenho esse camaradinha que vai ser o Manager, o nó 1 e o nó 3. Eu não falo porque esse primeiro aqui também acaba sendo um nó. Mas nós podemos chegar aqui em Create Droplet. Aí pode-se selecionar uma configuração modesta para os três. A questão é que eu tenho um Manager que eu posso conectar com o VS Code. Eu preciso de um pouco de memória, mas você pode pegar Uma máquina de 1 GB e uma VCPU já é suficiente. Aí aqui no Marketplace tem o exemplo do Ubuntu com Docker. Descendo. Coloque um password qualquer aqui.

**[03:40]** pra ficar mais fácil de brincar e você pode criar os seus 3 droplets então coloca aqui o manager1, o worker1 e o worker2 ai ele já cria os 3 ao mesmo tempo é bom ter esses nomes porque você vai precisar rodar comandos nos 3 ai depois você pode chegar aqui no manager que nós vamos acessar mais o manager Colocando mais recursos, se você quiser fazer igual eu, utilizando o Remote SSH, com VS Code, pra acessar via SSH e ficar brincando sem ter que fazer nada diretamente só no terminal, com a ideia fica muito mais fácil. Então, já cria os três por padrão.

**[04:27]** Agora nós vamos configurar o firewall das três máquinas, porque elas vão precisar se comunicar o tempo inteiro, elas vão ficar trocando informações. Nós precisamos usar o comando ufw para permitir todas essas portas com seus devidos protocolos. Então, esses comandos aqui precisam ser executados. em todas as três máquinas, antes que você faça qualquer coisa. E depois é necessário fazer o FWRELOAD para que ele recarregue essas regras. Eu já fiz isso nas minhas máquinas. Eu vou só mostrar, na verdade, o sudo FWRELOAD. Ou melhor, RELOAD não, status.

**[05:23]** Ele mostra aqui as portas que já estão habilitadas, então, ok. Depois de fazer essa configuração, nós vamos iniciar o manager. Então, nós vamos rodar esse doc swarm init com advertize address, passando o IP da máquina. Então, aqui eu vou passar esse comando com o IP privado que eu consigo encontrar. Aqui, esse princípio serve para qualquer cloud. Às vezes, as suas IPs não estão na mesma rede, você vai ter que criar um network aqui dentro da DigitalOcean. Todas vão ficar nesse IP 10, 120, alguma coisa. Então, eu vou copiar esse IP privado e jogar aqui. Tem essas instruções ali dentro do tutorial. Se você fizer local, você vai usar o IP da sua máquina. Então, o manager está criado. Nós podemos rodar o comando docker node ls. Ele mostra o hostname, que é justamente o manager. Está ready, ativo. Ele está aqui como líder.

**[06:45]** Eu tenho que rodar esse comando aqui em cada um dos workers que eu quiser me conectar. Então, eu faço um swarm join, passando um token por questão de segurança, mais o IP do manager, que é justamente esse na porta 2377. Então, vou pegar esse comando. Eu já tenho aqui o terminal aberto do Node 2. Vou executar. Então, ele vai falar aqui. se juntou ao cluster. Venho no Node 3, também executo. Agora, se eu fizer o mesmo comando novamente, ele vai mostrar o meu cluster com três máquinas. Então, tenho dois workers, eles não são managers, estão ativos, estão operando na versão 28.4.0 do Docker Engine. Então, nesse ponto aqui já estamos prontos para poder brincar com o nosso cluster.

---

← [Arquitetura do projeto que usaremos com Docker Swarm](../m10-docker-para-producao/f405-m10-a09-arquitetura-do-projeto-que-usaremos-com-docker.md) · [Config e secret do Swarm](../m10-docker-para-producao/f405-m10-a11-config-e-secret-do-swarm.md) →
