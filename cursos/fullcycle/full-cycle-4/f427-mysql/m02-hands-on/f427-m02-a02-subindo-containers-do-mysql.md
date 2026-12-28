---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "Hands On"
aula: 2
titulo: "Subindo Containers do Mysql"
duracao: "08:42"
status: transcrita
conteudo_id: 19049
video_id: "001d3e64-1ecb-4e6e-9040-2245c70d7038"
temas: []
---

# Subindo Containers do Mysql

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [Hands On](f427-m02-hands-on.md)

← [Instalando o Mysql](../m02-hands-on/f427-m02-a01-instalando-o-mysql.md) · [Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin](../m02-hands-on/f427-m02-a03-acessando-o-mysql-com-workbanch-dbeaver-e.md) →

## Transcrição

**[00:00]** Algo legal do Docker é que a gente pode seguir com os arquivos muito bem declarados. Então, para isso, eu vou aqui em uma pastinha que eu tenho. Vou criar aqui uma nova pasta chamada, por exemplo, MySQL. Vou acessar o nosso MySQL. Beleza? Vou abrir aqui o meu VS Code. Você pode utilizar o que você quiser. Code e ponto, só para abrir e tirar o arquivo de forma mais fácil. Certo? Vou ajeitar aqui o meu VS Code. Beleza? Obviamente utilizando o Vascode, mas você pode utilizar qualquer outro aqui para rodar seus comandos, enfim. Vascode não é requisito de forma alguma. E como eu vou utilizar o Docker, eu poderia já criar um Docker Compose Emo. É o que eu vou fazer futuramente, mas por hora. Eu vou simplesmente rodar aqui o próprio terminal mesmo.

**[00:47]** Deixa eu descrever aqui só para não perder o comando. Um Docker. Vou subir aqui o meu container. Run. Menos D para ele rodar em background. Colocar os comandos aqui abaixo. Vou postar um nome para o meu container, para esse container que eu vou criar. Eu mato, por exemplo, MySQL Cycle. Beleza? Posso passar aqui as nossas environments que ele precisa. Então, MySQL. Primeiramente, eu vou colocar já a imagem. Eu gosto de passar aqui logo a imagem. Então, MySQL. Eu vou pegar aqui. MySQL 8. De onde vem essa imagem? Então, se você vier aqui no Google e pesquisar aqui por Talker Hub, você tem aqui em todas as imagens. Posso pesquisar aqui por Talker. Aqui tem a imagem oficial do MySQL. Aqui a imagem oficial.

**[01:38]** E a gente tem aqui as tags dela. Beleza? Então tem aqui as imagens. E nas imagens você tem todas as tags aqui. No caso eu estou utilizando o 8. Então se eu pensar aqui vai ter o 8. Beleza? Então eu vou pegar aqui o nosso MySQL 8. Então é daqui que vem no final das contas. Certo? Obviamente eu podia fixar aqui a release 0 .44. Mas se você parar vai detectar as tags. Então eu vou colocar a tag 8. Então, eu vou colocar as outras informações que eu preciso também. Então, e environment. O que eu preciso nessa tag aqui? Você pode colar a documentação lá no próprio Docker Hub. Então, root password. Chamar de root password root, por exemplo. Outra environment que eu vou passar aqui é um mysql user.

**[02:29]** O user não root, porque o usuário root já vai existir por default. Chama ele aqui de Carlos. Pode ser o nome que você quiser. Chama de admin. Beleza? Vou chamar de MySQL Password, que é a senha desse usuário aqui de cima. Password. Então, eu preciso obrigatoriamente dessas variáveis. E eu vou expor aqui a porta 3333... Vou pegar uma porta aleatória, porque a 33306 provavelmente já tem o MySQL rodando, então pode dar um conflito. 3366. Vou escutar a porta 3306. Lembrando que o MySQL é importante entender isso, ele roda na porta 3306. Então, eu vou utilizar essa porta. E por último, isso aqui já é o suficiente, mas por último eu vou colocar aqui um "-v", de volume, porque se esse container ele deleta, um container ele é feito pra ser deletado, todas as informações que eu coloquei, seja database, tabelas, índices, etc., tudo que eu colocar aqui dentro, ele vai se perder. Então, pra evitar se perder, eu vou criar aqui um "-v", por exemplo, data, pra não ter que ter algum outro volume com esse mesmo nome, chamar de full cycle, FC, beleza?

