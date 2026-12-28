---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 3
titulo: "Preparando UseCase"
duracao: "10:39"
status: transcrita
conteudo_id: 9104
video_id: "c76b1baf-c9dc-400c-b3fb-43a88f888322"
temas: []
---

# Preparando UseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Implementando product e order](../m09-checkout/f323-m09-a02-implementando-product-e-order.md) · [Criando primeiro teste para client](../m09-checkout/f323-m09-a04-criando-primeiro-teste-para-client.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai aqui para o nosso próximo passo, né? O que eu quero fazer? Eu quero, vamos dizer assim, pensar em como pode ficar o nosso caso de uso, tá? Perceba que eu não estou trabalhando com repositório, nada disso, para a gente entender como que vão ficar essas transações, tá? Então o que eu vou fazer? Eu vou criar aqui a nossa pastinha de use case, tá? Tá aqui a nossa pastinha de use case e nessa nossa pasta aqui de use case eu vou criar o nosso use case de place order aqui para a gente.

**[00:45]** E no place order eu vou criar o nosso querido camarada chamado de placeorder.dto.ts, tá? Então quando a gente vai criar uma nova ordem de serviço, a gente tem que pensar no seguinte, a gente vai ter uma interface chamada de place order, tá? Input DTO, tá? E nesse place order a gente vai precisar ter o que? Um client ID, legal? Os meus produtos, mas os meus produtos aqui, tá? No final das contas eu não quero uma lista de strings, isso que eu quero que você entenda. Eu quero uma lista e essa lista eu quero que ela me retorne o ID dos produtos, tá?

**[01:31]** Então eu vou colocar assim, ó, product ID com uma string e aqui sim é um array aqui para a gente, legal? E a gente vai ter também o nosso export interface, né, place order output DTO, onde a gente vai ter o ID da nossa ordem, a gente vai ter o invoice ID, ou seja, o ID do invoice, ou seja, da fatura que vai ser gerada, a gente vai ter o status da transação aqui também, o total da transação e a lista de produtos no final das contas. Então eu vou colocar products, tá, e o mesmo esquema ali, product ID e aqui ele retorna dessa forma aqui para a gente, legal?

**[02:25]** Então com isso eu sei a entrada e a saída aqui dos dados do nosso caso de uso. E agora, no nosso caso, eu vou colocar assim agora, ó, vou criar, né, place order ponto use case ponto ts, tá? E esse cara agora aqui, que a gente tem que tomar muito cuidado, porque no final das contas o que a gente sempre tem que pensar é que tem bastante operação. Esse caso de uso, no final das contas, é o mais complexo, porque ele utiliza as façades de todos os outros módulos, tá? Então isso que é interessante. Primeiro a gente vai definir quais são as operações, para depois a gente conseguir fazer a implementação, tá?

**[03:20]** A gente vai criar os testes, tudo bonitinho, então vou colocar aqui implement use case interface, né, legal? Aqui a gente vai ter o construtor, o input e o output. Então vou colocar aqui, ó, importando esse cara e importando esse cara aqui para a gente. Então esse cara aqui, tá, basicamente é o nosso caso de uso. O grande ponto é que se você perceber, o nosso caso de uso vai ter que consultar clientes, ele vai ter que pegar produtos, ele vai ter que gerar invoice, ele vai ter que fazer aprovação, tem um monte de coisa que o nosso use case faz com dependências externas, e graças a Deus essas dependências, no final das contas, elas vão ser façades para a gente conseguir trabalhar, tá?

**[04:21]** Então antes da gente pensar qualquer coisa, eu quero definir com vocês a lógica do que esse camarada vai ter que fazer, tá? O que esse cara vai ter que fazer primeiro? Ele vai ter que buscar o cliente, legal? Caso não encontre, ele vai retornar um client not found, legal? O que mais esse camarada vai fazer? Ele vai validar se todos os produtos, tá? Se todos os produtos que estão sendo passados ali são válidos, tá? Porque muitos desses produtos podem vir com zero, o produto pode não existir, esse produto a gente tem que verificar o estoque dele, então a gente tem um monte de coisa aqui.

