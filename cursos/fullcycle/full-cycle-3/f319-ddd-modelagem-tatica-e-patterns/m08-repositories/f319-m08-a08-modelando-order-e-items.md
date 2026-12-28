---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 8
titulo: "Modelando Order e Items"
duracao: "11:05"
status: transcrita
conteudo_id: 7801
video_id: "7fdb6d29-d448-4da3-ae75-be66723ab27b"
temas: []
---

# Modelando Order e Items

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Implementando CustomerRepository](../m08-repositories/f319-m08-a07-implementando-customerrepository.md) · [Criando teste para OrderRepository](../m08-repositories/f319-m08-a09-criando-teste-para-orderrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente vai para o nosso último repositório. É isso mesmo, nós vamos aqui criar uma ordem, uma ordem de serviço, e nesse caso você vai perceber que para a gente criar essa ordem, a gente vai ter que criar basicamente uma transação atômica que crie tanto a ordem como o item da ordem. Além disso, a gente vai precisar fazer alguns novos relacionamentos. É isso mesmo, e por que eu estou dizendo isso? Porque uma ordem tem um produto, uma ordem item tem um produto, uma ordem tem um cliente, a gente vai ter que criar esses relacionamentos, e agora esses relacionamentos são realizados no banco de dados.

**[00:47]** Então vamos lá meu povo, o primeiro ponto que eu quero fazer aqui é a gente pensar aqui nos nossos testes. Vamos aqui criar um teste, vamos lá, em repositório, eu vou aqui do nosso Customer, eu vou duplicar esse cara, somente para facilitar um pouco nossa vida, eu vou dar um rename nesse camarada, e eu vou colocar aqui order.repository, e por que que nesse caso aqui eu não estou copiando tudo e colando? Porque a gente vai ter que fazer algumas modificações um pouco diferentes, por isso que nesse caso aqui eu não estou fazendo como no caso anterior.

**[01:34]** Então nesse ponto aqui eu vou dar um order.repository.test, a gente vai ter que apagar esses testes todos aqui dentro desse camarada, e aqui dentro você vai perceber que a gente vai ter que passar outros modelos, como o order model que a gente vai criar, o customer e tudo mais. Então esse aqui é um ponto importante. Então pessoal, vamos criar esses modelos aqui para que a gente consiga trabalhar de uma forma mais produtiva aqui. Então aqui eu tenho o customer model e o product model, eu vou duplicar esse camarada, e eu vou renomear esse cara para order model.

**[02:28]** Olha só que bacana, order model. E nesse nosso order model, no final das contas, o que que a gente vai ter aqui nesse order model? Vamos lá, vamos arrumar esse camarada aqui. O nome da tabela é orders, esse cara aqui eu vou chamar de order model, eu vou ter aqui uma primary key, column, aqui id string, aqui outro cara que a gente vai ter nesse caso aqui, vai ser o que? Um customer model, deixa eu apagar todo esse restante aqui para ficar mais claro agora aqui para a gente. Então primeira coisa é o seguinte, nós vamos ter que ter uma coluna, e aqui a gente vai ter que ter basicamente o nosso customer id, porém esse customer id no final das contas, deixa eu colocar até com underline aqui para ficar mais claro, o que que a gente vai ter que fazer?

**[03:26]** Ele vai ter que ser uma chave estrangeira, então nesse ponto aqui, o que que eu vou colocar? Eu vou colocar assim, uma form de key, nesse nosso caso, e essa nossa form de key, ela vai apontar para esse nosso customer model, é basicamente isso, então eu estou criando um relacionamento aqui para a gente. Uma outra coisa aqui, e é agora que eu quero que você preste bem atenção, esse customer model aqui, ele está fazendo um relacionamento apenas do id, então preste bem atenção agora, customer model, esse customer id, esse cara aqui está fazendo um relacionamento apenas do id, e daí você deve estar se perguntando, Wesley, e se eu quiser recuperar na hora que eu for fazer uma consulta de uma ordem, os dados completos de um cliente?

**[04:23]** Isso pode acontecer, se eu recuperar só o id, às vezes não vai me ajudar a trazer os dados completos de um cliente, então nesse caso aqui, o que que eu posso fazer? Eu posso fazer o seguinte, eu posso dar um declare aqui, normal, e eu posso colocar customer, legal? E nesse customer aqui, eu vou falar que esse cara é um customer model, e agora aqui, o que que eu vou falar? Eu vou colocar um cara aqui chamado de belongs to, e nesse belongs to eu vou apontar, então vou falar que esse meu customer, ele representa o nosso customer lá, ou seja, ele pertence àquele nosso cliente do nosso customer model.

**[05:12]** Então aqui eu recupero o id e crio a chave estrangeira, e aqui caso eu queira recuperar os dados do cliente, eu consigo recuperar esse cara aqui, legal? Então esse aqui é um outro ponto, e uma outra coisa aqui, obviamente, que eu vou criar, que vai ser o nosso total, que vai ser o total da nossa ordem, agora uma outra coisa que a gente vai ter que fazer aqui, vai ser criar o nosso order item, que são os itens da nossa ordem de serviço. Então eu estou duplicando esse cara aqui, eu vou chamar esse cara aqui de order item, e aqui dentro desse camarada, eu vou mudar isso aqui de order items, aqui pra mim, vou chamar de order item model, aqui também, legal?

**[06:06]** E agora, aqui a gente vai ter mais ou menos o mesmo esquema, eu vou ter o nome da tabela, tudo certinho, eu vou ter o id, agora o meu item, ele faz referência ao que? Ao meu produto, então o que eu vou colocar aqui? Eu vou falar que esse cara faz parte do meu product model, esse aí é um ponto importante, e aqui eu vou colocar o meu product, underline, id, aqui pra mim, da mesma forma que a gente fez no cara antigo, no cara do order, eu vou falar que esse é um order, que ele faz parte do product model, e aqui também é um belongs to product model, legal?

**[06:59]** Outra coisa que a gente vai ter aqui, é o seguinte, vai ser o nosso order, porque que eu estou colocando aqui o nosso order? Porque o nosso order, ele também tem esse relacionamento, porque? Porque o meu order item, ele faz parte do meu order model, então o que eu vou fazer? Eu vou duplicar esse cara, e eu vou colocar aqui, order model, e eu vou colocar order id, e aqui eu vou colocar o order model, e aqui eu vou colocar apenas order, porque? Porque aqui eu consigo recuperar a ordem inteira, aqui recupero apenas o id e crio o relacionamento no meu banco de dados, fora isso, obviamente, eu preciso de uns outros caras aqui, então vamos pegar aqui a minha coluna, e eu vou precisar do que?

**[08:05]** A quantidade, eu vou precisar também do nosso column para o nosso name, então vamos colocar declare, que é o name do meu produto, show, e aqui eu também preciso do price do meu produto, show de bola? Até agora está em ordem, então vamos lá, eu tenho a quantidade, o nome e o price, eu tenho o order, o order id, o product, o product id, e o meu id principal aqui, então com isso galera, eu já tenho o meu order item model, porém eu não sei se você percebeu, se eu chegar aqui no meu order item model, eu consigo pegar os dados de qual ordem a gente está falando, mas se eu chegar nas minhas ordens, aqui eu consigo pegar os meus itens, não, do jeito que está aqui, eu não consigo pegar os meus itens, e é por conta disso que eu vou fazer o seguinte, eu vou colocar os meus itens, declare itens, e eu vou falar que esses itens, é um order item model, onde eu tenho que inclusive agora

**[09:49]** importar esse camarada, porém não adianta eu apenas colocar esse cara dessa forma, eu tenho que colocar uma annotation, e essa annotation aqui não é uma coluna que nem o meu copilot está colocando, eu vou falar que é o seguinte, ele has many, ou seja, esse cara aqui, eu estou falando o seguinte, essa minha ordem, ela tem muitos itens, é basicamente isso, e o meu item pertence a uma ordem, basicamente isso, isso é muito comum nos ORMs, se você já trabalhou com algum ORM, é muito comum, então o que eu estou dizendo é que um item pertence a uma ordem, e uma ordem tem muitos itens, é basicamente isso que a gente está fazendo nesse momento, então agora nós já temos a modelagem de ordem, e a modelagem de item, com todos os seus relacionamentos, no próximo vídeo a gente vai começar a implementar o nosso teste, um grande abraço e até o nosso próximo vídeo.

---

← [Implementando CustomerRepository](../m08-repositories/f319-m08-a07-implementando-customerrepository.md) · [Criando teste para OrderRepository](../m08-repositories/f319-m08-a09-criando-teste-para-orderrepository.md) →