**[03:44]** Então, vou criar volume. Então, o Docker trabalha com volumes. E eu vou jogar lá dentro. Pegar o que está dentro de /var. Ou seja, estou pegando o que está lá dentro desse container. Desse projeto de rodar. /var. Lib, mais k l. Vou pegar tudo isso aqui. Abro meu terminal com Ctrl J. Ou Command J. E vou colar. Vamos ver. Docker run. Deixa eu ver aqui que eu errei. Run -d. Estou vendo aqui. Está bem que eu não coloquei a contra barra. Ou eu coloco tudo na única linha. Vou colocar a contra barra. Por isso que é legal digitar aqui, ó. Voltou aqui, ó. A gente não colocou. Aí, o último aqui, como não tem nenhum comando abaixo, mas não preciso. Controle para limpar aqui.

**[04:33]** Agora... Deixa eu ver. Vai dar um outro erro da imagem. Beleza? Deixa eu ver o que tá errado. O mesmo erro. Aqui, ó. Voltou uma contra barra. Cola aqui. Opa. Agora vai. Ele vai baixar essa imagem, porque eu não tenho ela ainda local. Como não tem local. Aí, eu estou fazendo o pull dela. Baixando para a minha máquina. E vai subir meu container. Agora basta simplesmente aguardar. Vou pausar aqui. E assim que finalizar. Já acabou. Nem preciso pausar. Então, docker ps. Vou ter vários containers rodando aqui. Docker ps. Vou pegar aqui um grip. Para pegar o nosso MySQL. O cycle.

**[05:25]** Está aqui. Está rodando bonitinho. Maravilha. Na porta 3366. Está aqui com o MySQL 8. Está aqui o ID dela. Tá aqui a imagem, a etiqueta lá, quanto tempo que tá up, tá tudo ok, então, beleza, então eu já consigo acessar corretamente o meu MySQL 8, então, assim, funcionou. Outra forma de subir e até mais fácil do que ter que fazer tudo isso daqui, é eu criar aqui um docker-compose, e aqui eu defino os meus serviços, eu defino como que vai ser esse cara, então, vou fazer a mesma coisa que a gente fez ali, só que de forma declarativa, fica até mais fácil, então, services, qual serviço eu vou ter? Eu vou chamar aqui de MySQL DB, por exemplo. Bota o nome que você quiser.

**[06:12]** Aqui, ele já vai sugerindo. Então, MySQL. Eu vou colocar 8. Foi o que a gente colocou ali. O nome do nosso container. Eu vou colocar MySQL Full Cycle. MySQL DB Full Cycle. Vou colocar outro nome. Se não der, ele vai deletar aquele container lá. Aquele nosso que já está rodando. Beleza. Environment. Vou chamar aqui de admin. Vou criar um database padrão também. O nome do Full Cycle. Uma SQL User, uma SQL Password, as portas 3366, que é a que a gente tinha colocado, vai escutar a porta 3306, bota agora os volumes, agora eu vou colocar aqui os volumes, vamos pegar aqui esse mesmo volume, só que eu vou colocar Full Cycle, beleza?

**[07:04]** E, por fim, eu tenho que declarar os volumes aqui, então volumes, opa, volumes, pronto, só isso e nada mais. Vou ver se está tudo certo. Esse aqui é L8, deixei aqui um container com nome diferente. Esse aqui é opcional, porque ele vai criar também um container de acordo com o path do meu projeto. Você pode deixar assim. Esse environment eu realmente preciso passar, para ele não ficar iniciando. Vou definir a senha do usuário root. Deixar como root. Defino o nosso user. A senha desse user. E um banco de dados que ele vai criar assim que começar. Obviamente eu também poderia armazenar esse volume aqui. Normalmente eu coloco alguns projetos. Crio uma pastinha .doc, eu ignoro ela no .git. E permito ele armazenar aqui local. Sem problema. Poderia ser. Funciona. Tanto faz. Beleza? Para subir isso aqui.

**[07:56]** Docker Compose Up -d. E eu vou dar um conflito aqui com a porta. Porque já existe algo utilizando essa porta. Então eu vou colocar aqui 3368. Docker Compose Up -d. Subiu. Docker Compose PS. Aqui. Nosso container está rodando bonitinho. E agora, de forma declarada, a gente pode pegar esse carinha aqui, obviamente, cometer ele no GitHub sem nenhum problema, ele pode acompanhar um projeto, então você tem um projeto, independente da linguagem de programação, você cria esse Docker Compose e esse projeto anda junto com o teu projeto. Foi muito mais fácil de você ter tudo o que precisa de requisitos para rodar aquele projeto. Isso que é mais do que o suficiente para a gente seguir a partir de agora. É isso aí e bora continuar.

---

← [Instalando o Mysql](../m02-hands-on/f427-m02-a01-instalando-o-mysql.md) · [Acessando o Mysql com Workbanch Dbeaver e Phpmyadmin](../m02-hands-on/f427-m02-a03-acessando-o-mysql-com-workbanch-dbeaver-e.md) →
