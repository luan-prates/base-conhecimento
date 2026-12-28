---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 8
titulo: "Integrando MySQL com Keycloak"
duracao: "13:49"
status: transcrita
conteudo_id: 10865
video_id: "06a56d7a-8879-4852-8491-b8060b5af6ff"
temas: []
---

# Integrando MySQL com Keycloak

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

← [Rodando Keycloak com Docker Compose](../m01-introducao/f328-m01-a07-rodando-keycloak-com-docker-compose.md) · [Código-fonte](../m02-codigo-fonte/f328-m02-a01-codigo-fonte.md) →

## Transcrição

**[00:00]** Salve 10, beleza? Continuamos essa saga aqui no Kikloke. Continuando a nossa saga, na verdade, no admin do Kikloke. Na última aula, nós rodamos o Kikloke pela primeira vez com o Docker, deu tudo certo, vimos que a configuração é muito simples. O nosso Docker Compose está pequenininho, aqui apenas com 12 linhas. Mas a gente rodou o Kikloke com o banco de dados H2. Você pode pesquisar um pouco mais sobre ele, você pode usar em qualquer aplicação também como alternativa ao SQLite. Mas esse H2, ele está dentro do container a qualquer momento, por qualquer motivo, o container pode morrer.

**[00:45]** Lembre-se da lição de Docker que a imagem é eterna e o container é efêmero. No container, a gente não pode ter dó nem piedade, ele vai morrer em algum momento. Ele não tem uma vida muito longa. Então, eu não quero continuar aqui o curso trabalhando com o H2, porque a qualquer momento, inclusive, aqui na minha máquina, que eu vou executar qualquer coisa, eu vou perder todas essas configurações, a gente vai criando usuário, client e outras coisas. Então, eu quero ter um banco de dados para poder trabalhar. Então, nós temos aquelas funcionalidades, segundo a página da documentação do Kikloke, que eu mostrei na aula anterior. A gente tem todos esses bancos de dados aqui, nós podemos conectar.

**[01:33]** Nós vamos escolher um banco de dados. Qual banco de dados que nós vamos trabalhar? O MySQL. É um banco que todo mundo um dia já mexeu com esse cara. Então, a gente vai pegar aqui essas variáveis, eu vou aproveitar que já tem ali, fica fácil para poder digitar. Então, nós temos que colocar essas variáveis aqui, para poder fazer a conexão com o nosso banco de dados. Então, eu vou pegar toda essa galerinha aqui, coloco um traço. Pronto, todo mundo já virou variável de ambiente. Então, para o caso do MySQL, eu vou colocar aqui DB, normalmente eu gosto de colocar DB, então vai ser DB. Eu vou pegar uma imagem do MySQL 8, 8.0.30, traço Debian.

**[02:20]** 8.0.30, traço Debian. Essa aqui é uma outra dica também, quando você está usando o MySQL, dê preferência para as imagens Debian, porque são imagens de MySQL menores. E, claro, que vai ser muito útil usar imagens menores com o Docker. Inclusive, essa 8.0.30, não estou colocando ela à toa, porque já tem na minha máquina também. Mas se você quiser usar qualquer versão da 8, não tem problema, não. Não preciso colocar a porta, porque eu não vou acessar na minha máquina. O que eu preciso de colocar é as variáveis de ambiente, não preciso de todas essas variáveis, e user, password, não preciso. O database vai ser próprio que cloaking e o MySQL root password, que a gente vai usar o usuário root como referência, vai ser próprio root para poder ficar fácil.

**[03:09]** Então, aqui nas variáveis, primeira coisa, qual é o vendedor do banco, que vai ser próprio MySQL. Já o DB URL não vai ser localhost. A gente tem que sempre lembrar da questão do Docker, localhost diz respeito ao próprio container, colocando ele, nunca iria sair para puxar para cá, tem que ser um nome que é reconhecido na rede do Docker, que é o próprio DB, existe outras formas também, mas o DB que é reconhecido aqui. Nessas versões mais novas do que cloaking, mudou muito a forma de configurar a URL. Antes era separadinho, agora a gente coloca tudo aqui, exceto o usuário e senha. Então, a gente vai usar lá o JDBC, é exatamente o que o compiler está apontando aqui.

