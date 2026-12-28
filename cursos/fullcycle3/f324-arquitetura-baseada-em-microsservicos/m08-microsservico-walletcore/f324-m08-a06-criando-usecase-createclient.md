---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 6
titulo: "Criando UseCase CreateClient"
duracao: "08:05"
status: transcrita
conteudo_id: 9645
video_id: "8eb8abc5-1175-4e39-850e-7d42b9f532de"
temas: []
---

# Criando UseCase CreateClient

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando Transactions](../m08-microsservico-walletcore/f324-m08-a05-criando-transactions.md) · [Testando caso de uso](../m08-microsservico-walletcore/f324-m08-a07-testando-caso-de-uso.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior a gente matou aqui as nossas entidades, tá? Porém, o que que acontece? Essas nossas entidades, elas contêm o coração da nossa aplicação, né? São as nossas regras de negócio. E agora chegou a hora de a gente manter um fluxo do que vai acontecer com a aplicação. Obviamente que o que vai acontecer internamente é que a gente vai guardar esses dados num banco de dados, a gente vai publicar esses dados numa fila, por exemplo, né? E é por conta disso que a gente precisa, tá? De ter como o Uncle Bob fala, né? Gateways, né? Ou seja, interfaces que permitam que a gente encaixe qualquer tipo de adaptador, né? Então, muita gente chama isso de repositório porque tem relação com o banco de dados, com um pattern chamado repositório, mas eu vou chamar aqui, eu vou colocar o nome de gateway, tá? Só pra deixar claro que isso aqui é uma porta onde a gente vai poder ter adaptadores pra a gente conseguir trabalhar, legal? E eu vou criar uma gateway inicial aqui pra gente chamada de client.go, tá? Essa gateway aqui de client.go, a gente vai criar uma interface que ela vai precisar ter o que? Type client gateway e a gente vai precisar nessa gateway, pelo menos, pegar o cliente pra gente consultar e salvar o cliente no banco de dados, tá? Então, o que que eu vou fazer? Eu vou colocar aqui, get, eu vou passar o ID do client, eu vou retornar um client, tá? E aqui ele já tá dando ruim porque é entity.client, né? É isso?

**[01:42]** Entity.client, ae! Beleza, agora importou. E agora, no outro, é um save onde eu passo a minha entidade e eu vou conseguir salvar isso em algum lugar. Não tô falando ainda de banco de dados, mas eu sei que eu vou gravar isso em algum lugar. Beleza? E agora que eu já tenho isso, eu vou pro meu caso de uso, tá? O que que é o caso de uso? São as operações que a minha aplicação, ela vai fazer aqui no final das contas. Uma operação que eu sei que ele vai fazer, né? Opa! Que eu sei que a gente vai fazer é create client, legal? Eu acredito que a gente, todo mundo vai querer criar um cliente aqui também pra gente. Então, como que eu vou fazer? Eu vou criar aqui pra gente, ó, um create client.go, legal? Vou aqui no meu pacote bonitão, create client. E agora, o que que eu vou fazer? Sempre quando eu for criar um cliente, eu vou ter dado de entrada e vou ter dado de saída.

**[02:50]** Ou seja, pra eu criar um cliente, o que que eu preciso? Então, eu vou criar aqui algo que a gente chama de DTO, né? Create Client Input DTO. O que que esse camarada faz? É um objeto burro que só vai guardar dados aqui pra gente, pra gente mandar essa informação de uma camada pra outra da nossa aplicação. E a outra coisa que eu vou fazer, eu vou ter o output, né? O output, né, quando depois que eu criei o cliente, eu vou ter o ID, eu vou ter o name do cliente, eu vou ter o e-mail, eu vou ter o created at, e eu vou ter o nosso updated at aqui pra gente, legal? Então, eu vou criar um cliente, eu vou criar um cliente, eu envio esses dados e recebo esses outros dados, legal? E agora, eu vou criar, no final das contas, aquele meu objeto principal que vai ter um método pra gente executar essa operação. Então, o que que eu vou querer ter? Eu vou ter que ter um create client use case, e esse cara vai receber a nossa gateway, porque a gente precisa injetar essa gateway pra gente salvar os dados do cliente em algum lugar. Então, o que que eu vou fazer? Eu já vou colocar assim, ó, essa struct vai ter um client gateway, tá?

**[04:19]** Que vai receber uma gateway ponto client gateway aqui pra gente, tá? Client gateway, gateway ponto client gateway. Por que que ele tá dando ruim? Porque ele não tá achando o nosso camarada. Vamos importar esse cara aqui só pra ver se ele não vai dar ruim. Vamos lá. Eu vou colocar aqui, ó, e aqui vai ser gateway. E mesmo assim, o filho da mãe não tá indo, galera. Por que que ele não tá encontrando? Expected. Eu não tô vendo alguma coisa muito boba. Gateway ponto client gateway. Ah, meu Deus! Eu não tô entendendo. Aqui é uma struct, galera. Não sei o que eu tava colocando em interface.

**[05:24]** Me desculpa. Agora, o que que eu vou fazer? Eu vou criar um objeto pra gente criar um novo caso de uso, né? New create client use case, que a gente vai receber a nossa client gateway e vai retornar, né? Criar um novo objeto desse passando aqui. Aqui é como se você fosse um construtor se você tá na orientação objetos, né? Ou seja, eu tô criando um client use case aqui, gateway, tá? Passando, injetando essa interface aqui. Daí qualquer cara que implementar essa interface vai poder ser passado aqui pra gente. Legal? E agora tem a parte mais legal, que a gente vai criar um método de executar, no final das contas. E essa execução vai salvar os dados aqui pra gente. Então, vamos lá.

**[06:17]** Meu copilot tá até esperto. Vamos ver se ele acerta alguma coisa. Mas já errou. Já vi muita coisa errada aqui. Então, vamos lá. Vamos fazer devagar só pra o copilot não atrapalhar a gente. Primeira coisa que eu quero, eu quero achar meu cliente, tá? Então, como que eu acho meu cliente? Eu vou colocar client e error. E eu vou fazer o seguinte, entity.newclient, vou criar um novo client aqui pra mim, onde eu vou passar o nome e o e-mail do meu cliente. É assim que eu crio um cliente, né? E eu vou verificar se tem algum erro. Se tiver algum erro, eu já vou retornar o meu output em branco e o meu erro. Caso eu não tenha erro, o que eu vou precisar fazer? Eu vou precisar salvar esse dado no banco de dados, ou em algum lugar. Nesse caso, vai ser um banco de dados. Então, o que que eu vou fazer? Eu vou pegar error é igual a u, né? De use case, eu vou chamar uc aqui, fica melhor. uc.gateway.save, onde eu passo o meu cliente aqui. Se a gente tiver algum problema pra salvar o cliente, a gente retorna erro. Caso contrário, a gente tem que retornar esse objetão aqui, com todas as informações que a gente recebeu do nosso cliente aqui pra gente. Então, vamos lá, eu vou dar um retorno. Do id é o client ID, o name é o client name, o e-mail é o client e-mail, o update é de at, e esse virgula new é porque a gente tá retornando um erro em branco. Legal? E agora, com isso, galera, a gente já criou o nosso caso de uso de client. Obviamente, a gente tem que testar essa parada. Vamos

**[08:01]** fazer isso no nosso próximo vídeo. Vamos lá, galera!

---

← [Criando Transactions](../m08-microsservico-walletcore/f324-m08-a05-criando-transactions.md) · [Testando caso de uso](../m08-microsservico-walletcore/f324-m08-a07-testando-caso-de-uso.md) →
