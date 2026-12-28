---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Avançando com testes"
aula: 7
titulo: "Relacionando Item com Product"
duracao: "13:29"
status: transcrita
conteudo_id: 7676
video_id: "6be2552d-5f12-48e2-9a43-e5363d78580c"
temas: []
---

# Relacionando Item com Product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Avançando com testes](f319-m06-avancando-com-testes.md)

← [Ajuste no price do OrderItem](../m06-avancando-com-testes/f319-m06-a06-ajuste-no-price-do-orderitem.md) · [Jest vs SWC](../m06-avancando-com-testes/f319-m06-a08-jest-vs-swc.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora para a gente colocar e terminar esse nosso raciocínio para o nosso próximo padrão, eu quero dar uma recapiada em algumas coisas aqui. Como assim? O negócio é o seguinte, nós temos order e nós temos order itens, porém agora nós temos um camarada que é o nosso produto, e o nosso produto pode estar agora relacionado com o item, mas somente para a gente lembrar, nesse caso aqui, o produto não faz parte do mesmo agregado que o nosso order. Então vamos lembrar aqui, somente para recapitular, eu tenho de agregados, eu tenho o meu agregado que é o customer, eu tenho o agregado que é o order, e eu tenho um agregado que é o de product, esse customer ele tem aqui o address, que é um value object, o order ele tem o order item aqui dentro, e o product é só ele aqui, lembrando que a relação entre o order e o order item é pelo próprio objeto, por que?

**[01:20]** Porque eles fazem parte do mesmo agregado, agora a relação entre o order e o customer é por ID essa relação, por que? Porque ele só faz um apontamento para esse cara, porque eles estão em agregados diferentes. Mesma coisa vai ser o apontamento onde a gente vai ter o nosso item para o nosso produto, vai ser por ID e não vai ser por objeto, por que? Porque eles estão em agregados diferentes, é dessa forma como a gente está estruturando esse camarada aqui. Então o que eu vou fazer aqui para a gente dar uma brincada com isso? Primeira coisa, vamos deixar tudo privado de verdade, e agora eu tenho o ID, o price, o name, e agora eu vou adicionar um outro cara aqui, que vai ser o que?

**[02:14]** Eu vou colocar um private aqui, product ID, que vai ser uma string, e um outro cara que eu vou adicionar aqui, vai ser o price, vai ser a quantity, esse cara aqui, o que ele vai fazer? A gente vai ver a quantidade que a gente vai ter daquele cara, é basicamente isso que vai acontecer, ou seja, quando eu adicionar um item eu vou falar quantos itens eu quero, e nesse nosso caso a gente vai mudar um pouquinho o nosso construtor, então a gente vai para ID, name, price, aí eu vou colocar aqui o nosso product ID, e o nosso quantity, que é o nosso number aqui, legal?

**[03:04]** E agora aqui eu vou colocar o product ID igual a product ID, e o quantity é igual a quantity aqui pra gente. Só de eu ter feito isso, eu devo ter quebrado alguma coisa, será que não? Porque eu troquei essa assinatura, e nos nossos testes a gente usa item, né? Vamos ver como é que ficou essa pegada então aqui, npm test, vamos ver a parada quebrar agora, não quebrou, olha só que maravilha, por que que não quebrou? Porque a gente não está trabalhando ali com item de forma pesada, vamos dar uma olhada aqui como é que a gente está fazendo aqui com esse cara, vamos lá. Eu tenho o order spec, onde eu vejo se a ordem está vazia, se o cliente está vazio, maravilha, e agora eu tenho aqui esse meu order item, aqui nesse meu camarada, que o construtor dele está dando essa ziquezira aqui, inclusive, mas eu acho que por algum motivo o nosso jest, sei lá, alguma coisa aqui, ele fez essa parada passar e não deveria, tá?

**[04:12]** De qualquer forma, vamos arrumar esse cara aqui, tá? O product ID nesse nosso caso eu vou chamar de p1, e a quantidade eu vou colocar duas quantidades nesse cara, tá? E aqui o product ID eu vou colocar dois, e eu vou colocar duas quantidades também nesse cara, legal? E agora o nosso total, a coisa ela vai ter que ser diferente, tá? Por que? Porque quando eu falar que eu tenho dois desses produtos, ele aqui vai ter que dobrar o valor, né? E o nosso cara ele não tem que funcionar dessa forma. Então nesse caso, o total ele tem que ser 200 mais 400, tem que ser o total, legal?

**[05:02]** Então aqui ele está usando o total apenas de um cara, então esse cara tem que ser 200, e aqui ele está usando os dois itens, né? Então agora aqui esses dois vai ter que ser 400, é isso? Se eu não estou enganado? Então é isso aí, 100 e 200, então aqui vai ser 200 mais 400, na realidade é 600, né Wesley? Show de bola. E aqui vai ser 100 e 200, legal? Então eu tenho 400 mais 200, é isso aí. E agora esse nosso teste ele vai quebrar definitivamente. Vamos lá. E falhou o nosso teste, né?

**[05:47]** Então ele esperava 200, recebeu 100, né? Aqui pra gente já de cara, aqui esse cara já quebrou, legal? Uma outra coisa aqui pra gente, que a gente tem que olhar aqui nesse caso, é tentar entender como que a gente vai trabalhar com esse cara. Então o que acontece é o seguinte, se você perceber, a gente está pegando o total nesse cara aqui, né? Pra ver esse total, mas esse price do item está errado, legal? Porque eu tenho que ajustar o price correto do item. Então quando eu chegar em price aqui, eu vou falar que o price é igual o price vezes a quantidade aqui pra mim.

**[06:37]** Vamos ver se isso aqui vai resolver o nosso problema pra ver se o nosso teste ele vai passar. Show! Passou o nosso teste, então eu sei agora que está tudo bem comigo, eu estou trabalhando e está funcionando as coisas. Porém, eu posso fazer uma sacanagem. E se eu colocar, por exemplo, o valor de um item negativo ou alguma coisa desse tipo? Então isso também pode acontecer, a gente pode querer trabalhar dessa forma, tá? Então o que eu posso fazer aqui? Deixa eu duplicar essa linhazinha aqui, tá? E eu vou fazer o seguinte, deixa eu apagar esse item 2.

**[07:24]** Eu vou colocar o seguinte, should check if the item quantity is greater than zero, tá? Ou seja, o que que acontece, e se o cara colocar aqui no item que a quantidade desse cara é zero aqui, por exemplo, ou um valor negativo, ou qualquer coisa desse tipo? Vai dar ruim, né? A gente não pode, não pode acontecer isso, tá? Esse é o grande ponto, isso aqui vai ser zero, aqui a gente vai dizer que o cara não pode criar algo com zero.

**[08:12]** Então o que que eu vou fazer nesse caso? Eu vou dar um erro, tá? E eu vou fazer o seguinte, então eu vou dar um expect aqui pra mim, e nesse expect, ele vai esperar aqui o seguinte pra gente, ele vai dar um to throw, opa, calma que chega lá, o throw error tá falando que o item, aqui, quantity must be greater than zero. Show de bola, esse cara eu vou colocar aqui dentro, e daí já fica mais fácil da gente ver.

**[09:00]** Legal? Então o que que acontece, quando eu passar esse cara com zero, ele tem que dar esse erro aqui pra gente. Legal? Não é nem check, né? Should throw error, should throw error if the quantity, if the item, quantity is, aqui, isso mesmo. If item quantity is less or equal zero.

**[09:50]** Legal? Should throw error if the item quantity is less or equal zero. Show de bola. Então o que que vai acontecer? Eu vou rodar esse cara, e o teste não pode passar, legal? E pra fazer isso, eu clico em run aqui, esse teste ele tem que falhar, e falhou, certo? Não soltou erro aqui pra gente. Então o que que eu vou fazer agora? Eu vou implementar esse camarada aqui pra mim, e nessa implementação eu vou fazer a verificação que eu preciso no final das contas, tá? Como que eu posso fazer? Eu posso verificar logo aqui no meu construtor, tá? Quando o cara colocar a quantidade, eu posso dar um validate aqui e já colocar um erro, legal?

**[10:42]** Ou eu posso também, na hora que eu inserir aqui na ordem, eu fazer essa verificação aqui no meu validate. Eu posso fazer inclusive nos dois lugares. Eu posso colocar tipo isso ó, if this.items, item.quantity, é quantity que a gente tá usando? É isso aqui, item.quantity, vamos aqui no order item, é quantity, é isso aí. Então pra isso, nesse momento, eu preciso ter acesso a propriedade do quantity, quantity number, esse cara aqui, tá?

**[11:41]** Então se o cara for menor ou igual a zero, ele vai ter que dar esse erro aqui pra mim, legal? Basicamente é isso que vai acontecer. Ele vai verificar um por um, vai ver o valor de cada cara e vai retornar true ou false aqui pra mim. Minha Siri ficou muito louca galera, minha Siri me escutou aqui e pensou que eu tava falando com ela. Então vamos lá, o que que eu vou fazer? Eu vou rodar esse cara de novo, opa, é aqui que eu rodo né, vamos lá, e passou o nosso camarada. Então agora eu tô feliz porque eu consegui fazer essa validação aqui, tanto na minha order, o meu item eu não tô validando isso e eu poderia validar, né? Então depois a gente trabalha em cima dessas validações, vou deixar isso aí inclusive pra você validar isso e testar isso aqui, legal?

**[12:36]** Agora pessoal, que nós já terminamos isso, nós vamos iniciar uma nova etapa aqui desse nosso módulo. Por que que eu tô dizendo? Porque a gente vai falar de um assunto extremamente importante e que tem a ver com o DDD. E um padrão, vamos dizer assim, de implementação que eu não sei se já passou pela sua cabeça, mas que eventualmente vai fazer muito sentido pra você, principalmente quando você quer fazer alguma coisa com as suas classes, mas você não sabe muito onde pôr, tá gerando uma estranheza. Então a gente vai falar sobre isso aí no nosso próximo capítulo.

**[13:23]** Maravilha? Então é isso aí meu povo, um grande abraço e até o nosso próximo vídeo.

---

← [Ajuste no price do OrderItem](../m06-avancando-com-testes/f319-m06-a06-ajuste-no-price-do-orderitem.md) · [Jest vs SWC](../m06-avancando-com-testes/f319-m06-a08-jest-vs-swc.md) →
