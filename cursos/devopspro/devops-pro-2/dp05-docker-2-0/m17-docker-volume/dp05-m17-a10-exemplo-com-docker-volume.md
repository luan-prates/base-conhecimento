---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Docker Volume"
aula: 10
titulo: "Exemplo com Docker Volume"
duracao: "16:13"
status: transcrita
conteudo_id: 532
video_id: "28fa08d0-2d4d-4fd9-8f37-b6798e7f6186"
temas: []
---

# Exemplo com Docker Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Docker Volume](dp05-m17-docker-volume.md)

← [Como fazer backup de um Docker VOLUME](../m17-docker-volume/dp05-m17-a09-como-fazer-backup-de-um-docker-volume.md) · [Storage tmpfs](../m17-docker-volume/dp05-m17-a11-storage-tmpfs.md) →

## Conteúdo

```text
CREATE TABLE pessoa (
    color_id INT GENERATED ALWAYS AS IDENTITY,
    color_name VARCHAR NOT NULL
);
```

## Transcrição

**[00:00]** Legal, então agora você já sabe trabalhar com o volume bind e também com o volume. Lá atrás, a gente trabalhou com o banco de dados MySQL rodando aqui em containers, a gente viu que parece que você está executando localmente na sua máquina, instalado na sua máquina por conta do port bind, mas a gente tinha o problema de que se o container fosse eliminado, eu perdia ali as informações. Por quê? Não estava utilizando o volume, o container era efêmero, a camada de leitura escrita criada ali em cima da imagem, quando eu estou executando um container, é eliminada. Mas agora você sabe como manter esses dados persistidos. Seja criando o volume gerenciado pelo Docker ou fazendo o mapeamento direto com o diretório na sua máquina.

**[00:48]** Vamos exercitar isso agora, mas eu não vou utilizar aqui o MySQL, agora vamos mudar um pouquinho o banco de dados, vamos trabalhar com o Postgre. Então, eu vou compartilhar aqui a minha tela com você e vamos fazer aqui agora a execução do banco Postgre na máquina aqui, utilizando o container, só que persistindo os dados. Vamos fazer das duas formas, tá? Vamos criar aqui primeiro utilizando o bind de volume. Para isso, eu vou utilizar o comando docker container run, para executar o container, vou utilizar o "-d", para ele entrar em modo de teste, de modo dimon, para ele executar o container em background, sem travar aqui o meu terminal, e eu preciso, assim como eu fiz lá no MySQL, eu preciso definir as variáveis de ambiente no meu container para poder configurar o meu container, colocar ali as informações que eu preciso de senha de usuário, banco que vai ser criado e tudo isso. E para isso, você já sabe, nós vamos na documentação da imagem que nós vamos utilizar, que no caso aqui é o post. E essa documentação está lá no docker hub que é o registro de imagens aí mais utilizado então vamos nesse cara eu vou ver aqui na minha tela no meu browser vou abrir aqui hub.doc não preciso tá autenticado então não preciso me preocupar então vou botar aqui postgre e ver aqui ó eu tenho postgre s que é a imagem que eu vou utilizar.

**[02:25]** E vindo aqui na documentação, em variáveis de ambiente, cadê aqui, ó, em variáveis de ambiente, eu tenho aqui, ó, a senha do post, eu tenho o usuário, eu tenho aqui o post de DB, tenho todas as informações que eu preciso, certo? Aqui, no caso, eu só vou colocar o post password não vou colocar aqui mais nada beleza só esse carinha aqui então eu vou adicionar aqui opa a variável de ambiente passando aqui o menos é certo colocando aqui e aí eu vou botar aqui simplesmente... Opa! Tá em caixa alta aqui. Vou botar aqui simplesmente minha senha. Tão simples quanto isso.

**[03:12]** Vou passar aqui o "-p", pra fazer o bind de porta, né? Pra vincular a porta da minha máquina local com a porta do container, que aí dessa forma eu consigo acessar o banco de dados que tá lá no container. Aqui no caso, a porta do post vai ser a 5, 4, 3, 2. Então, eu vou botar aqui 5, 4, 3, 2 também, para realmente simular que eu estou em um ambiente local. Então, eu vou utilizar a mesma porta aqui na minha máquina, a mesma porta do container. Poderia ser outra porta, aí é com você. E aqui, eu preciso agora definir aonde eu vou persistir os dados do banco, as informações do banco, onde é que eu vou mapear o storage, o volume aqui na minha máquina ou gerenciado pelo dock no diretório lá do container, para não perder as informações.

