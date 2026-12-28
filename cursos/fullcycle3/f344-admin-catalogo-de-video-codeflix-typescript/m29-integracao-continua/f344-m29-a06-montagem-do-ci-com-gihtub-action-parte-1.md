---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 6
titulo: "Montagem do CI com Gihtub Action parte 1"
duracao: "24:54"
status: parcial
conteudo_id: 12224
video_id: "e78471f5-2cb5-45ae-8e9d-40d27d790ce8"
temas: []
---

# Montagem do CI com Gihtub Action parte 1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Criando docker compose para o CI](../m29-integracao-continua/f344-m29-a05-criando-docker-compose-para-o-ci.md) · [Montagem do CI com Gihtub Action parte 2](../m29-integracao-continua/f344-m29-a07-montagem-do-ci-com-gihtub-action-parte-2.md) →

## Transcrição

> A legenda da plataforma termina em 20:27 de 24:54. O restante está pendente.

**[00:00]** Salve das belezas, continuamos a saga aqui no nosso CodeFlix, assistindo o catálogo. Agora chegou a hora do CI. Então, nós vamos montar ali o nosso manifesto YAML com GitHub Action para poder desencadear no CI. E apesar da gente não ficar trabalhando aqui com pull request, a gente vai deixar ali configurado que vai desencadear quando você faz uma pull request de um branch se você está fazendo uma correção ou criando uma nova feature ou ali diretamente para o próprio main. Então, bora aqui para o nosso repositório do curso. A gente está já no final. Então, nós podemos criar as nossas actions criando YAML, mas a gente consegue já ter um manifesto do Docker porque tem várias possibilidades.

**[00:54]** É bom a gente já criar um esqueleto. Eu, normalmente, tenho feito isso para poder ser mais eficiente. Então, a gente tem aqui... Eu acho que não é esse aqui de Docker. Deixa eu ver se é esse aqui. Não, não é esse aqui, não. Tem um outro de Docker aqui. Eu acho que é esse. Você vai pegar aqui e tal, assinar. É isso aqui mesmo. Então, a gente poderia até usar o VSCode online para poder ficar brincando com isso, mas eu vou usar o local mesmo. Então, eu vou fazer o seguinte. Vou copiar aquilo ali.

**[01:39]** Vamos tirar tudo que está aqui. Aí, eu vou colocar .docker... Melhor, .github. Aí, tem que ter a pasta workflows. E a gente cria um CICD aqui. A nossa ideia é colocar tudo num lugar só. Apesar de a gente não fazer o CD, eu vou deixar uma etapa ali. Se quiser fazer o CD, você pode fazer. Então, a primeira coisa que eu vou fazer aqui é colocar CICD. Não quero esse schedule aqui, para não ter nenhum agendamento. Então, a gente vai acabar tendo a incidência dos jobs aqui quando eu fizer um job.

**[02:27]** Então, a gente vai colocar CICD. Quando eu fizer uma mudança no main, pode ter tags, também não tem problema nenhum. E quando tiver uma pull request, que eu vou fazer para o main. Então, está ótimo. Como eu falei para vocês que a gente vai usar o GitHub Packages, então, está aqui o registro já configurado, que é o ghcr.io. Quando a gente criar o nosso manifesto, ou melhor, quando eu criar a imagem, ele fica aqui. Não tem nada ainda, né? Então, ele vai ficar acessível.

**[03:12]** Detalhe importante sobre o GitHub Packages é que para repositórios públicos, ele é gratuito. Então, você pode subir as suas imagens sem custo nenhum. Então, o nome da imagem vai ser o próprio nome do repositório. Você pode mudar isso aqui, mas essas variáveis aqui já são objetos que nós já conseguimos capturar aqui no meio do CI. Então, eu vou ter um job que vai ser o CI. Vai rodar em cima do Ubuntu. Aqui já está bom demais. Aí ele vai ter esse ambiente aqui, que tem essas permissões.

**[03:57]** Isso aqui é mais por causa aí do próprio... da própria questão das imagens. Beleza. Aí ele vai fazer aqui essa assinatura de imagem. Eu vou deixar essa assinatura aqui. Ele gera um hashzinho para ela. Aí vai ter o buildx. O buildx é justamente o docker build que ele vai habilitar, mas o buildx é o build melhorado. Nós temos performance e mais um monte de outras coisas. Aí vai ter aqui o log no registry do próprio GitHub aqui. Essa action vai fazer o log. Eu pego o registry, que é GitHub Packages, passando aqui o meu usuário, que é o GitHub Token que está relacionado com a minha conta.

**[04:48]** Eu já posso publicar aqui das etapas a imagem lá. Essa extração aqui de metadados, a gente pode colocar tags, labels aí com as imagens. Eu não vou trabalhar com isso aqui. Eu vou retirar essa parte. Não vejo necessidade para esse nosso exemplo. Aí vem a primeira parte aqui, que vai ser fazer o build da nossa imagem. Então, olha só o que ele está fazendo. Ele está pegando o docker file e fazendo o build dele, e ele já faz o push.

