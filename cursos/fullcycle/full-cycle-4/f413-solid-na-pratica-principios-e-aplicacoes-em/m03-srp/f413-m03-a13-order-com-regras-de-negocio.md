---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 13
titulo: "Order com regras de negócio"
duracao: "10:02"
status: transcrita
conteudo_id: 15424
video_id: "65ea69d7-d1b0-4005-abe4-3a3b8eef84fe"
temas: []
---

# Order com regras de negócio

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Isolando produtos](../m03-srp/f413-m03-a12-isolando-produtos.md) · [Finalizando checkout e considerações](../m03-srp/f413-m03-a14-finalizando-checkout-e-consideracoes.md) →

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente começou a perceber que a gente está vazando responsabilidades dentro da nossa classe de checkout, tá? Agora, se você perceber, né, quem que de forma geral seria responsável por fazer todos esses cálculos com os pedidos e tudo mais? Se você perceber, a nossa própria classe de order, né? O order é uma entidade muito forte aqui que ele acaba concentrando todos os produtos, realizando, né, todo o processo de precificação final, de forma geral. Então, o que a gente pode fazer é que, ao invés de a gente utilizar o order como está aqui, ó, que é uma classe totalmente anêmica, a gente pode colocar regras de negócio nela para que esses cálculos não fiquem mais presos no nosso checkout.

**[00:55]** Então, o que eu vou fazer aqui nesse meu caso? Eu vou colocar dados que são importantes para mim, que é o subtotal, eu preciso também ter o meu tax, preciso também ter o meu custo, né? De shipping, né? Pra parte de entrega, e pra isso eu vou precisar receber então os meus itens, que nesse caso vai ser o meu product e a minha quantidade aqui. E lembrando que esse product também é uma entidade para mim aqui. Beleza? Agora que eu tenho essa linha, eu também vou precisar de um tax, né? Para eu conseguir fazer o cálculo da minha taxa, tá? E nesse caso, eu vou chamar esse cara de tax service.

**[01:43]** Mas eu quero fazer, deixar uma coisa clara aqui pra vocês pessoal, esse serviço aqui de forma geral ele tá muito mais pra um serviço de domínio do que necessariamente um serviço que vai calcular no banco de dados ou algo desse tipo, então ao invés de eu usar esse tech Calculator aqui, eu vou criar, na realidade, uma entidade, porque eu não quero nem misturar isso com um serviço de domínio pra eu passar um monte de coisa pra ele, né? Eu não quero nem cair nesses aspectos, inclusive, de Domain Driven Design, aqui e tudo mais. A única coisa que eu vou fazer é eu vou colocar isso aqui como text, legal? E o shipping cost, eu também vou colocar aqui, shipping, eu vou colocar aqui para mim, shipping, aqui também, beleza?

**[02:36]** E a gente vai ter que, obviamente, criar esses elementos para facilitar a minha vida. Então, aqui eu vou criar um arquivo chamado tex.ts e nesse tex.ts eu vou pegar o que tem aqui no meu tex calculator e eu vou simplesmente copiar e jogar esse cara aqui dentro. E eu vou chamar esse cara de tex dessa forma aqui para mim. E esse tax provavelmente depois a gente vai ter que ajustar ele, inclusive com o construtor, eu vou fazer a mesma coisa aqui pro meu shipping service. Eu vou colocar ele com uma entidade chamada shipping.ts e esse shipping service eu vou colocar ele aqui dentro apenas como shipping.

**[03:26]** Legal? E aqui ele tem os cálculos que ele também vai realizar. Então, eu tenho meu shipping e eu tenho a minha forma de eu conseguir calcular tudo isso para mim. Agora que isso aqui para mim está mais claro, o que eu vou fazer? Eu vou dar um dis.subtotal. E aqui eu digitei errado, né? subtotal meu subtotal é igual a dis.calculate o meu subtotal que eu tenho aqui, então ficaria dis. na realidade não é dis.calculate subtotal, é, pode ser eu vou criar uma função um método aqui embaixo para mim, para eu fazer esse cálculo, então, agora aqui. Então, eu vou fazer o seguinte, ó. Eu vou colocar private calculate subtotal e ele vai fazer, no final das contas, a mesma coisa que essa nossa classe de checkout service está fazendo.

