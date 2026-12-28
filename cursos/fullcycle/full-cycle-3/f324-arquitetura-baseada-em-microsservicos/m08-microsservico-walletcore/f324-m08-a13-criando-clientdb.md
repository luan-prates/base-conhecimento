---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 13
titulo: "Criando ClientDB"
duracao: "05:27"
status: transcrita
conteudo_id: 9827
video_id: "c4fde645-fb46-41f3-a847-35ee3af64aab"
temas: []
---

# Criando ClientDB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Testando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a12-testando-createtransactionusecase.md) · [Preparando suite de testes](../m08-microsservico-walletcore/f324-m08-a14-preparando-suite-de-testes.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora que a gente já tem a nossa entidade, caso de uso, a gente já tem nosso Gateway, as nossas interfaces definidas, o que a gente vai fazer? A gente vai criar um processo de banco de dados, assim os nossos bancos de dados vão poder ser utilizados nos nossos casos de uso. Então por conta disso, eu vou criar aqui uma pasta chamada de Database, e dentro de Database, aqui para mim, o que eu vou fazer? Eu vou criar um arquivo chamado de ClientUnderlineDB, vamos lá, ClientUnderlineDB.go, e aqui nesse nosso camarada, eu vou criar um type aqui, chamado de ClientDB, que vai ser uma struct, que vai receber no final das contas aqui, um DB, asterisco, ponto DB, aqui para a gente.

**[01:06]** Maravilha? Então esse é o nosso primeiro ponto, vou criar aqui também a minha função para gerar esse nosso camarada aqui também. E agora nós temos que implementar a nossa interface. O nosso primeiro item que a gente tem é o nosso GET, onde a gente vai pegar um item ali e a gente vai passar o nosso ID. Então eu vou colocar assim, Func C ClientDB, e aqui eu vou colocar assim, GET, onde eu vou passar um ID, que é uma string, e eu quero retornar então a minha entidade, entity.client aqui para mim, ou um error aqui para a gente.

**[01:55]** E agora com isso, pessoal, o que nós vamos fazer simplesmente? Eu vou falar o seguinte, que client, dois pontos igual a entity.client, legal, stmt, o error vai ser um C, ponto DB, prepare, e aqui vai ser ID, name, email, virgula, created at, from client, where ID é igual a, interrogação, por quê? Porque esse interrogação vai ser substituído pela gente. Se a gente teve algum erro aqui, a gente vai retornar esse erro, e agora eu também vou dar um defer, stmt close aqui para a gente. E agora eu vou querer pegar apenas uma linha, por quê?

**[02:44]** Porque a gente está pegando um registro em específico, então eu vou dar aqui embaixo logo como row, dois pontos igual, stmt, query row, passando o meu ID. E agora eu vou dar um scan nessa row, e para cada item que eu escanear, para cada coluna, eu vou relacionar com um item do meu client. Então vai ficar mais ou menos assim, if error, dois pontos igual, olha só, o Go tem uma facilidade muito grande para fazer isso. Ele fala, se tiver erro nesse processo, e o erro for diferente de branco, retorna new aqui no nosso entity client, e retorna o erro.

**[03:30]** Basicamente o que eu estou fazendo é ligando o ID com esse ID, o name com o name, o e-mail com e-mail, o created at com o created at. Legal? E isso aqui dando certo aqui para a gente, o que eu vou fazer? Eu vou retornar o meu client. Show de bola, galera? Então agora, logo em seguida, eu já vou fazer aqui o meu save, tá? Por quê? Porque a gente aproveita aqui esse vídeo, nem que o vídeo fique um pouquinho grande, mas a gente aproveita essa pegada. Então eu vou colocar cclient, aqui eu vou mudar esse cara para save, legal? E o lance aqui do nosso save vai ser o seguinte, stmt statement, vírgula error, dois pontos igual, vai ser um insert into client, id, name, e-mail e created at, values, 1, 2, 3, 4.

**[04:28]** É isso aí. Caso a gente tenha algum erro, ele retorna aqui, a gente dá um defer, e agora a gente vai executar, a gente vai dar um exec aqui para ele criar os dados relacionando a ordem aqui desses interrogações, que esse primeiro é referente ao id, o segundo é referente ao name, e assim vai, legal? Então eu vou fazer o seguinte, eu vou dar esse exec que eu estava querendo. Wesley, o que é esse camarada? É quantidade de linhas afetadas, eu quero ignorar, o mais importante para mim é se veio algum erro, tá? Se veio algum erro, a gente vai retornar esse erro, se não, a gente vai retornar vazio, e eu estou feliz e contente aqui com esse salvamento. Maravilha, galera?

**[05:15]** No nosso próximo vídeo, a gente vai fazer o quê? Nós vamos testar esse nosso clientDB para ver se está tudo funcionando. Maravilha? Então, vamos nessa!

---

← [Testando CreateTransactionUseCase](../m08-microsservico-walletcore/f324-m08-a12-testando-createtransactionusecase.md) · [Preparando suite de testes](../m08-microsservico-walletcore/f324-m08-a14-preparando-suite-de-testes.md) →
