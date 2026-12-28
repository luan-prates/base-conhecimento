---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 10
titulo: "Checkout Service componentizado"
duracao: "09:35"
status: transcrita
conteudo_id: 15421
video_id: "ebb018c4-2ead-4568-9302-e048f023e9a3"
temas: []
---

# Checkout Service componentizado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Report generator](../m03-srp/f413-m03-a09-report-generator.md) · [Refatorando validação de estoque](../m03-srp/f413-m03-a11-refatorando-validacao-de-estoque.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora chegou a hora da verdade, tá? Eu tô pegando uma implementação aqui que eu fiz e, aparentemente, ela tá bem decente, tá, pessoal? E é muito comum você encontrar códigos parecidos ou, muitas vezes, bem piores implementados do que a gente vai trazer aqui. E eu quero fazer uma análise bem profunda do que essa classe está fazendo. E se você perceber, aqui do lado, Eu quero fazer uma análise bem profunda do que essa classe está fazendo. E se você perceber aqui do lado, nós temos diversos outros arquivos. Então, se você perceber, eu tenho aqui um bocado de estrutura aqui para a gente trabalhar, beleza? Mas vamos olhar aqui à primeira vista como que isso aqui está funcionando. Então, basicamente, eu tenho um serviço de checkout, né?

**[00:47]** Pra eu realizar a compra de algo. E se você olhar aqui, eu já tenho alguns componentes e, novamente, pessoal, tirando a liberdade de não utilizar a interface aqui, tá? A gente vai chegar nesses pontos. Mas, somente pra a gente ter mais clareza, perceba que aqui eu tenho claramente os componentes definidos de tudo que eu tô fazendo, que no final das contas é um stock service, ou seja, ele vai fazer verificação de estoque, tax calculator, ele vai fazer o cálculo das taxas, shipping service pra parte de entrega, payment pra fazer o processamento, order, né, pra gente buscar e fazer verificação em um banco de dados. E aqui também o produto, que é um product repository para fazer a consulta de produtos durante o processo de checkout também aqui.

**[01:35]** Então, o que acontece aqui que é interessante? Dentro dessa classe, eu tenho um método chamado processCheckout aqui para mim. Ele está recebendo um Checkout DTO. Legal? Então, se eu for aqui nos meus DTOs, você vai perceber que eu tenho um Checkout DTO e eu tenho um Response DTO também. Lembra que a gente falou para a gente não misturar a entrada e saída para evitar múltiplas responsabilidades? Então, isso aqui já está acontecendo. Então, se eu for no checkout de TO, eu tenho aqui o user ID, eu tenho os itens, o produto e a quantidade, eu tenho o endereço para entrega e eu tenho os dados para eu fazer o pagamento. Legal? Então, essa é a parte que eu tenho aqui do meu checkout service.

**[02:23]** E aqui, como resposta, eu tenho um response de TO. Legal? Esse response vai trazer o ID da ordem de serviço, o preço total, quanto que ficou ali de frete, se falhou ou não, e se tiver erro ou não, caso ele tenha tido falha. Então, até aqui também faz tudo sentido. Então, vamos fazer a verificação aqui desse orquestrador também, se a gente perceber aqui em relação ao nosso checkout. Então, a primeira coisa que a gente vai fazer é verificar o estoque. Então, eu vou lá, diz Stock Service, check Stock, né? Então, somente pra gente olhar aqui o nosso Stock Service, eu tenho aqui um estoque, né? Eu coloquei, obviamente, hardcoded, eu não preciso ter banco de dados ou qualquer coisa desse tipo, mas basicamente o produto 1 eu tenho 10, o 2 eu tenho 5, o 3 eu tenho 0, e eu tenho aqui o método checkStock, onde eu passo o produto, a quantidade, e ele vai retornar aqui para mim se eu tenho os itens disponíveis aqui no meu estoque.

**[03:30]** Basicamente é isso, então realmente eu tenho desacoplado realmente aqui a minha verificação de estoque, beleza? Então, estou verificando o estoque, se eu tiver o estoque maior que zero aqui nesse ponto, ou seja, se eu estou out of stock, se eu não tenho estoque suficiente, eu já vou retornar uma exceção falando que os produtos estão fora de stock e eu já estou trazendo inclusive os produtos aqui para mim. Maravilha, ponto um, chamei o componente externo, fiz a verificação e estou retornando a minha exceção. Segundo ponto, agora aqui, eu tenho uma forma para eu calcular os meus produtos e pegar o subtotal desses produtos. Ou seja, eu pego o checkout de TO, pego os itens que tem aqui dentro, né? Ó, tenho vários itens onde eu tenho o ID do produto e a quantidade. Então, vamos lá. Aqui, ó, ID do produto.