**[04:22]** Se você pensar bem, eu estou trazendo a responsabilidade agora aqui de fazer o cálculo do subtotal para o minha order aqui para mim. Uma outra coisa que eu também já vou pedir para ele fazer é um get total price, porque eu vou precisar saber o preço total que eu vou ter, que é o subtotal, a taxa e o valor do frete aqui para mim. Agora, o que que eu vou precisar fazer? Uma vez que eu tenho o subtotal calculado, eu vou colocar aqui dis.tax é igual a tax .calculate tax aqui pra mim. Então, agora ele vai fazer o cálculo da minha taxa e vai colocar aqui dentro. E agora, eu vou colocar também que this.shippingCost é igual a shipping, calculateShipping, vamos ver como é que é o nome que ele está aqui, calculateShipping mesmo.

**[05:19]** calculateShipping, como ele está aqui, e ele vai fazer esse meu cálculo aqui do meu shipping cost também. Uma vez que eu tenho tudo isso, no final das contas, eu já consigo pegar o preço total daquilo que eu estou precisando e o que eu vou fazer agora é, no final das contas, criar um padrão da minha order, que nesse meu caso vai ser o meu DTO. Então o que eu vou fazer, eu vou aqui criar um order DTO.ts e nesse meu order DTO.ts eu simplesmente vou colocar export interface, order DTO e aqui eu vou colocar itens product id, a quantidade e eu vou colocar itens, product ID, a quantidade, e eu vou colocar também aqui o price, que vai ser um number aqui para mim.

**[06:15]** Vou também colocar o total price que eu preciso, o tax, quanto é o valor só de taxa, e o shipping cost também eu vou colocar aqui para mim. Agora que eu tenho esse padrão, inclusive aqui eu poderia já colocar o meu ID da minha order aqui também. Eu vou deixar essa order sem ID porque eu não quero importar pacote do UUID ou gerar um número sequencial. Só para você saber porque eu vou deixar sem UID para facilitar um pouco a nossa vida aqui também. E agora eu vou criar um método chamado toGTO que no final das contas, esse método toGTO ele vai passar um order de TO aqui para mim e agora eu vou dar um return e vou torcer aqui para o meu copilot ele conseguir preencher no formato que eu tô querendo.

**[07:07]** Tá? E o order de show eu tenho que importar. Beleza? Então, agora, olha só que interessante, pessoal. Eu tenho tudo o que eu preciso pra fazer os meus cálculos, pegar o frete, pegar a taxa, tudo isso concentrado no meu order. E lembrando sempre, tá, pessoal? Tudo isso aqui poderiam ser estratégias diferentes, padrões diferentes, para evitar esse acoplamento forte. Não quero trazer esse aspecto aqui, eu só estou focando, principalmente nesse momento, no nosso single responsibility, legal? E agora que eu volto aqui no meu checkout service, aqui eu já posso fazer diferente. O que eu posso fazer é eu posso colocar const order é igual a new order aqui pra mim.

**[07:58]** Legal? E nesse meu new order eu posso colocar os meus itens com os produtos, posso colocar o desponto. Nesse momento eu posso escolher meus itens com os produtos, posso colocar o disponto. Nesse momento, eu posso escolher se eu vou passar um tech service que eu for colocar. Nesse caso, eu vou colocar aqui pra mim como entrada as minhas próprias entidades de tax e shipping. Então, eu vou colocar aqui import tax from entity tax e import shipping from entity shipping esse tax calculator eu vou tirar daqui e agora aqui eu vou simplesmente colocar this tax eu, na realidade eu preciso adicionar esse carinha aqui também, né?

**[08:54]** tax e o shipping aqui, tá? Galera, só pra você saber e novamente, tá? Eu não tô querendo fazer algo complexo aqui, normalmente nós embedaríamos tanto o tax quanto o shipping dentro de um serviço de tax e shipping aqui também, tá? Só pra deixar cada vez mais claro isso aqui pra você, beleza? Agora que eu tenho esse, eu tenho tax e tenho diz.shipping aqui pra mim. Então nesse momento eu tenho a minha order, que é o que eu tava precisando. Então, agora, eu não preciso mais calcular tax, calcular shipping cost, porque o meu order, ele já consegue fazer tudo isso. E eu vou tirar daqui, ó, esse shipping service aqui também. Lembrando que eu vou deixar esse cara aqui, ó, atenção, entidade, tá? Somente pra deixar bem claro aqui pra gente.

**[09:51]** E agora nós podemos ir para o nosso processo de realização de pagamento. No próximo vídeo a gente vai fazer isso aí. Vamos nessa.

---

← [Isolando produtos](../m03-srp/f413-m03-a12-isolando-produtos.md) · [Finalizando checkout e considerações](../m03-srp/f413-m03-a14-finalizando-checkout-e-consideracoes.md) →