**[05:34]** E depois ele assina. É aqui que termina. Aí o nosso propósito aqui vai ser fazer uma pré-release, ou seja, fazer o build do docker file prod do development. A gente vai parar só no development para poder rodar os testes, e depois nós vamos continuar a fazer o build para poder terminar esse processo. Então, o contexto vai ser o ponto, que vai ter acesso ali a toda a árvore de projetos. O push vai ser falso, por padrão. E agora que vem a parte de tags. Isso aqui é um macete, é uma maldade, como o pessoal diz aqui em Minas, que a gente vai fazer.

**[06:26]** Olha só. Toda vez que você faz um docker-compose up, o docker-compose... Deixa eu fechar essa partezinha aqui. O docker vai gerar o nome do container, que vai ser a pasta que você está. Então, vai ser microvideos-admin-typescript. Underscore o nome do service, que está definido aqui. Então, vai ser exatamente esse padrão. Então, a princípio, eu quero que ele defina o nome da imagem, que vai ser o nome da pasta que eu estou, underscore-app. Porque depois, mais pra frente, quando eu rodar o docker-compose, ele não vai recompilar, ele não vai fazer o build novamente.

**[07:18]** Isso aqui seria ruim, porque ele iria fazer o build e iria chegar até o production, que é o que a gente não quer. Então, ele já vai usar o que já está pronto. Beleza. Então, aqui em tags, na verdade, eu vou colocar um env.foldername, que é o que já está... Na verdade, eu vou fazer o seguinte, eu vou duplicar isso aqui. Já estou com a ideia de uma outra coisa. Porque o nome da imagem, eu vou deixar o próprio repositório. E o foldername, que vai ser justamente esse hackzinho que a gente está fazendo.

**[08:06]** Para não gerar confusão. Isso aqui é muito bacana, pessoal. Ele vai usar o cache de coisas que já estão no próprio GitHub Packages. E como nós estamos rodando esse negócio dentro do próprio GitHub, vai ser muito mais veloz. Ah, eu posso mandar a minha imagem lá para o Docker Hub. Sim, posso usar o Docker Hub. Ótimo. Container Registry. Mas aí a gente vai ter uma latência um pouco maior. Então, por isso que o GitHub Packages, no mínimo, para você poder usar como cache, já vai fazer com que você produza a sua imagem muito mais rapidamente. Então, tenho tags aqui.

**[08:51]** Labels, não tem necessidade nenhuma. E nós vamos acrescentar aqui uma informação que vai ser o load.guatru. Porque aqui ele faz o build, mas ele não carrega essa imagem ali para as configurações do Docker. Eu quero que ele carregue justamente porque mais à frente eu vou fazer o Docker Compose Up para ele poder reusar, senão ele não vai conseguir reusar. Aí eu passo que o Dockerfile vai ser o DockerfileProd, porque senão ele vai usar o Dockerfile padrão. E o target, aqui está o segredo, vai ser o development, que é o mesmo nome que está aqui. Ele vai parar no development. Então, está aqui a nossa etapa que é apenas...

**[09:38]** Vamos colocar aqui, build, development. Deixar bem claro essa intenção que a gente está fazendo. Aqui eu não vou trabalhar ainda. A próxima etapa, então... Deixa eu só ver para trabalhar alinhadinho aqui. A próxima etapa vai ser um name up containers. Deixa eu ver se estou alinhado. O YAML é ruim disso, né? Aí aqui nós vamos colocar um comando direto. Que vai ser o docker-compose.

**[10:25]** Acho que ele já tem o docker-compose 2. Provavelmente. docker-compose-f docker-compose.ci YAML up-d. Eu não posso deixar esse terminal preso, então tem que ser com detach. E ele vai subir os containers para a gente. Então, pensando aqui nos containers subindo, que inclusive tem aqui as dependências, seria bom que a gente olhasse se o Rept-me-Q e o MySQL estão disponíveis. Porque mesmo colocando essas dependências aqui, não garante que o servidor do banco de dados já está rodando.

**[11:15]** Não garante também que, por exemplo, o Rept-me-Q, o servidor dele, já está rodando. A gente poderia colocar um health-check, que seria uma atualização importante, que aí o app só subiria mesmo depois que eles estivessem ok. Mas eu estou preocupado mais aqui com o MySQL. A gente consegue verificar se ele está rodando apenas com um container. Aqui com o MySQL, a gente consegue verificar se ele está rodando apenas com um comando mais simples, que é o que eu vou fazer. Então, eu vou colocar aqui um nome da tarefa, que vai ser wait for MySQL. Então, o nosso objetivo aqui é fazer exatamente o que o compile está fazendo, mas eu quero conferir se ele colocou realmente correto.

