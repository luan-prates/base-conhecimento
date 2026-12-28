---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Agregados"
aula: 3
titulo: "Agregados na prática"
duracao: "09:47"
status: transcrita
conteudo_id: 7659
video_id: "10e2c0b4-0ce7-4ecb-9e46-e3fd9faa329c"
temas: []
---

# Agregados na prática

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Agregados](f319-m05-agregados.md)

← [Entendendo Agregados](../m05-agregados/f319-m05-a02-entendendo-agregados.md) · [Introdução aos testes automatizados](../m06-avancando-com-testes/f319-m06-a01-introducao-aos-testes-automatizados.md) →

## Transcrição

**[00:00]** Bom, pessoal, então vamos fazer essa pegada aqui na prática para ficar mais claro, para a gente entender a implementação disso, que não é nada difícil. A orientação a objetos básica, porém, faz uma diferença bem grande. Então vamos lá. Primeira coisa que eu vou fazer aqui, eu vou criar uma entidade Order, e nessa entidade Order, eu vou criar uma classe Order aqui para mim. Nessa classe Order, o que você vai perceber? Vai perceber que eu vou ter um id, como a minha string, porque eu preciso de um id.

**[00:47]** Então eu vou colocar aqui, essa minha Order, ela vai ter um id, o que mais a minha Order vai ter no final das contas? Ela vai ter o CustomerId, e é aqui que eu quero que você preste bem atenção. Ela vai ter um CustomerId, ela não vai ter um Customer, entende? Ela vai ter apenas a referência do nosso CustomerId, que é uma string. Aí o que vai ter essa nossa Order, além disso? Ela vai ter os nossos itens. Então eu vou colocar aqui, itens. Esses itens agora aqui, como os itens fazem parte do mesmo agregado, o que eu vou fazer? Eu vou falar que essa minha Order, ela vai ter um array de OrderItem aqui para mim, legal?

**[01:42]** Que vai ser itens vazio, o meu Customer aqui, eu vou precisar deixar ele sempre inicializado, o meu id eu vou deixar, obviamente, sempre inicializado aqui também. Então essa é a nossa ideia básica. Agora a diferença aqui, que é a gritante, é que se está em diferentes agregados, você faz a relação por id. Se está dentro do mesmo agregado, a relação é pelo mesmo objeto, pela mesma classe aqui para a gente. Legal? Então essa é a pegada que a gente tem que ter. E agora a gente vai ter o nosso construtor aqui, que vai nos ajudar em todo o processo. A gente precisa passar também aqui os nossos itens aqui para a gente saber.

**[02:33]** Então o itens é OrderItem, id aqui ele já nos resolveu a vida aqui para a gente, legal? Então o que vai acontecer aqui no final das contas? Eu preciso criar a classe de item. Então vamos lá. Eu vou chegar aqui, vou criar a nossa classe chamada de OrderItem.ts, legal? Vou dar um export, default, order, item, sendo que nesse order, opa, export, default, class, order item, sendo que aqui dentro, o que eu vou ter? Eu vou ter um id, que é uma string, legal? Que vai ser o id do item, aqui nesse nosso caso. Eu vou colocar aqui também um name do item, para não dizer que eu tenho que criar uma entidade de produto que eu podia fazer a relação.

**[03:26]** Agora lembre-se, se a gente fosse fazer um produto, provavelmente o produto estaria em outro agregado e a relação aqui seria por id também. Então eu vou colocar o nome do item e eu vou colocar aqui o price desse item aqui, que é um preço, que é um number. E agora o que eu vou fazer? Eu vou ter o meu construtor aqui para mim, que ele vai fazer essa relação aqui que eu estou querendo, legal? Então o que acontece aqui nesse meu caso? Quando eu for criar um novo item, o que vai acontecer? Eu vou passar esses dados e a gente vai ter um price aqui para mim, legal? Então vamos lá, vamos entender e fazer essa relação. Eu estou em order agora aqui, você vai ver que eu vou fazer, no final das contas, dizer que eu tenho um array de order item.