**[03:58]** Então, a gente usa lá o driver MySQL JDBC do Java, isso aqui é até legal, porque permite que você use outros drivers do Java para poder conectar com banco de dados e etc. Então, isso aqui é uma DSN, eu aponto para o endereço que vai ser o DB na porta 3306, barra qual é o nome do banco de dados que é que cloake. Aí, vem a senha, o melhor usuário como root, e a senha como root também. Esse hostname não precisa, porque a gente está rodando em localhost, e agora tem que tomar cuidado aqui com uma situação, que é a ordem de execução desses containers, porque eles não podem executar em paralelo.

**[04:45]** O que cloake vai precisar é que o MySQL esteja pronto para que ele consiga fazer a configuração inicial, ou depois que o banco já estiver criado, ele precisa que o banco esteja disponível para poder rodar a aplicação. Sem isso, a gente não consegue rodar. Você deve ter aprendido, vou refrescar a memória de vocês sobre o Depends On, que a gente consegue colocar assim. Esse... que cloake depende do banco de dados, mas esse Depends On é perigoso, porque o Docker só vai fazer com que o container do banco inicie antes do que cloake. Mas isso não garante que o banco de dados já esteja disponível para o que cloake poder rodar.

**[05:34]** O banco de dados inicia, o container inicia, e essa é a condição para o container do que cloake iniciar, mas se o banco não estiver ok, o que cloake roda, não consegue conectar e vai crachar. Então, nós temos algumas alternativas para poder trabalhar com essa execução ordenada. A gente precisa ver se o banco de dados está ok, se a porta 3306 está disponível. Eu poderia criar um Dockerfile personalizado com a imagem aqui do que cloake, colocar um 848, a gente colocou isso lá no módulo de Docker, mas eu não quero criar um Dockerfile personalizado. Eu quero deixar esse Docker Compose aqui bem limpinho.

**[06:20]** Então, tem um health check, verificação de saúde do container, que nós podemos adicionar aqui até uma configuração que vai agregar valor para o curso. Então, eu vou fazer o seguinte, eu vou chegar aqui embaixo e vou adicionar o health check. O Copilot vai até... me dar essa configuração aqui, que é o que eu quero rodar para poder garantir que o MySQL está de pé. Então, com essa configuração que nós temos aqui, inclusive, eu não preciso ter dez tentativas. Ele vai rodar esse comando, que é o MySQL admin com o ping para localhost. Isso aqui só vai... o comando só vai dar certo se o banco de dados estiver disponível.

**[07:06]** Agora, o intervalo aqui, o timeout não precisa disso tudo, e o intervalo pode ser de... sei lá, de 10 em 10 segundos. Tá bom, então, de 10 em 10 segundos, ele vai ficar executando esse comando aqui, que não tem nenhum custo de processamento. Para a gente, é um comando bem simples e vários outros comandos estão executando na máquina da gente que a gente nem sabe. Então, não precisa ficar com receio, isso aqui não vai trazer nenhuma carga para o nosso container. Aí, aqui, eu vou fazer diferente. Eu vou falar assim, tá? Eu vou depender aqui do DB, mas aí eu vou acrescentar o condition, service e health, que vai estar ligado com esse health check aqui.

**[07:51]** Então, o container só vai iniciar agora se o meu MySQL estiver devidamente pronto. Show de bola. Então, vamos executar aqui os nossos containers. Eu vou fazer um down só por segurança. Inclusive, eu vou fazer outra coisa também que eu tinha esquecido aqui, que é o volume, porque senão daqui a pouco a gente vai perder o nosso banco de dados, eu vou perder o banco de dados e vou ter que criar as coisas de novo. Então, eu vou criar aqui um .docker dbdata, que é o que, normalmente, eu faço nos meus projetos. E eu já vou adicionar aqui um git ignore para eu poder ignorar isso aqui e já me livrar dessa pasta no controle de versão.