**[05:15]** Então eu vou colocar aqui, ó, validar produto, show de bola? E agora que a gente já validou o nosso produto, o que eu vou fazer? Eu vou recuperar os produtos aqui comigo, legal? Ou seja, pegar todos os dados dos meus produtos. Show de bola? Primeiro ponto montado. Segundo ponto que a gente precisa também agora aqui, a gente precisa criar o objeto do cliente, né? Do client. A gente tem o domínio client aqui, então a gente vai pegar os dados e criar esse objeto.

**[06:02]** Outra coisa que a gente vai precisar fazer, criar o objeto da nossa ordem, da nossa order de serviço, onde a gente vai passar o client e o product, né? E os products aqui no final das contas. Uma vez que a gente tem essas informações em mãos, adivinha o que a gente vai fazer? Nós vamos processar o pagamento. Então agora a gente vai process o payment, a gente vai usar a façade do payment, façade, o process aqui, onde a gente vai ter um order, um order ID e a gente vai ter o amount total que a gente vai processar esse pagamento.

**[06:49]** Uma vez, e aí a gente vai ter o seguinte, caso o pagamento seja aprovado, adivinha o que a gente vai ter que fazer? A gente vai ter que gerar o invoice, gerar a fatura. Uma vez que a fatura está aprovada, o que eu vou fazer? Eu vou mudar o status da minha ordem para a aprovada, né? Approved. Legal? Approved. Aproved. Legal? Difícil, hein? Tá difícil. E agora que eu mudei esse camarada aqui, o que que simplesmente eu vou fazer?

**[07:42]** Eu vou retornar o resultado. Aí é retornar DTO. Então se você perceber, galera, a gente tem bastante coisa aqui pra fazer, né? Então a gente tem que buscar o cliente, validar produto, recuperar dados, criar objeto, criar objeto da ordem, process payment, então assim, tem bastante coisa. E obviamente que tudo isso que a gente está falando tem que ter o quê? Testes. Porque senão a coisa não dá muito bem. Além disso, como a gente vai ter que trabalhar aqui invariavelmente com o banco de dados, nós vamos ter que criar uma gateway que tenha o mínimo de informações pra gente consultar o banco nesse momento, né?

**[08:32]** Desde que a gente vá aprovar um cara, a gente pegar esses dados aqui da nossa ordem. E é por conta disso que nesse momento, o quê que eu vou fazer? Eu vou criar a nossa gateway aqui também. Então vamos lá. Eu vou criar aqui. Vou colocar aqui gateway. Aqui pra mim. E aqui eu vou colocar assim, checkout.gateway.ts, legal? E essa minha gateway eu vou ter aqui um export default interface, então eu vou colocar aqui checkout gateway. E aqui eu vou ter o quê? Eu vou ter que adicionar uma nova ordem, porque eu vou ter que poder adicionar uma ordem no nosso sistema, ou seja, o cara contratou, tem que adicionar uma ordem de serviço, legal?

**[09:30]** Sendo que essa ordem ela faz parte aqui do nosso model, order, aqui pra gente, legal? Outra coisa que eu preciso, eu preciso buscar a minha order, legal? Onde eu passo o ID, tenho string, e aqui eu tenho uma promise que eu vou retornar a minha order, ou não vai encontrar nada aqui pra mim, tá? Então com essa gateway aqui, eu já consigo, pelo menos, buscar as minhas orders e adicionar as orders aqui num banco de dados, numa API, não interessa, a gente vai trabalhar com repositório, por isso que a gente tá trabalhando aqui com essas gateways que vão, o repositório no final das contas vai implementar a gateway aqui pra gente, beleza?

**[10:20]** Próximo vídeo o que a gente vai fazer, a gente vai iniciar essa construção, mas, porém com tudo todavia, a gente vai criar os nossos testes pra ir ponto a ponto do que a gente precisa fazer, fechou? Um grande abraço e até o próximo vídeo.

---

← [Implementando product e order](../m09-checkout/f323-m09-a02-implementando-product-e-order.md) · [Criando primeiro teste para client](../m09-checkout/f323-m09-a04-criando-primeiro-teste-para-client.md) →
