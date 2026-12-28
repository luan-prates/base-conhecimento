---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Docker-compose"
aula: 3
titulo: "Criando banco de dados MySQL"
duracao: "08:05"
status: transcrita
conteudo_id: 6744
video_id: "9bea48f6-c4f4-4669-b04a-24e6fb7ad9bc"
temas: []
---

# Criando banco de dados MySQL

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Docker-compose](f302-m08-docker-compose.md)

← [Buildando images com Docker-compose](../m08-docker-compose/f302-m08-a02-buildando-images-com-docker-compose.md) · [Configurando app node com docker-compose](../m08-docker-compose/f302-m08-a04-configurando-app-node-com-docker-compose.md) →

## Transcrição

**[00:00]** Bom pessoal, uma das coisas que já deve ter passado na sua cabeça de longe é em relação a como que você consegue trabalhar com banco de dados usando docker, afinal de contas a gente pode perder todo o conteúdo que está no nosso banco de dados. Então a gente vai aprender isso agora utilizando inclusive docker compose, vai ficar muito mais fácil para explicar pra você e a gente vai poder fazer bastante coisa legal. Somente para a gente não perder um pouco aqui os arquivos etc, eu vou colocar, eu vou duplicar esse arquivo aqui e esse arquivo que a gente está trabalhando com docker compose, eu vou colocar docker-compose.laravel.yml E a gente vai começar a trabalhar com esse arquivo aqui, o docker-compose normal, legal? Por que eu estou dizendo isso? Porque agora a gente não vai fazer mais com o Laravel, se você cansou do php, nós vamos brincar aqui com a nossa aplicação utilizando o Node.js. Mas antes da gente mexer com o Node.js, o que eu quero fazer? Eu quero brincar com o nosso MySQL, então vou criar aqui um serviço chamado DB e o nosso DB ele vai usar uma imagem e nesse caso eu vou usar uma imagem do MySQL 5.7, legal? E agora existe um detalhe aqui pra você o seguinte, no caso do MySQL, especificamente quando você está trabalhando e quando ele vai dar o boot, existe um comando que você tem que rodar se não dá ruim, que é esse cara aqui, esse comando é aquele que vai

**[01:42]** depois do nosso entry point padrão, então vou colocar assim, menos menos ino DB, menos use traço native, traço io igual a zero, legal? Esse aqui é um comando que a gente vai dar, eu vou setar o meu container name aqui também pra DB, eu vou colocar aqui um comando importante chamado restart always, isso significa que se por algum motivo o container cair, ele vai restartar sozinho pra gente, aqui pra gente. Uma outra coisa aqui que eu vou colocar é o tty true, ou seja, se a gente precisar entrar nesse nosso sistema e conseguir digitar as coisas lá de forma interativa, eu preciso habilitar o tty simulado aqui pra gente.

**[02:41]** What else que a gente precisa? E agora, agora que vem a parada aqui pra gente, olha só o que eu vou fazer galera, eu vou criar uma pasta aqui dentro chamada de MySQL, legal? E olha só o que eu vou fazer aqui dentro dessa pasta MySQL, parece que nada, mas olha só, eu vou colocar aqui volumes, e o volumes nesse caso aqui que eu quero compartilhar é o seguinte, eu quero que quando o cara estiver trabalhando ali com o nosso MySQL, tudo que for gravado na pasta bar lib barra MySQL, ele vai gravar também nessa pasta nossa MySQL, o que vai acontecer? Que se a gente matar o nosso container e ele subir de novo, simplesmente a gente não vai perder os dados do MySQL, então a gente tem cópia de tudo no nosso volume, então dessa forma a gente consegue trabalhar com banco de dados, utilizando o docker, trabalhando com docker compose e não perdendo nenhuma informação.

**[03:53]** Uma outra parada que é importantíssima também quando você está trabalhando com MySQL e também com o docker, é o seguinte, trabalhar com variáveis de ambiente, variáveis de ambiente você seta variáveis de ambiente automaticamente na hora que o container sobe, quando você está trabalhando com docker run, você pode colocar "-e", e o nome da variável do ambiente, no caso aqui do docker compose, a gente vai colocar environment e a gente vai setar quais são as variáveis de ambiente, essa imagem padrão do docker que a gente utiliza do MySQL ela faz o seguinte, a database, ela já cria pra gente, vou colocar nodeDB por exemplo, ele já cria pra gente o banco de dados usuário e a senha baseado nessas variáveis de ambientes na primeira vez que ele sobe, então isso é bem bacana, a gente não tem que ficar se matando para criar o banco de dados, então vou colocar a MySQL root password, tá difícil em Wesley, root password, eu vou colocar igual a root e aqui eu vou colocar MySQL user, eu vou colocar a senha root também, o usuário root também, então basicamente quando a gente subir essa parada, a gente vai conseguir trabalhar, e aqui eu vou criar uma network para esses caras poderem se falar, vou colocar networks, eu vou colocar o nome da network chamado de node-network, vou colocar assim node-network para ficar melhor para ler, e aqui embaixo eu vou chamar ele de

**[05:36]** node-network aqui para mim, então com isso eu vou poder subir o meu banco de dados MySQL, vamos ver se essa parada está rodando? Vamos, primeiramente eu vou dar um docker rm somente para garantir que eu vou matar todos os containers, e agora eu vou dar um docker compose-app-d e ele não funcionou, contém invalid types, por que está falando que a minha network tem invalid types, meu node-network era para funcionar, ah, não é network-mode, acho que o meu autocomplete deu ruim, é networks, aqui bonitão, então vamos lá, docker compose-app e prontinho está subindo o nosso MySQL, então se eu dar um docker ps, nosso MySQL está de pé, se eu dar um docker logs MySQL, como era o nome do meu container?

**[06:42]** O meu container é db, docker logs db, você vai ver aqui o nosso MySQL subindo, legal? Mas, já que o meu MySQL subiu e a gente está gravando tudo dentro de um diretório, o que acontece aqui? Olha só que maneiro galera, simplesmente todos os arquivos do MySQL em relação ao banco de dados estão sendo gravados nessa pasta local na minha máquina, então o que significa? Se eu dar um docker compose-down agora aqui, ele vai matar basicamente o nosso container na rede, mas os meus arquivos do MySQL ficam aqui, então não vou perder nenhum dado, e se eu dar um docker compose-up-d, ele vai subir meu banco de dados e os meus arquivos vão estar lá e o meu banco de dados vai continuar funcionando normalmente, então essa é uma tática importantíssima para você começar a usar e não se perder, não perder dados quando você está trabalhando com docker no seu ambiente de desenvolvimento, e daqui a pouquinho a gente vai brincar com o Node.js para inserir dados no nosso MySQL, fechou? Então até o nosso próximo vídeo.

---

← [Buildando images com Docker-compose](../m08-docker-compose/f302-m08-a02-buildando-images-com-docker-compose.md) · [Configurando app node com docker-compose](../m08-docker-compose/f302-m08-a04-configurando-app-node-com-docker-compose.md) →
