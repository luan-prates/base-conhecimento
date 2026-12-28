---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 10
titulo: "Criando registros iniciais"
duracao: "05:03"
status: transcrita
conteudo_id: 10550
video_id: "3da83bf8-97f8-466c-ba48-b11df507c741"
temas: []
---

# Criando registros iniciais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Finalizando webserver](../m04-ajustando-arquitetura/f325-m04-a09-finalizando-webserver.md) · [Criando transação](../m04-ajustando-arquitetura/f325-m04-a11-criando-transacao.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem aqui o nosso webserver e ele já está funcionando, a gente tem que ver como que a gente vai botar essa parada para rolar. Então, o que eu vou fazer? Primeira coisa que eu quero fazer aqui é acessar o nosso banco de datos, docker-compose-ips, a gente vai ver que a gente tem o MySQL aqui, então vou dar um docker-compose-exec-mysql-bash, então agora eu estou no MySQL, eu vou dar um mysql-root-p-wallet, e entrei aqui no meu banco de dados, legal? E agora, com isso entrando no meu banco de dados, o que eu quero fazer? Eu quero criar as minhas tabelas, se eu não me engano, aqui nos meus testes, do create transaction test, eu acho que eu dou um create nas tabelas aqui, deixa eu ver aonde que nós criamos, ah, na realidade é no gateway, transaction, aqui é o database, transaction dbtest, aqui, então eu vou dar um create table baseado nesse cara, vou dar um create table, galera, eu não estou trabalhando com migration, nada disso, estou tentando deixar a coisa mais simples possível, nosso foco é gerar evento, não é otimizar e desenvolver projetos em Go, então, criei as minhas tabelas agora aqui, agora com as minhas tabelas criadas,

**[01:44]** o que eu vou fazer? Eu vou criar aqui uma pasta chamada API, e quando você cria uma pasta API em projeto muito mais documentação de API, então eu vou criar um arquivo chamado client.http, e esse meu client.http, qual que é o principal objetivo dele nesse momento, galera? É a gente conseguir fazer uma requisição HTTP, para que a gente não precise ficar escrevendo comando via curl, entendeu? Então eu vou colocar assim, post http://localhost 2.3.000/.client, e aí http 1.1, content type application .json, e agora aqui eu vou ter um name john dode, j.com, aqui para a gente, e aqui no final das contas é o nosso cara, o que que eu vou fazer agora aqui?

**[02:38]** Eu vou criar, eu vou dar um cd cmd wallet core go run main.go, vou rodar a nossa aplicação, e agora que a nossa aplicação está rodando, eu vou dar um request aqui, e a gente teve o resultado, http 200 aqui, mostrando o nosso ID, o nome, o email, e o created at e o updated at. Então a gente conseguiu criar esse cara aqui, vamos ver se a gente criou mesmo, vou aqui no docker, select asterisco from client, e está aqui o nosso john dode, legal? Vamos criar a nossa jane dode aqui, então vou criar a nossa jane, e a gente tem agora dois caras aqui, com contas criadas aqui com a gente, beleza?

**[03:33]** Agora o que que eu vou fazer, vou repetir essa mesma dose, e vou fazer para a gente poder criar uma conta aqui para a gente, legal? E como que a gente vai criar essa conta? A gente vai simplesmente colocar assim, accounts, e aqui eu vou colocar client underline id, e o dono da minha account aqui, que no caso foi a nossa jane, deixa eu voltar aqui, aqui era o john, vamos criar a conta do john mesmo aqui, tá? Então esse é o id da conta do john, então vou criar aqui, pum, deu internal server error galera, porque que será que deu accounts, deu internal server error, e laiá em, vamos tentar entender o que que a gente fez aqui para dar internal server error.

**[04:32]** Primeira coisa, vamos bater, entender aqui ó, a gente realmente teve um internal server error, se a gente bater aqui no docker, select asterisco from accounts, realmente ele não criou nenhuma account, tá? Pessoal, para a gente não deixar esse vídeo muito grande, vou cortar ele aqui, e a gente volta no próximo vídeo resolvendo o nosso problema das nossas accounts, beleza? Um grande abraço, e até o nosso próximo vídeo. Legendas pela comunidade Amara.org

---

← [Finalizando webserver](../m04-ajustando-arquitetura/f325-m04-a09-finalizando-webserver.md) · [Criando transação](../m04-ajustando-arquitetura/f325-m04-a11-criando-transacao.md) →