**[12:01]** Então, eu vou fazer um exec-t do db, que o nome do serviço é db. Aí eu vou rodar esse comando aqui, mysqladmin, porém o comando está errado. Vou fazer um ping, menos menos silent, menos menos wait, 30, para ele esperar 30 segundos. E a gente vai passar o menos o root, menos p root. Então, isso aqui já nos devolve se o banco de dados está acessível através do MySQL admin. A gente está tentando ter uma resposta ali do servidor.

**[12:46]** Beleza. Então, depois que a gente fez essa tarefa aqui, nós já estamos livres para poder testar. Mas a gente vai fazer mais algumas coisas ainda. Eu não quero alongar essa aula. Então, vamos fazer o seguinte. Eu já tenho essa primeira parte, que já ficou claro aqui as minhas intenções. Vamos fazer o commit disso aqui. Então, como eu posso errar bastante, porque essas coisas nunca acontecem de primeira, a gente sempre faz... Eu vou fazer aqui a seguinte... Está até na memória. Inclusive, isso aqui, que é uma correção que eu tenho que fazer na tipagem, no que não vai mudar.

**[13:32]** Depois eu desfaço e faço um commit só. Mas, beleza. Então, ele vai mandar lá para o meu GitHub. Vamos voltar aqui para o repositório. Aí vai ter o CI aqui. Então, nós temos o CI rodando primeiro. Depois a gente vai ter lá o CD. Então, aqui ele está levantando... Vou tentar dar mais dois zooms aí para vocês poderem enxergar. Ele logou lá no GitHub Packages e foi fazer aqui o build. Ele está falando que o nome do repositório precisa ser...

**[14:22]** Lauer Case. Meu Deus! E agora, José? Só porque tem o FC3 ali, né? O que eu vou fazer, então? Que restrição! Se eu mudar aqui o link, ele vai acabar tendo... mudanças aí para vocês. Eu vou fazer o seguinte aqui. Eu vou fazer um fork. Esse fork vai acabar sendo público. Deixa ele fazendo o fork aí.

**[15:10]** Tá. Então, agora aqui na minha conta, eu tenho condições de mudar o nome desse repositório. Eu posso colocar FC3, né? Vamos fazer aqui o rename dele. Agora tudo minúsculo. E eu posso pedir para ele... Ao invés de pedir, eu vou pegar isso aqui. Vou fazer um git remote add fork. Aí eu faço um git push fork. Ou melhor.

**[15:55]** Git push fork, né? Main. Beleza. Só queria ver se estava tudo ok aqui, porque a gente vai ter que brincar com isso. Ele já vai estar com as actions aqui. Tem como a gente forçar... pela primeira vez. Eu queria forçar aqui pela primeira vez. Tenho ação, new workflows.

**[16:44]** Posso fazer um commit empty para enviar para lá. Ou posso simplesmente... Vou só... Como eu estou fazendo o change mesmo. Você consegue fazer um commit empty só para poder colocar o CI. Aí ele desencadearia aqui, mas... Na verdade, eu tenho que fazer... Na verdade, eu tenho que fazer um... Push fork agora. Fiz uma mudança e ele não foi ainda. Pronto.

**[17:35]** Então agora ele vai desencadear o CI aqui. Ou pelo menos deveria. Coloquei aqui tudo bonitinho. Por que ele não... Ah, demorou. A gente já fica ansioso na hora de... Não espera, né? Agora sim, ele começou a fazer o build. Vamos ver se vai de primeira. De primeira não foi. Sempre tem uma questão... Principalmente para essas coisas de CI, ECB.

**[18:23]** Funcionar de primeira é porque você copiou o código e a mesma coisa. Está exportando ali os layers. Então... Deu certo o build. Esse import to dock é aquele load through. Que ele vai carregar essa imagem ali... Para dentro ali do dock que está rodando... Dentro da máquina que está rodando o CI. Aí o up vai bem rápido. Aí deixa ele fazer ali o export. Ele tem os layers também. Aí agora... Ele está fazendo o pooling do... MySQL. ... E por algum motivo aqui...

**[19:21]** Ele acabou... Ele fez errado aqui. Eu tenho que corrigir isso aqui. Ele está compilando a imagem inteira. Ele acabou indo... ... O up não pode fazer isso. No folder name... Eu coloquei o app aqui no final. Ah, na verdade aqui pessoal... Tem que ser .name aqui. Ele vai pegar o nome da pasta correto.

**[20:06]** Na verdade aqui vai ser... EventRepositoryName. Então vamos lá. Bom que agora, como tem o cache ali... Ele vai ir bem mais rápido. Na verdade eu coloquei errado. Pera aqui é event. ...

---

← [Criando docker compose para o CI](../m29-integracao-continua/f344-m29-a05-criando-docker-compose-para-o-ci.md) · [Montagem do CI com Gihtub Action parte 2](../m29-integracao-continua/f344-m29-a07-montagem-do-ci-com-gihtub-action-parte-2.md) →