**[04:03]** Aqui no caso, vamos fazer primeiro aqui utilizando o volume bind vamos vincular aqui com o diretório aqui da minha máquina então eu posso utilizar aqui o "-v", ou posso utilizar o mount aqui vamos fazer com o mount né já a gente no vídeo anterior a gente usou o "-v". Vamos utilizar agora aqui o mount. Vou definir aqui o bind. Vou definir aqui o meu source. E aí eu vou colocar aqui em esquema. Botar aqui o pwd. Colocando aqui em seguida. Vamos botar aqui db underscore vol. Para definir aqui o volume do banco de dados E agora eu vou definir o meu target Qual vai ser o diretório do container que eu vou mapear Aqui o diretório da minha máquina local No caso aqui eu vou botar o do postgri que é o barra var Barra lib Barra postgri o do Postgre, que é o barra var, barra lib, barra, opa, barra postgre sql barra data. Fabrício, onde é que você pega essa informação?

**[05:14]** Na documentação tem aqui, cadê? Vamos ver aqui, parará, aqui, ó. PGData, eu tenho como, inclusive, definir, mas ele mostra que é o default, certo? Onde eu persisto os dados de forma padrão, mas eu posso mudar aqui também com essa variável de ambiente, pgData, certo? Então, é aqui o diretório, beleza? E aqui eu vou utilizar a imagem do postGriSQLsql, postgri-sql. Aqui eu vou deixar o latest, vou deixar assim com o latest mesmo, não tem problema, aqui é só o exemplo, mas você pode colocar aqui a versão também. Executo, opa, vamos ver o que houve aqui de errado.

**[06:00]** Deixa eu botar aqui o comando. deixa eu botar aqui o comando a papá a não fechei aqui na a as aspas aí do pwd vai certo dá certo beleza agora sim a deixa eu ver bairro de sânchez no bairro de sânchez dos notas a eu não criei o diretório dbvol mkd dbvol, faz certo que dá certo, agora vai agora foi, faz certo que dá certo, brother, cria o diretório que vai funcionar de boa vamos lá, executo ele vai baixar aqui a imagem pra mim do postgri, e depois ele vai executar o banco de para mim, do PostGrid, e depois ele vai executar o banco de dados.

**[06:50]** Beleza, vamos ver aqui o Docker Container LS, está lá o container rodando, eu vou utilizar aqui o Debit, como client do banco de dados, você pode utilizar o client que você quiser para o banco de dados, não tem problema nenhum, vai funcionar com com qualquer um que utilize o Postgre. Eu já tenho aqui um criado, eu vou excluir para a gente fazer do zero. E aí eu vou criar aqui, Postgre SQL. No caso, vai ser localhost, o banco de dados vai ser o Postgre, o nome de usuário vai ser o Postgre, que eu não alterei o usuário. E aqui a senha vai ser minha senha, certo? Vou testar a conexão ela funcionou vou concluir e aí beleza agora executa aqui o banco de dados está criado aqui aqui no caso não tenho nenhuma tabela mas vamos fazer aqui uma simulação deixa eu ver aqui eu vou executar aqui um comando entrar no editor sql vou abrir aqui o script e vou criar aqui uma tabela botar aqui create table certo aí eu vou criar uma tabela aqui chamado pessoa certo dessa forma aqui beleza e aí eu vou colocar aqui é sei lá id opa vou colocar id vou botar aqui id underscore pessoa certo botar aqui id pessoa botar aqui aí de pessoa, vou botar aqui int, generated, certo?

**[08:26]** Always, vou botar aqui as identity, certo? Dessa forma aqui. E aí agora eu vou botar aqui também o name, vou botar aqui nome, né? Vou botar aqui nome, vou botar aqui como um varchar e especificar aqui como not null. Dessa forma aqui. Vou botar agora, ah, aqui no caso não é chaves, né? É parênteses, faz certo que dá certo, né? Beleza. Aqui, dessa forma. Executo aqui o script. Beleza. Vamos ver aqui o que rolou. Vamos ver se atualizou aqui beleza, tá lá, minha tabela pessoa criada agora, vamos fazer o seguinte eu vou deletar aqui esse cara, vou vir aqui docker container rs vou deletar aqui o meu container docker container rm, vou deletar aqui o meu container docker container rm menos f, passando aqui o meu id, executo beleza, o banco vai estar fora o banco aqui vai estar fora aqui, deixa eu tentar conectar novamente, deixa eu tentar aqui abrir, vou executar aqui ver dados, ele não vai conseguir executar aqui ver dados ele não vai conseguir conectar lá beleza não vai realmente porque cara não tem aqui né o banco de dados não tá aqui criado né não tá rodando agora eu vou fazer o seguinte se eu vir aqui executar de novo comando na mapeando aqui o volume que eu acabei de mapear a de novo ele vai

