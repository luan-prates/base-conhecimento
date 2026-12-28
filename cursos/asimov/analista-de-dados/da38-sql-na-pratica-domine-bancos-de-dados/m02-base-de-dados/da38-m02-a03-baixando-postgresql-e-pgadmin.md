---
tipo: aula
curso: "Analista de Dados"
disciplina: "SQL na prática: domine bancos de dados PostgreSQL e pgAdmin"
modulo: "Base de dados"
aula: 3
titulo: "Baixando PostgreSQL e pgAdmin"
duracao: "05:49"
status: transcrita
conteudo_id: 854
video_id: "d71dc4ba-05c4-468e-bbab-c69a67706262"
temas: []
---

# Baixando PostgreSQL e pgAdmin

[Analista de Dados](../../00-analista-de-dados.md) › [SQL na prática: domine bancos de dados PostgreSQL e pgAdmin](../da38-sql-na-pratica-domine-bancos-de-dados.md) › [Base de dados](da38-m02-base-de-dados.md)

← [Representação visual da db](../m02-base-de-dados/da38-m02-a02-representacao-visual-da-db.md) · [Possíveis problemas na instalação do pgAdmin](../m02-base-de-dados/da38-m02-a04-possiveis-problemas-na-instalacao-do-pgadmin.md) →

Material: <https://drive.google.com/drive/folders/1gLhyMiPEVr5q8lPBFwGT3rDRnJyp4KJD?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, sejam bem-vindos a mais uma aula do nosso curso de SQL. Eu sou o Rodrigo Vanzellotti e nessa aula eu vou mostrar para vocês como é que a gente vai praticar SQL, porque toda nova linguagem que a gente aprende, é importante que a gente digite essa linguagem, que a gente teste essa linguagem em um ambiente controlado, em um ambiente real, para que a gente entenda onde é que a gente entendeu o conteúdo, onde é que a gente não entendeu e como é que a gente vai aplicar isso. A gente vai praticar num software que se chama PGAdmin, mais especificamente o PGAdmin 4. Ele é um software bem renomado, eu diria assim, no mercado. Eu considero o melhor software de administração de banco de dados voltado para Postgres, de maneira gratuita e local. Só que ele tem um problema muito grande. O PGAdmin é um software muito completo, muito robusto por dentro, só que ele tem uma barreira de entrada muito forte.

**[00:48]** Então ele tem muitos problemas de instalação. Então essa aula pode parecer um pouco chata. Eu vou estar instalando o PGAdmin, que é consequentemente o Postgres, passo a passo aqui com vocês. E se vocês tiverem qualquer problema, eu vou ter uma aula também de troubleshooting, basicamente uma aula de resolução de problemas sobre o Postgres e sobre o PGAdmin, onde eu vou explicar os principais problemas e a solução deles. Então, sem mais delongas, a primeira coisa que a gente tem que fazer para baixar o Postgres é precisar postgres.sql.download no Google. Então eu vou abrir o Google Chrome, que é geralmente o navegador que eu utilizo. Aqui está o meu Google Chrome. Então eu vou vir aqui e vou digitar postgres.sql.download. Então, tendo digitado isso, vocês vão vir nesse link aqui de downloads do site postgres.sql.org.

**[01:34]** Nesse site ele vai ter uma série de opções. Eu aqui estou utilizando o Windows, então eu vou clicar no Windows, obviamente. Vocês podem querer clicar no Linux, no MacOS, tanto faz. Então, pessoal, como eu estou trabalhando aqui no Windows, eu vou simplesmente vir aqui e clicar em Windows. Quando eu clico em Windows, ele vai abrir essa página aqui. Ela pode parecer meio esquisita, mas o que vocês querem está aqui em cima. Download Installer. Então a gente vai clicar em Download Installer. Ele vai nos levar para uma página diferente, que é da EnterpriseDB. E eu vou querer estar baixando a versão mais atualizada do Postgres, que é a 16.1. Provavelmente, ao tempo que vocês estão assistindo isso, pode ter uma versão mais atualizada e eu recomendo que vocês baixem ela. Então eu vou vir aqui e vou clicar na coluna referente, que é a do Windows. Se você tem o Mac, você clica no do Mac. Se você tem o Linux, você clica na do Linux.