**[04:20]** E aqui eu faço um map. Aqui pra mim, passando o meu item. E nesse map map eu vou fazer uma busca no meu banco de dados, nesse caso um banco de dados fake, e vendo a quantidade desse cara aqui também. Então, se você for olhar aqui o meu repository, que é o meu product repository, você vai ver aqui que eu tenho um find by ID, onde eu passo o meu produto e verifico se ele existe. E, novamente, eu coloquei ele aqui em memória para não ter que ficar consultando o banco de dados aqui para mim. Então, basicamente, eu estou pegando aqui todos os produtos para eu conseguir calcular o meu subtotal. Então, eu peguei a lista dos meus produtos, que estão aqui, itens with products, consegui buscar então aqui, e agora eu vou fazer o cálculo eu vou dar um reduce e vou pegar a somatória e o item e vou multiplicar pela quantidade e aí eu vou ter o meu valor do subtotal então check novamente conseguir acessar um componente externo pra eu pegar o meu produto pra eu conseguir gerar o meu subtotal aqui também.

**[05:26]** Somente por curiosidade, você que deve ter olhado o meu Product Repository, você vai ver que eu recebi um ID e eu estou retornando um Product, que é uma entidade. Então, se eu olhar aqui nas minhas entidades, eu tenho uma entidade chamada Product, que no final das contas é só um mapeamento onde eu tenho o produto, o name e o price, porque eu não queria colocar nenhuma regra de negócio aqui. Somente para a gente ter pelo menos um mapeamento simulado aqui também. Feito isso, vou calcular os meus impostos. Então eu tenho um Tax Calculator, onde eu dou um Calculate Tax, onde ele vai fazer uma conta básica aqui de cálculos de imposto e tudo mais. Maravilha, outro componente externo, eu consegui calcular esse cara baseado no meu subtotal.

**[06:16]** Perfeito, agora eu vou calcular meu envio. Então, Calculate o Shipping para eu conseguir fazer, para colocar quanto vai ser o custo de entrega. E agora, finalmente, eu vou fazer o processamento do pagamento. Então, eu passo o ID da pessoa, o valor total, que é o subtotal, mais a taxa, mais o frete, e passei os dados de pagamento aqui. Se a gente tiver algum erro, vai falar que falhou, e aqui ele vai trazer o erro no pagamento. E por último, e agora não menos importante, eu vou criar uma nova order, um novo pedido, uma ordem de serviço, onde eu tenho que passar o ID, os itens dos produtos, o total, o valor que vai estar na taxa, o valor de frete, o status do pagamento e se deu algum erro que vai poder estar em branco.

**[07:10]** Então, se você olhar aqui, é basicamente esse nosso amigo aqui que vão ter essas informações. Beleza? Agora que eu criei esse meu objeto, eu vou salvar esse meu objeto no meu repositório. Eu tenho o order repository, onde eu dou um save. Aqui ele vai falar que o pedido foi salvo no banco de dados. Beleza? E agora eu vou retornar a resposta da minha ordem de serviço. Beleza? Então, aqui está uma forma de eu retornar, Beleza? Então, aqui está uma forma de meu retorno aqui, que é o meu checkout response DTO.

**[08:10]** Aqui eu coloquei na mão também, mas eu poderia colocar um to DTO aqui pra mim, em tese não teria problema, eu colocaria um order.to DTO aqui pra mim e ele traria aqui o meu resultado, né? Eu só tenho que acertar o tipo de objeto, tá faltando o user id e os itens, mas isso aqui é uma questão de ajustar, mas tá tudo beleza, de forma geral, tá aqui, eu vou até tirar dessa versão aqui o nosso to dto, só pra não gerar nenhum conflito aqui com o que a gente tá estudando. Então, se você olhar aqui, meu, de forma geral e obviamente de acordo com o limite de flexibilidade que eu quero trazer aqui nesse exemplo, é um código de forma geral bem decente se você for analisar eu separei os componentes cada parte tem a sua responsabilidade o meu process checkout ele tem uma entrada uma saída diferente pra não acumular responsabilidade.

**[09:07]** Basicamente, quase tudo que a gente cobriu até agora. Agora, a grande questão aqui é, a gente está realmente quebrando aqui o SRP, o Single Responsibility Principle, aonde que a gente estaria quebrando esse cara? Será que tem como a gente melhorar e ajustar essas nuances? Então é sobre isso que a gente vai falar no nosso próximo vídeo. Vamos nessa!

---

← [Report generator](../m03-srp/f413-m03-a09-report-generator.md) · [Refatorando validação de estoque](../m03-srp/f413-m03-a11-refatorando-validacao-de-estoque.md) →
