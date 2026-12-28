---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 5
titulo: "Iniciando criação de dependências"
duracao: "09:13"
status: transcrita
conteudo_id: 10545
video_id: "e4e6d75c-2176-4f54-9bea-dfab59231960"
temas: []
---

# Iniciando criação de dependências

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Subindo mysql](../m04-ajustando-arquitetura/f325-m04-a04-subindo-mysql.md) · [Criando CreatClient Handler](../m04-ajustando-arquitetura/f325-m04-a06-criando-creatclient-handler.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora que a gente tem o nosso MySQL de pé, o que a gente vai fazer? Eu vou criar uma pasta aqui chamada cmd, dentro da cmd eu vou criar uma pasta chamada de wallet core, e dentro da pasta wallet core eu vou criar meu arquivo main.go, vou criar aqui o meu package, legal, e agora aqui a coisa vai ser legal, por quê? Porque primeiramente eu vou fazer o seguinte, vou criar minha função principal, e agora aqui dentro dela eu vou fazer assim, eu vou fazer a minha conexão com o meu banco de dados, então eu vou colocar sql.open, vou falar que eu vou abrir conexão com o MySQL e vou formatar esse cara aqui, legal, vamos ver se o copilot me ajudou, basicamente é charset, parseTimeout, e aqui ele está colocando através de variáveis de ambiente, eu não vou trabalhar com variáveis de ambiente agora, galera, eu estou mais preocupado em fazer agora isso aqui funcionar, tanto que normalmente quando a gente trabalha com o Go, a gente usa outros pacotes inclusive para conseguir fazer esses tipos de configuração, legal, se ele não conseguir abrir a conexão, legal, eu já vou dar um panic aqui para ele, e uma outra coisa importante aqui para mim é o seguinte, eu preciso também do drive do MySQL aqui para mim, tá, MySQL driver aqui para a gente, vou dar um go mod tide para ele baixar

**[01:46]** o meu MySQL driver aqui para a gente, show de bola, maravilha galera, agora que eu tenho a minha conexão com o banco de dados, eu vou fechar minha conexão quando tudo, depois que tudo for executado, legal, e agora finalmente eu vou carregar meu event dispatcher, event dispatcher, dois pontos igual a event, new event dispatcher, e agora eu vou registrar um novo evento, e é agora que a coisa começa a ficar legal, então eu vou fazer o seguinte event dispatcher, legal, ponto register, e aqui eu vou colocar o seguinte, transaction, transaction created, toda vez que eu tiver uma transaction created, eu vou simplesmente registrar um handler, o que esse handler vai fazer no final das contas, vai executar, legal, o nosso, ele vai executar o que ele tem que fazer quando aquele evento acontecer, a gente não criou nenhum handler ainda, tá, então eu vou colocar aqui, handler qualquer aqui para a gente, somente para a gente colocar e eu vou deixar esse cara comentado, agora o que eu vou fazer aqui para a gente, eu vou abrir a minha conexão, vou passar as minhas conexões para o meu client, para o meu account e para o meu transaction, então eu vou fazer assim, client DB, dois pontos igual a database, database, ponto, new client DB, vou passar

**[03:27]** minha conexão com banco de dados, legal, vou ter também um account DB e o transaction DB fazendo a mesma coisa, agora o que eu vou precisar realizar, eu vou inicializar os meus objetos dos meus use cases, para criar client, para criar account e para criar a minha transação, então eu vou fazer o seguinte, olha só, eu vou colocar assim, create client use case, legal, onde eu vou ter aqui, um new, um create client, ponto new client use case e aqui eu vou passar o meu client DB, aí eu vou precisar também fazer o meu create account use case, que vai ser um create account, new create account use case aqui para a gente, deixa eu ver se ele não conseguiu importar, create, cadê o nosso account aqui, ah, o nosso account tá tudo junto, tá vendo, new create account use case eu tenho os dois caras aqui, mas eu quero mudar, eu vou colocar aqui, create account, o nome do meu pacote aqui para mim, e provavelmente no meu teste, eu tenho que colocar agora aqui, create account, legal, o que mais

**[05:09]** que nós temos aqui dentro do nosso create account, por que que ele tá bravo aqui comigo? Só um segundinho, aqui estava create account create account, e aqui tá, ah, faltou um A aqui para gente, create account, agora tá certo, aqui está, gente, maravilha, então, aqui ele vai precisar do client DB, show, e agora por último, eu vou precisar do nosso create transaction use case, dois pontos iguais a create transaction, ponto, new create transaction use case, e aqui, agora a gente vai ter vários caras aqui, né, o primeiro cara que a gente vai ter, vai ser o transaction DB, depois a gente vai precisar do account DB, depois do event dispatcher e depois do event dispatcher, o transaction created event, esse cara aqui, eu vou criar aqui para gente, somente para a gente não ter problema, tá, então, eu vou criar aqui para

**[06:56]** gente, o transaction created event, eu vou chegar aqui, transaction created event, dois pontos iguais a event, ponto, new, event, opa, event, ponto, new, transaction created, aqui para gente, e agora esse cara tá aqui, deixa eu só ver, ah, esse cara aqui também new create transaction use case, e aqui é create transaction, deixa eu só ver o nosso endpoint aqui, vamos lá, create transaction, e o nosso create transaction, tá, tudo junto, vou separar aqui com o ifem, vou separar aqui com o ifem também, para ele não ficar bravo comigo, e agora sim meu povo, estaremos com tudo em ordem agora aqui, agora create transaction aqui para gente. Galera, eu não sei se vocês perceberam o que a gente fez, a gente fez um trabalho de formiguinha aqui, né, a gente não está com um container de injeção de dependência, então a gente está instanciando todos os nossos objetos aqui na mão, tá, mas o grande ponto é que a gente tem esses nossos três caras agora aqui, e uma vez que nós temos esses caras, o que a gente vai poder fazer no final das contas?

**[08:39]** Nós vamos poder subir um webserver, tá, e o webserver vai utilizar esses camaradas aqui, legal? Então, isso aqui é o início de um processo de uma aplicação, o grande ponto é que para eu jogar isso dentro de um webserver, eu vou precisar de handlers, ou seja, meio que os controllers que quando alguém acessar o webserver vai executar para chamar esses use cases Então, nos próximos vídeos, o que a gente vai fazer, a gente vai criar essa parada. Vamos nessa!

---

← [Subindo mysql](../m04-ajustando-arquitetura/f325-m04-a04-subindo-mysql.md) · [Criando CreatClient Handler](../m04-ajustando-arquitetura/f325-m04-a06-criando-creatclient-handler.md) →