**[10:09]** funcionar agora eu ver de novo a eles fechar aqui botar aqui verdade a em funciona o banco voltou com a tabela criada tudo certinho só não tem dado porque realmente eu não tinha inserido. E se eu vir aqui, vou mostrar aqui no Visual Studio, eu tenho aqui o diretório dbvol criado, que ele não está acessando. Deixa eu vir aqui. Mas ele não está acessando. Se eu vir aqui, ls, botar aqui, ó, dbvol está aqui, vamos entrar aqui em dbvol, ls, opa, cadê, ah, porque eu não tenho permissão, putz, né, estou com um root, se eu vir aqui, ó, ls menos l, né, ele foi criado aqui, ó, Fabrício Veronese mas se eu vir aqui cadê? dbvol ele não me dá permissão porque os arquivos estão criados lá como root então o que eu vou fazer?

**[11:15]** eu vou entrar aqui como sudo su vou entrar aqui como root beleza e agora se eu vir aqui rs dbvol eu consigo acessar poderia mudar aqui também a parte de permissionamento que aí eu conseguiria fazer de boa poderia acessar aqui de boa certo vou até fazer Cadê isso? CH. Cadê? CH mod. Vou botar aqui 777. Não faço isso em casa, pessoal. Tem que botar como sudo. Se eu vir aqui agora, consigo entrar. Assim. Melhor. Beleza?

**[12:09]** Então, aqui eu já tenho o volume utilizando aqui o bind mapeando no diretório local. Agora, vamos fazer o seguinte, vamos mudar esse cara. Vamos fazer agora, né? Utilizando o volume gerenciado. Eu vou vir aqui, docker container ls. Vou matar esse container. Docker container rm-f. colocando aqui, beleza, matei aqui, e agora eu vou fazer o seguinte, deixa eu salvar aqui o script, ah, já não tem aqui, bom, não tem problema, eu vou vir aqui agora e eu posso fazer duas coisas. Eu posso fazer de duas formas. Eu posso criar o volume, fazer ali a criação do volume, utilizando o docker volume create, utilizando ali a criação do volume, ou eu posso simplesmente colocar lá, definindo o mount, ou utilizando o "-v", também.

**[13:06]** Que eu vou utilizar um volume gerenciado pelo dock e ele cria para mim. Vamos fazer esse teste. Eu vou utilizar aqui o mesmo comando, certo? O mesmo comando que a gente fez para criar aqui o post. Utilizando o bind, eu vou agora fazer o seguinte. Eu vou mudar aqui e vou botar o volume eu vou especificar aqui como volume e o source eu vou mudar aqui eu vou simplesmente colocar como sei lá vai container container underscore post, vol. Só para colocar aqui dessa forma, vai ficar diferente. Então, simplesmente eu mudando aqui o type para volume e colocando o source como container postgre vol, na hora que eu executar aqui a criação do container, ele vai verificar que não existe esse volume com esse nome e cria para mim. Se eu executar, olha lá, ele criou.

**[14:06]** Se eu vir aqui, docker container ls, está lá rodando. Se eu vir aqui, docker volume ls, está lá, ele cria o volume para mim. Mapeado, tendo lá, mapeado lá, gerenciado por ele, no diretório lá onde ele armazena dentro do dock, tudo certinho. E aí, se eu vir aqui, cadê, no debívia, se eu atualizar aqui a conexão, né? Deixa eu executar aqui para ver os dados. Deixa eu fechar aqui, botar aqui para ver os dados. Ele não vai funcionar, néar porque não existe essa tabela não existe aqui a tabela pessoa mas o banco está aqui eu consigo acessar de boa mas eu botei aqui com uma nova persistência com um novo volume então está tudo zerado eu posso vir aqui e criar tudo novamente, se eu quiser.

**[15:06]** Deixa eu criar aqui, de novo. Deixa eu pegar aqui o script que eu tenho ele aqui anotado. No caso aqui, está com ID. Vou botar aqui ID pessoa. Aqui eu vou botar o nome. E eu vou executar. Olha lá, ele cria de novo beleza mas agora ele agora está utilizando esse volume eu posso agora ver até aqui ó e remover na o db vol que não vai dar problema nenhum. Tem que botar aqui como sudo. Olha lá. Beleza. Removi. Mas, se eu entrar aqui no DBiver, por que eu fechei ele?

**[15:53]** Não sei. Fechei ele aqui sem querer. Mas aqui, se eu vir aqui de novo. Opa. Está aqui a tabela. Porque eu agora estou utilizando o volume aqui gerenciado pelo dock. Então, eu posso optar entre utilizar o bind ou o volume.

---

← [Como fazer backup de um Docker VOLUME](../m17-docker-volume/dp05-m17-a09-como-fazer-backup-de-um-docker-volume.md) · [Storage tmpfs](../m17-docker-volume/dp05-m17-a11-storage-tmpfs.md) →
