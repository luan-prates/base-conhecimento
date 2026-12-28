---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Docker para produção"
aula: 7
titulo: "Limitações do Docker Compose"
duracao: "08:46"
status: transcrita
conteudo_id: 16895
video_id: "dbe90c34-67a5-4dd3-8d34-042c0672d174"
temas: []
---

# Limitações do Docker Compose

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Docker para produção](f405-m10-docker-para-producao.md)

← [Rodando Docker Compose em produção](../m10-docker-para-producao/f405-m10-a06-rodando-docker-compose-em-producao.md) · [Arquitetura do Docker Swarm](../m10-docker-para-producao/f405-m10-a08-arquitetura-do-docker-swarm.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre as limitações de um Docker Compose. Depois da última aula, que é carregada de informações que nós passamos tintim por tintim em relação ao Docker Compose de produção e o rodamos na DigitalOcean, agora fica muito mais fácil para que nós possamos entender essas limitações. E a primeira delas é em relação a alta disponibilidade. Porque nós temos um droplet que está aqui na DigitalOcean, bonitão. Mas, e se a região, se eu não me engano, ela está em São Francisco, se acontecer algum problema na região? Eu não consigo manter a minha aplicação funcionando. O Docker Compose, ele roda apenas em uma máquina.

**[00:51]** Então, se ela der qualquer tipo de problema também, você fez alguma coisa errada, a sua aplicação fica totalmente fora. Em contrapartida, com ferramentas como Swarm, como Kubernetes, como containers autogerenciados, aí sim nós conseguimos esta alta disponibilidade, porque nós temos máquinas que podem ficar em regiões distintas, justamente para poder aumentar essa disponibilidade e garantir redundância também. Outra limitação que eu considero mais preocupante em relação ao zero downtime, que é a capacidade de você fazer deploys, permitindo que a sua aplicação continue disponível nessa janela do deploy.

**[01:38]** As pessoas vão continuar mandando requisições, mandando chamadas, enquanto o deploy está acontecendo até a nova versão ficar disponível. O Docker Compose não consegue trabalhar com isso. Se você vai fazer um novo deploy, ele vai matar o container antigo e subir no novo. Então, nessa janela de tempo, nesse intervalo em que ele para e sobe o novo, a sua aplicação fica indisponível. Até mesmo o indinex poderia ficar disponível aceitando as solicitações, mas não adiantaria nada. Ele iria perder essas chamadas. Vamos entender na prática como que funcionaria esse processo. Estamos utilizando a tag latest, que é uma estratégia. Sempre ela vai ser atualizada, vai ter um novo digest.

**[02:31]** Então ela fica como fixa, que não preciso modificar a versão, e ele baixa sempre que tem uma diferença. Então teríamos um docker compose, "-f", apontando para o arquivo, com um "--", na verdade aqui seria o up, depois "-d", "--pull", always. Dessa forma, sempre ele vai verificar no registro se tem uma nova versão. Aí poderíamos passar, obviamente, o no build, né? Tá vendo? Ele vai forçar o pull da imagem. Então, ele puxou a imagem novamente. Pronto. Então, temos aqui Todos os containers estão como up, né? O Postgres não teve nenhuma diferença, o nginx também não, por isso que é bom fixar a versão, inclusive eu até acho que do Postgres eu coloquei sim a versão fixada, que é importante.

**[03:57]** O Nginx e o Postgres não tiveram mudança. Eles estão rodando a uma hora atrás. Então não caíram. Mas o meu app subiu a 17 segundos. Quando ele está iniciando esse app, Aqui, ele parou o antigo. Então, exatamente nessa janelinha de tempo que ele está fazendo esse start, mas antes ele fez o stop. Então, você ficou com a aplicação indisponível. Não tem o que fazer, tá? Porque o docker-compose somente foi criado para esse propósito. Você rodar seus containers numa máquina sem uma orquestração em cima dos contains. A palavra correta é essa. Nós vamos ver isso com o Docker Swarm.

**[04:56]** A questão é que essas janelas de tempo que vão ficar disponíveis às vezes, um segundo, dois segundos, pode ser aceitável para um projeto? Pode. Você quer rodar com containers, tem uma cloud que é de baixo custo, pode valer a pena. Eu conheço muitos alunos e empresas que utilizam dessa forma e cabe muito bem. Às vezes o problema está mais em você tomar decisões, como, ah, eu vou agregar um Kubernetes. e aí você traz custo, complexidade e depois, nossa, eu não estou conseguindo gerenciar tudo isso, já fiz várias coisas erradas. Porque também você tem o abaixo de uma ferramenta na sua mão. Entre isso, eu já recomendei utilizar container autogerenciado, porque você consegue um meio termo, delega suas responsabilidades para a cloud e consegue hospedar projetos complexos também, mas claro, você não tem um controle na sua mão.

**[05:55]** Mas nós precisamos entender essa questão na prática. Ficou claro justamente essa limitação que temos com o Docker Compose. Da mesma forma, se não utilizamos o latest e utilizamos tag... Ah, eu tenho aqui a tag 001, já está funcionando. Agora mudou para 002. O que nós vamos ter que fazer? Um Docker Compose pode fazer o stop do app, até mesmo do nginx e depois o up dos dois ou apenas o up-d do app, porque ele vai identificar uma nova versão As réplicas que estão rodando vai parar e vai levantar a nova. Mas nesse caso, remete a gente fazer a mudança da tag e rodar um ou dois comandos pra poder fazer o novo deploy. Aqui nesse caso, se a gente passasse... Vamos pegar o comando antigo. Aí aqui, no build...

**[07:12]** com "-d pullalways", ele vai tentar baixar e obviamente vai dar erro. Mas ele não vai fazer o build. Ele não conseguiu encontrar o 002. Não precisaria do pullalways, porque como ele vai ver que tem uma versão diferente, ele já vai tentar baixar. A primeira coisa que ele faz é tentar ver se é local. Nesse caso, como eu não coloquei o pool always Não viu o seu local, vai tentar puxar pular o exercício para a questão do latest, porque eu tenho que forçar ele a pegar a tag, porque ele vai ver que tem já essa imagem localmente. Então, isso aqui deixa claro as limitações, então nós já conseguimos alinhar as expectativas. Nós já sabemos que não tem alta disponibilidade, não tem zero downtime, entre outras limitações que depois nós vamos comparar com o Docker Swarm. Então eu sei que é uma ferramenta que me permite rodar containers, Mas vai ter essa janela de tempo que as aplicações vão ficar indisponíveis. Nós não vamos criar nenhuma teoria da conspiração em volta da Cloud, DigitalOcean, em cima da aplicação. É uma limitação da ferramenta. Então, por isso que nós temos que entender estes fundamentos. Porque deixa tudo mais claro e você tem mais confiança na hora de usá-la ou de tomar a decisão de usá-la.

---

← [Rodando Docker Compose em produção](../m10-docker-para-producao/f405-m10-a06-rodando-docker-compose-em-producao.md) · [Arquitetura do Docker Swarm](../m10-docker-para-producao/f405-m10-a08-arquitetura-do-docker-swarm.md) →
