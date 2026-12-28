---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 9
titulo: "Criando testes do CreateAccountUseCase pt1"
duracao: "10:07"
status: transcrita
conteudo_id: 9648
video_id: "3c58007d-2ed2-46e0-b0da-0ff96d30fed4"
temas: []
---

# Criando testes do CreateAccountUseCase pt1

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando CreateAccountUseCase](../m08-microsservico-walletcore/f324-m08-a08-criando-createaccountusecase.md) · [Criando testes do CreateAccountUseCase pt2](../m08-microsservico-walletcore/f324-m08-a10-criando-testes-do-createaccountusecase-pt2.md) →

## Transcrição

**[00:00]** Bom meu povo, então agora que a gente já tem o nosso create account aqui, o que a gente vai precisar? Nós vamos criar um test, não dá para viver sem test galera, aprenda isso, então vamos lá, create account test.go, legal, e eu vou dar aqui um create account, e o que vai ter nesse nosso test no final das contas? A gente vai ter que criar aquele nosso mock, eu vou duplicar aqui aquele mock, porque normalmente eu gosto de deixar os testes totalmente independentes, mas a gente poderia ter que compartilhar uma bibliotecazinha para não ficar duplicando os mocks, mas eu vou duplicar aqui, eu vou chegar aqui nesse client mock gate, eu vou copiar ele, e vou colocar ele aqui também, e o outro cara que eu vou fazer, eu vou criar um outro mock agora aqui, que é o do account gateway, então eu vou dar um type account gateway mock, uma struct de mock mock, e agora a gente tem que olhar quais são os métodos que o account tem, ele tem o save, esses dois caras aqui, deixa eu até colocar como comentário, só para a gente criar a assinatura desses caras, então vamos lá, eu tenho o save, que ele vai receber um account, ou vai retornar um erro, essa é a ordem, e a gente tem o find by id, que ele recebe um id, então o args é m, recebendo id, e ele vai retornar como args um inteiro, quer dizer

**[01:47]** um account e um erro no argumento 1, então vamos ver aqui como é que vai ser, nessa pegada aqui, então find by id, recebeu a chamada, aí o argumento 1, o argumento 0 é o entity account, que ele tem que retornar, e o segundo argumento que ele tem que retornar é o args.error, aqui que a gente consegue mockar, agora que eu tenho esses mocks, eu estou um pouco mais tranquilo para criar o meu caso de uso, meu teste, então eu vou colocar assim, func test create account use case execute, e aqui eu vou colocar, agora a gente vai ter que mockar bastante a coisa, então primeira coisa, eu vou precisar de um client, que é o meu client aqui que eu já estou acostumado, o meu client John Doe aqui, agora eu preciso de um client mock, que é esse cara, então eu vou colocar client mock, dois pontos iguais, é o nosso client mock aqui, o que eu quero que esse client mock faça?

**[02:56]** Eu quero que quando nós fizermos um get, com esse id, ele retorne um client inteiro aqui para mim, então eu vou fazer isso, eu vou colocar que o meu client mock, quando ele der um get, e ele receber qual id que ele vai receber aqui, eu vou colocar qualquer id, mas poderia ser a realidade o client.id, ou seja, quando ele receber o id exatamente do client que a gente já tem, ele vai retornar o objeto do client inteirinho aqui para a gente, olha que maneiro, então quando ele dá um buscar, a gente vai retornar um objeto do client aqui para a gente.

**[03:42]** Agora a gente vai para a conta, o nosso account vai ser a entity, novo account, recebendo o nosso client, como que vai ser o nosso mock? Account mock aqui para a gente, o account mock vai ser o seguinte, quando nós passarmos o account no save, ele tem que retornar new aqui para a gente, porque não vai ter erro, é basicamente isso, então no on save, quando ele receber o account que a gente está criando, ele tem que retornar new, e agora que a gente tem esses mocks configurados, eu vou criar o meu caso de uso, meu caso de uso é new create account use case, onde ele recebe o account mock e o client mock aqui para mim, sendo que esses caras poderiam ser um repositório que vai gravar num banco de dados, e agora a gente tem o nosso input DTO, eu vou colocar aqui input DTO, vai ser o nosso create account input DTO, onde eu vou passar o que?