**[08:37]** Então, dbdata. Maravilha. Então, vamos lá. Vamos executar. Essa primeira execução vai ser um pouquinho mais demorada porque o banco de dados está iniciando ali. A gente vê que o QClock nem rodou ainda. Agora, depois que ele está disponível, sim, aí o QClock começou a rodar. Então, ele vai começar a configuração dele ali, vai rodar as migrações para poder criar as tabelas. Inclusive, esse errinho que aconteceu aqui, a gente consegue... Isso não tem interferência no funcionamento do MySQL, ele nem vai atrapalhar o QClock.

**[09:23]** A gente vai adicionar uma opção depois ali. Olha só, ele está criando as tabelas e tal. A gente pode ver aqui que o banco QClock já está operando. Significa que ele está trabalhando aqui com o banco de dados. Enquanto ele não mostrar aquela mensagem lá que ele está disponível em modo desenvolvimento, não adianta nem testar, ele não vai funcionar. Mas o bom é que uma vez que a gente tem aqui o banco de dados agora, a próxima vez vai ser bem mais rápido. Ele demora aqui um pouquinho. Ele identificou o MySQL e tudo mais, tem outros logs aqui para cima. Estou deixando a aula rolar, que está demorando, para vocês poderem ter mais ou menos a ideia de quanto tempo vai demorar.

**[10:12]** Agora, sim, ele está rodando em modo desenvolvimento. Show de bola. Então, vamos, inclusive, fazer uma segunda execução antes de testar. Posso parar tudo aqui e vou rodar de novo. Agora tem que ser bem mais rápido. A MySQL está de pé, aí o QClock vai executar lá. O health check executou bonitinho e a gente já está com o servidor aqui de pé, show de bola. Então, estou aqui com o QClock, iniciando aqui. Vamos criar um usuário teste aqui só por brincadeira. Vou adicionar um novo usuário, coloco o teste aqui, sai lá embaixo e armazenar.

**[11:00]** E aí nós podemos criar um novo terminal. Quero acessar lá o meu MySQL, então vou colocar aqui db. Vamos fazer o MySQL menos o root, menos proot e um show databases. A gente vai ter lá o QClock, vou fazer um use QClock. A gente vai ver uma aranhada de tabelas que o QClock tem. Não são poucas, porque é um byte de um servidor de identidade. Então, nós temos todas as tabelas aí em maiúsculo. E a tabela de usuários é essa user entity aqui. Vamos até fazer uma brincadeira de fazer um select. Nela, select asterisco from, e user, aí tem que ser maiúsculo, user entity.

**[11:48]** Nós vamos ver aqui, cadê a palavrinha? O admin está aqui, porque está tudo bagunçado, por causa do tamanho da minha tela. Tem aqui o admin e tem aqui o teste. Então, o banco está acessível, já está funcionando com o volume e tudo mais. Então, vamos trabalhar com essa configuração durante o curso. Para finalizar a nossa configuração do MySQL, nós vamos adicionar aqui essa opção de segurança. Na verdade, nós estamos desabilitando restrições do MySQL, porque elas estão sendo incompatíveis para a execução do container. Isso aqui não seria nada recomendável de você fazer em produção, mas em desenvolvimento não tem nenhum problema.

**[12:37]** Então, esse comp aqui no confined está sendo desabilitado. Aí, a gente pode rodar novamente aqui a nossa aplicação, só para ver se deu tudo ok e etc. Inclusive, eu posso até fazer um down agora, porque como eu tenho o meu volume, não vai mais demorar, porque o MySQL vai subir totalmente rápido aqui. Já está disponível. E aí, o meu health check vai... Na verdade, eu posso até reduzir esse health check aqui. Poderia colocar cinco segundos. Ele está demorando dez segundos para começar a executar o health check. Pronto, já está disponível ali novamente.

**[13:26]** Nós temos que chegar lá na aplicação e ver que o usuário teste não morreu. O usuário teste não pode ter morrido. Então, ele continua aqui bonitinho, show de bola. Então, a nossa configuração já está feita aqui. Nós até aprendemos algumas coisas a mais com o Docker. Show de bola, pessoal. Então, vamos continuar a nossa saga. É isso aí e até a próxima.

---

← [Rodando Keycloak com Docker Compose](../m01-introducao/f328-m01-a07-rodando-keycloak-com-docker-compose.md) · [Código-fonte](../m02-codigo-fonte/f328-m02-a01-codigo-fonte.md) →
