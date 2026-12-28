---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 3
titulo: "Implementar transaction"
duracao: "05:37"
status: transcrita
conteudo_id: 8022
video_id: "77e99074-8967-4699-a131-bba0a67cd861"
temas: []
---

# Implementar transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Modelagem da tabela de gêneros e relacionamentos](../m12-infrastructure-genres/f338-m12-a02-modelagem-da-tabela-de-generos-e-relacionamentos.md) · [Iniciando o repositório de gênero](../m12-infrastructure-genres/f338-m12-a04-iniciando-o-repositorio-de-genero.md) →

## Transcrição

**[00:00]** Lembra aquela interface que a gente criou de UnityOfWorks, ou seja, inspirada no UnityOfWorks que faz a transaction do bebê, que vai que a gente presenta, onde a gente vai inserindo um genre. E ali tem uma inserção do genre e também das categorias do genre. Então se em algum momento a gente tiver algum exception, a gente faz um rollback do banco e volta exatamente para o estado que estava antes. Agora a gente vai efetivamente implementar não a só a abstração que tinha, que era a nossa interface, agora a gente vai fazer a implementação real, a classe concreta que faz isso, e a responsabilidade da nossa infra. Primeira coisa, vamos abrir aqui a nossa interface, onde que ela está? A nossa interface está aqui no nosso source, dentro do nosso use case, dentro de interfaces, temos aqui o nosso transact interface, então vamos implementar este cara agora, agora a gente vai botar ele para funcionar, porque para utilizar o nosso use case de genre, precisa ter este cara aqui.

**[00:53]** Então beleza. Então para implementar ele, a gente vai vir aqui dentro de repositories, vou criar aqui um novo diretório chamado transactions, para ter mais ou menos a mesma estrutura que tem aqui. Transactions, ou transaction, e aqui vamos criar o nosso transaction, vamos chamar ele de transactionDB, database, ou poderia ser simplesmente transaction, mas aí transaction por si só, mas a ideia é que seria, por exemplo, um transaction que você pode fazer uma transaction de uma fila de um RAPTMQ, ou de uma AMQP, enfim, então vou trabalhar com o transactionDB, para deixar bem claro que é uma transaction relacionada ao parche do banco de dados.

**[01:38]** Vou chamar ele de dbTransaction, perfeito, o namespace é app, repository, e também o nome da classe é dbTransaction, e ela precisa implementar, ou implementa, a nossa interface, transaction interface, que é esta daqui. Maravilha, como a gente implementa a interface, precisa implementar aqui o commit robot, porém tem um ponto importante aqui agora, a gente está implementando o commit robot, mas para transactions aqui, no caso, o largo eloquent, que é o STV record ali, no final das contas lá debaixo dos fones ele utiliza o PDO, é o driver mesmo, então para isso a gente precisa fazer um start, em que momento que eu vou fazer esse start?

**[02:52]** No constructor, vamos passar aqui no constructor, e aqui no constructor eu vou pegar a nossa passagem db, e nessa passagem db, a gente chama aqui o beginTransaction, porque toda vez que a gente criar um new dbTransaction, ele já fica disponível para fazer o commit ou o rollback. A partir do momento que eu chamar o nosso commit, aí eu vou fazer aqui, pegamos novamente a passagem db, e faço um commit, aqui o método commit, perfeito, e se deu falha, eu faço um rollback, é só isso, e agora para finalizar, lembra aquelas questões de bind que a gente fez, que é basicamente o seguinte, onde a gente vem injetar nessa interface aqui, eu não quero que injeta essa interface, quero que injeta essa implementação, ou seja, a gente pega uma instalação e joga uma implementação, então aqui a gente tem nossos providers, também de app, providers, a gente está deixando que dê o nosso app das providers, depois a gente pode criar um provider só para fazer esses binds aqui, no caso de transaction a gente não pode trabalhar com singleton, que é um padrão que a gente vai seguir para as outras implementações, então aqui para esse caso, que é o de db, db transaction, a gente vai fazer a mesma coisa, mas eu não vou trabalhar com padrão singleton, então a gente vai fazendo isso, app, bind, aqui no bind a gente passa a nossa abstração,

**[04:36]** qual que é a abstração? Essa cara daqui, onde a gente vem injetando a nossa transaction interface, não é para utilizar a transaction interface, mas sim a classe concreta, que é justamente a transaction que a gente acabou de criar, que é a nossa db transaction, e por que esse cara aqui precisa não trabalhar com singleton? Porque para cada vez que você injetar, é uma nova conexão, ou seja, ele realmente precisa criar uma nova instância, nessa nossa db transaction, para conseguir fazer o rollback, porque se você tiver várias conexões ali para fazer essas transações, se você tiver com singleton, é a mesma conexão, então não vai funcionar, então nesse caso aqui em especifico, a gente não trabalha com singleton, isso aqui é bem importante.

**[05:25]** Feito isso, está tudo certo, a partir de agora, a nossa parte de transaction injetar está ok, e depois no nosso teste de integração a gente vai validar se realmente está funcionando, e eu te garanto que vai estar. É isso aí, e bora para a nossa próxima aula.

---

← [Modelagem da tabela de gêneros e relacionamentos](../m12-infrastructure-genres/f338-m12-a02-modelagem-da-tabela-de-generos-e-relacionamentos.md) · [Iniciando o repositório de gênero](../m12-infrastructure-genres/f338-m12-a04-iniciando-o-repositorio-de-genero.md) →