**[04:22]** Então eu vou chegar aqui e vou falar, eu tenho um order item aqui, e esse order item é o camarada que vai me fazer a diferença, legal? Então já está importado aqui em cima, então agora eu tenho o meu cara aqui. Agora olha só que interessante, vamos imaginar que na hora que eu criar essa minha classe, eu já sou obrigado a passar o meu order item, legal? Então o que eu vou fazer? Eu vou colocar aqui para mim, por exemplo, nem vou fazer isso, depois a gente adiciona a regra de negócio e coisas desse tipo, vamos deixar apenas a inicialização. Agora o que eu vou fazer? Eu vou criar um arquivo aqui chamado main.ts, ele não está dentro da pasta da entidade, mas ele está dentro da pasta src direto, então a gente tem uma pasta chamada entidade e a gente tem a pasta main.ts aqui para a gente, legal?

**[05:20]** E aqui o que eu vou fazer no final das contas? Eu vou criar um objeto chamado customer, let customer é igual a new customer aqui para a gente, sendo que esse new customer tem um id, onde eu vou colocar 1, 2, 3 e o nome eu vou chamar de Wesley, legal? Wesley Williams. Agora o que esse customer precisa? Ele precisa de um endereço, legal? Então o que eu vou fazer? Eu vou colocar um let address, o address pode ser aqui uma constante, constante address é igual a new address aqui para a gente, sendo que esse new address vai trazer aqui algumas coisas preenchidas que vai nos ajudar aqui com esse preenchimento, legal?

**[06:11]** E agora o que eu vou fazer? Eu tenho que pegar o meu cliente e relacionar com o meu endereço. Então essa que é a grande história aqui que eu preciso. Lembrando, se qualquer dado desse estivesse inválido, eu ia ter um erro de validação aqui também. Eu posso também dar um customer.activate, tá? Porque ele já me dá essa opção aqui, esse método aqui, customer.activate, apesar que eu acho que ele começa como true, né? Mas tá aqui, eu consigo dar esse customer.activate. Agora que eu tenho esse meu customer aqui, o que eu vou fazer? Vamos trabalhar em cima da nossa order.

**[06:56]** Então para a nossa ordem funcionar, a gente tem que criar itens, tá? Então eu vou criar aqui para a gente o nosso item 1, legal? Sendo que o meu item 1 aqui nesse nosso caso, o que ele é? Ele é igual a um new item, que a gente vai ter um order item, sendo que esse order item ele precisa de um nome, de um ID e de um price, legal? E agora a gente vai fazer a mesma coisa com o item número 2, certo? Onde eu tenho o número 2 e eu tenho o meu price, que é 15, aqui para mim. Então olha só que maravilha, meu povo! E agora eu posso criar a minha ordem, tá?

**[07:43]** Sendo que a minha ordem, o que ela vai ser? Ela vai ser igual a new order, aqui para a gente. Sendo que essa nossa new order, o que ela vai ser? Ela vai ter um ID, ela vai ter, qual que é o segundo item da ordem que ele preencheu com 1, 2, 3? O customer ID, nossa que interessante, né? Então esse 1, 2 e 1 array de itens aqui que eu tenho. Galera, olha só que muito louco, tá? Então aqui eu criei uma relação, parece até aqueles projetinhos de faculdade que a gente está trabalhando, mas o ponto que eu estou querendo mostrar aqui para vocês é o seguinte, tá?

**[08:32]** O ponto que eu estou querendo mostrar é que esses caras aqui fazem parte de um agregado, esses caras fazem parte de um outro agregado, a relação de um agregado com o outro aqui é uma relação de ID, e a relação desse agregado com esse cara aqui é uma relação de objeto, de entidade, porque eles estão dentro do mesmo agregado. Então cliente vai o ID e os itens vai o nosso objeto do item, porque eles estão no mesmo agregado, cliente ID vai com o ID apenas porque eles estão em agregados diferentes. Maravilha, meu povo?

**[09:18]** Então espero eu que você tenha entendido, eventualmente ficou até um pouco repetitivo, mas eu acho que vale a pena a gente ir pegando essa ideia aqui, porque começa a fazer sentido. O que a gente está criando, tá? Olha só que interessante, a gente tem ordens de um cliente pelo nosso ID. Show de bola? Então é isso galera, um grande abraço para vocês e até o nosso próximo vídeo.

---

← [Entendendo Agregados](../m05-agregados/f319-m05-a02-entendendo-agregados.md) · [Introdução aos testes automatizados](../m06-avancando-com-testes/f319-m06-a01-introducao-aos-testes-automatizados.md) →