**[02:20]** Ele vai baixar um instalador para mim. Esse instalador, ele... Podem ficar tranquilos, ele demora um tempo para baixar. A internet aqui é bem boa e ele já demora uns 30 segundos, mais ou menos. Não vai fechar 30 segundos, mas enfim. Então, quando já tiver baixado o nosso .exe, para a gente instalar o Postgres SQL no nosso computador, a gente vai vir aqui, vai clicar nele. A gente vai vir aqui nos nossos downloads e a gente vai clicar nele. Então ele está aqui nos meus downloads, na pasta de downloads. Vocês provavelmente não estão vendo minha tela agora, ela deve estar preta, mas é porque você está dando permissões para o teu Windows. Normalmente, eu não consigo gravar essa parte da tela. Então, você vai dar as permissões para o teu Windows para iniciar a instalação. Eu cliquei para iniciar a instalação e ele está abrindo aqui o Setup Wizard. Então a gente se encontra nessa tela aqui. Nessa tela, vocês só vão clicar em Next. Talvez esteja escrito próximo aqui. Next. Deixem o diretório como está.

**[03:13]** Eu recomendo que vocês removam o Stack Builder. Então, tira o Stack Builder daqui para não ter que baixar ele. E o pgadmin, ele já vem por padrão. Vocês podem baixar o pgadmin separadamente, eu não recomendo. Então, instale o pgadmin diretamente por aqui e só remova esse Stack Builder. Next. Deixem aqui o padrão que ele se encontra já. Next novamente. Ele fala que aqui eu já tenho um diretório registrado. Então, padrão, porque eu já usei Postgres nesse computador. Eu só desinstalei para mostrar para vocês. Então, basicamente, só vou clicar Next novamente. Next para iniciar a instalação. Setup está pronto e ele vai instalar no nosso computador. Isso daqui vai demorar bastante tempo. Então, vocês vão ter que esperar provavelmente uns 10 minutinhos para ele baixar. Ele pede aqui que a gente tenha certeza que o nosso pgadmin está desligado antes da gente fazer esse processo de upgrade. A gente não instalou o pgadmin ainda, então ele tem que estar desligado. Clica OK e é isso.

**[04:08]** Ele bota aquela mensagem ali porque geralmente você está atualizando o seu Postgres, você está baixando o Postgres para atualizar ele e é importante que o seu servidor esteja desligado para você poder atualizar o Postgres. Então, ele vai estar baixando, é só aguardar. Beleza pessoal, demorou bastante tempo aqui, mas ele baixou. Então, vocês vão vir aqui e clicar em concluir ou finish, só depende da linguagem de sistema operacional e ele deve estar concluído. Então, voltando aqui para o nosso material, a gente baixou o Postgres. Como a gente viu, ele já baixou automaticamente o pgadmin, então a gente não precisa. Então, eu vou vir aqui e vou digitar, aqui na pesquisa do Windows, eu vou digitar pgadmin. Quando eu digito pg, ele já aparece aqui, pgadmin4. Quando eu clico no pgadmin4, ele está abrindo o pgadmin4 para a gente. Demora um tempinho também na primeira vez, mas nada tão representativo quanto a instalação. Então, vamos só aguardar.

**[04:59]** Então, pessoal, ele já iniciou e é aqui que a gente vai trabalhar durante o nosso processo de aprendizado. Primeira coisa que ele pede quando você abre um servidor, ele pede, please enter the password for the Postgres. Então, eu tenho que botar a senha aqui para o meu Postgres. A senha padrão que eu tinha colocado era Postgres. Quando vocês entram, ele pede essa senha, provavelmente vocês vão ter que setar essa senha pela primeira vez, se não, só testa Postgres que ele deve abrir. Essa daqui é a cara padrão do Postgres. Talvez vocês não tenham conseguido baixar. Se vocês não conseguiram baixar, a gente vai se encontrar na próxima aula, onde eu vou mostrar para vocês quais são os prováveis erros que vocês tenham passado e como solucionar eles. Então, eu aguardo vocês na próxima aula para quem não conseguiu ainda baixar. E na próxima aula, se vocês não conseguirem baixar, vocês voltam nos comentários e a gente debate melhor o problema de vocês. Então, muito obrigado e até a próxima.

---

← [Representação visual da db](../m02-base-de-dados/da38-m02-a02-representacao-visual-da-db.md) · [Possíveis problemas na instalação do pgAdmin](../m02-base-de-dados/da38-m02-a04-possiveis-problemas-na-instalacao-do-pgadmin.md) →