**[04:50]** O nosso client ID, por que que eu tenho que passar o client ID, esse client ID? Porque esse client ID vai ser passado no mock para a gente receber o objeto inteiro, então por isso que o meu objeto de entrada tem que ser o client ID aqui para mim, e agora como o output, o erro, eu vou ter o meu use case.execute, onde ele vai receber o input DTO, e agora o output, vamos ver como é que vai ser, o output primeira coisa, eu não posso ter erro, então eu vou dar um assert.new no erro, o assert, a conta que a gente criou aqui tem que ser igual a conta do output, e eu tenho que ter certeza que esse mock funcionou, então eu vou dar um client mock assert expectations, ok, e eu vou fazer também um client, um account mock assert expectations, e eu vou dar também um client mock, eu quero que ele tenha sido chamado apenas uma vez o get, e o account mock que ele tenha sido chamado somente uma vez no save, se ele chamou mais de uma vez, quer dizer que deu ruim nesse comportamento que a gente acabou criando aqui no nosso execute, então a gente conseguiu mockar todo esse comportamento aqui galera, vamos ver se vai funcionar, deu ruim, e agora

**[06:33]** a gente ferrou, vamos ver o que deu ruim aqui galera, os IDs não estão batendo, do client, vamos ver aqui, vamos tentar entender, eu tenho meu client, que é o meu John Doe, aí eu criei um mock, o meu get recebe o client ID e retorna esse meu client, o meu account recebe esse client, o account mock abriu, o save aqui, eu vou dar aqui um mock n5, porque eu não sei o ID do cara ainda, o save ele recebe um client, mas esse client não é necessariamente o mesmo, então eu vou colocar mock, vou colocar como qualquer parâmetro, mock n5 só para aliviar aqui, e o nosso retorno é new, deixa eu ver aqui, o nosso save, é o save ele retorna um erro, é isso aí, então ele tem que retornar um branco aqui para a gente, vamos ver se agora vai, não está batendo, vamos lá, vamos lá, a linha é 54, vamos lá, o account ID, o assert equal account ID, tem que ser igual o input ID, definitivamente galera, vamos ver se está certo isso aqui, então o create account output

**[08:18]** é igual account ID, que é o account que a gente criou aqui, galera essa parada parece que está certa, eu não sei porque está dando isso, não sei porque está dando isso, vamos dar uma olhada aqui com mais calma, o account que a gente criou, gerou um ID, esse account que a gente criou, a gente passou o input, ah galera eu já sei eu acho, esse ID aqui eu não consigo garantir o valor dele, eu não consigo garantir o valor desse ID porque ele está sendo gerado nesse momento, entendeu, esse que é o grande ponto, porque a gente tem um acoplamento aqui para gerar um ID, então esse meu ID aqui, ele não vai bater realmente, vamos ver se é isso mesmo, eu acho que é isso, o ID do account, aí eu passo, galera eu não gosto de fazer isso com os vídeos, vocês viram que eu estou apanhando, o que eu vou fazer, eu vou cortar esse vídeo aqui, vou olhar com calma para você não ficar me vendo quebrar a cabeça por 5 minutos, e no próximo vídeo a gente

**[10:03]** continua e eu mostro para você onde estava a pegadinha, fechou, então vamos nessa.

---

← [Criando CreateAccountUseCase](../m08-microsservico-walletcore/f324-m08-a08-criando-createaccountusecase.md) · [Criando testes do CreateAccountUseCase pt2](../m08-microsservico-walletcore/f324-m08-a10-criando-testes-do-createaccountusecase-pt2.md) →
