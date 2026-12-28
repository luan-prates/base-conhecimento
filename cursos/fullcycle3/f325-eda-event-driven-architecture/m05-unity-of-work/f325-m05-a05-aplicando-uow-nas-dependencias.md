---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 5
titulo: "Aplicando Uow nas dependências"
duracao: "05:48"
status: transcrita
conteudo_id: 10620
video_id: "99826d3c-4e0a-45a7-86de-c12720d4dafb"
temas: []
---

# Aplicando Uow nas dependências

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Redefinindo testes](../m05-unity-of-work/f325-m05-a04-redefinindo-testes.md) · [Testando endpoints](../m05-unity-of-work/f325-m05-a06-testando-endpoints.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos ajustar os nossos efeitos colaterais, os nossos efeitos colaterais. Olha pessoal como é importante a gente ter teste, sem teste a gente não chega em lugar nenhum né. Então aqui ó, o nosso teste de createAccount ele quebrou, por quê? Porque provavelmente esse mock ele não tá mais fazendo parte da nossa interface, lembra que a gente adicionou um novo método? Então a gente vai ter que acessar esse mock aqui e botar o nosso método updateBalance. Então tá aqui o nosso updateBalance, com esse mock aqui a gente resolve esse problema. Vamos ver se a nossa aplicação tá passando aqui galera. Vamos lá, go test e passou, mas aqui na parte web, beleza não tem problema, tá funcionando de outra forma, porque a gente vai ter que ajustar também essa parada lá na execução do nosso servidor web e no nosso método main ali, onde a gente registra todas as nossas dependências.

**[01:17]** Então olha só que interessante aqui, vamos lá no nosso método main aqui pra gente conseguir fazer esse ajuste. Olha só, a gente inicia criando uma conexão com um banco de dados, aí a gente cria um event dispatcher, um transactionCreateEvent, beleza, pra gente definir qual que é o nosso evento e depois a gente vai aqui ó, clientDB e depois a gente tem o accountDB, o transactionDB com os caras que a gente precisa. E baseado nesses caras, a gente vai entrar com essas informações no nosso use case conforme a gente precisa. O grande ponto em todos esses aspectos aqui, é que a gente tem o Unit of Work agora, que muda completamente as coisas e é isso que eu quero fazer agora aqui.

**[02:13]** Primeira coisa pra gente trabalhar com ele, a gente precisa de um contexto, beleza, context.background e o Unit of Work. Eu vou precisar de uma nova instância do Unit of Work aqui, legal, que é o meu contexto e eu tenho que passar o meu banco de dados. E agora eu vou registrar os caras que eu tô querendo, legal, ou seja, eu vou registrar a minha account e eu vou registrar a minha transaction. Então vamos lá, olha só, uo.register, qual que vai ser o nome, accountDB e aqui eu vou passar, como eu vou trabalhar com transação, eu vou passar um tx aqui, que é o sql.tx pra gente conseguir fazer as nossas transações.

**[03:02]** E esse cara aqui, ele retorna uma interface vazia aqui pra gente. E como que a gente vai fazer agora aqui? Eu vou dar um return, database, new account, passando o tx pra esse cara aqui. É assim, dando um pouquinho, Unit of Work, né, dessa forma aqui e o cara que eu vou passar, obviamente, não é o tx, é o banco de dados aqui pra mim, beleza? E agora eu vou fazer a mesma coisa com o meu transactionDB, legal, onde eu vou retornar o meu transactionDB aqui. Feito isso, galera, olha só que interessante, vamos lá pro createTransactionUseCase, perceba aqui que ele tá todo quebrado, por quê?

**[03:57]** Porque a gente não tem mais transactionDB e nem accountDB, a gente tem aqui o nosso Unit of Work, legal? E agora aqui, o restante, por enquanto, são transações normais, a gente não precisa do Unit of Work, legal? Então com isso, de forma geral, a gente conseguiu resolver alguns desses caras aqui. Eu não preciso chamar esse transactionDB mais aqui diretamente, por enquanto, porque eu tô usando o Unit of Work, beleza? Então o meu main aqui tá passando, mas provavelmente a gente tem um problema aqui na parte de web pra gente rodar o nosso transaction handler, tá? Então vamos tentar resolver esse cara aqui.

**[04:43]** Bom, o que acontece quando nós vamos rodar o nosso transaction handler aqui no nosso banco de dados, no final das contas? O grande ponto é que mudou um pouco a nossa assinatura, né? Por quê? Olha só, eu tenho o createTransaction, beleza, recebi os dados da minha transaction e eu vou retornar meu output. Mas lembra, pra eu chamar esse cara, eu preciso de um contexto, lembra? E o meu contexto, eu vou fazer o seguinte, ó, contexto, dois pontos igual, r.context, eu tô pegando o contexto, inclusive, da minha própria request e aqui eu vou colocar esse contexto aqui dentro. E aí a gente resolveu esse tipo de problema também.

**[05:31]** Em tese, galera, se você olhar aqui, a gente não tem nenhum erro. O que nós vamos fazer? No nosso próximo vídeo, a gente vai botar tudo isso aqui pra rodar, pra ver se realmente os dados estão legais aqui pra gente. Legal? Então, vamos lá, até o nosso próximo vídeo.

---

← [Redefinindo testes](../m05-unity-of-work/f325-m05-a04-redefinindo-testes.md) · [Testando endpoints](../m05-unity-of-work/f325-m05-a06-testando-endpoints.md) →
