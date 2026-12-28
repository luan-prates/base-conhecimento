---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 12
titulo: "Isolando produtos"
duracao: "07:59"
status: transcrita
conteudo_id: 15423
video_id: "70fc51bd-405a-43b9-9d7f-886843d8ae57"
temas: []
---

# Isolando produtos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Refatorando validação de estoque](../m03-srp/f413-m03-a11-refatorando-validacao-de-estoque.md) · [Order com regras de negócio](../m03-srp/f413-m03-a13-order-com-regras-de-negocio.md) →

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior a gente ajustou esse passo número 1, tiramos algumas responsabilidades que estavam no nosso checkout service agora, o que a gente vai fazer? mesma coisa se você perceber, qual que está sendo o problema aqui? eu estou conseguindo pegar todos os itens com os produtos que eu tenho disponível beleza? Agora, qual que é o grande problema? Quais são as responsabilidades aqui que a gente está violando? Nossa violação principal é, não é porque eu estou buscando os meus produtos pelos itens, mas sim pelo fato de eu estar fazendo um cálculo de subtotal dentro da minha classe de checkout.

**[00:45]** O que isso tem como consequência? Se em algum momento eu mudar a forma de cálculo, eu vou mudar novamente o meu checkout. É exatamente isso que eu não quero. Então, o que eu posso fazer aqui de cara para me ajudar com todos esses pontos? Eu posso ter, por exemplo, uma classe somente para fazer verificações de preço, de precificação. Então, nesse meu caso, o que eu vou fazer? Vou criar um arquivo, eu vou chamar ele de pricing, pricing-service.ts. Nesse meu pricing service, eu vou criar uma classe export pricing service e nesse camarada eu vou ter um construtor, no meu construtor eu vou passar um product repository para eu poder ter acesso aos meus produtos aqui para mim.

**[01:40]** Beleza? Então, é basicamente isso que eu estou fazendo e obviamente para que eu consiga ter acesso a esse meu repositório eu vou deixa eu só acertar aqui, espera um pouquinho beleza para eu conseguir acessar esse meu repositório eu tenho que fazer a inclusão desse cara aqui, então vou importar esse meu repositório, eu tenho que fazer a inclusão desse cara aqui. Então, vou importar esse cara aqui para dentro e agora eu vou fazer basicamente o que nós estamos fazendo aqui dentro, que é para buscar os meus produtos. Então, o que eu vou fazer? Nesse meu caso, eu vou criar um método async getItems withProducts onde aqui eu vou ter os meus itens, que no final das contas vão ser aqui o meu product id, que é uma string e eu tenho uma quantidade aqui pra mim maravilha, e depois disso eu vou ter aqui um promise retornando o quê para mim, no final das contas?

**[02:53]** Eu vou retornar um product do tipo product e eu tenho a quantidade do tipo number aqui para mim. Beleza? Deixa eu colocar aqui para a gente ficar com mais espaço para você poder acompanhar. Esse product do tipo product aqui, eu estou importando ele aqui para mim. E a quantidade é um number que acaba aqui para mim. E agora eu vou poder, aqui no final das contas, começar a brincar com todo esse resultado. Por quê? Porque agora aqui eu vou dar um return, e aí basicamente o que eu vou fazer é dar um promise.all e eu vou pegar exatamente no final das contas essa fórmula aqui, onde ele faz o mapeamento e ainda também para trazer as minhas quantidades então vamos fazer esse esse cara rolar aqui, então eu vou colocar item items.map assim que o item e aí eu tenho o const product que é igual a await this product repository item, e aí eu tenho o const product que é igual a await, diz product repository item.product id e agora aqui eu vou dar um return onde eu vou retornar o product e a quantidade aqui pra mim e depois que eu fizer isso eu tenho o meu fechamento desse cara.

**[04:29]** Eu acho que é mais ou menos isso aqui, agora deixa eu só ver aonde está os nossos errinhos clássicos aqui do nosso TypeScript. Então vamos lá, promise, promise com letra maiúscula não dá, né galera? Promise .all, daí eu tenho aqui o meu const, aqui provavelmente tem algum erro aqui também. Deixa eu botar ele aqui pra repreencher que vai ficar mais fácil em vez de ficar procurando aqui, vamos ver. Coloco aqui, beleza. Então, vamos lá. A gente tem aqui então os nossos itens, ele está mapeando, e eu tenho os itens aqui com os meus produtos aqui para mim. Maravilha? Então, se eu chegar agora no meu Checkout Service, o que vai acontecer?

**[05:20]** Eu vou pegar agora os meus itens aqui dos produtos que vão me ajudar a fazer o que eu estou querendo fazer. Então, nesse momento, o que eu vou fazer é pegar aqui os meus produtos. Então, para eu fazer isso, eu vou simplesmente dar um await, diz ponto pricing, service. Na realidade, eu poderia melhorar esse nome, né? Porque, na realidade realidade ele está pegando os dados dos itens com meus produtos poderia dar uma boa melhorada nisso aqui no final das contas, mas aqui eu vou dar um checkout. gto checkout.gto.items aqui pra mim e obviamente eu preciso importar esse meu cara aqui, então eu vou ter que colocar aqui um private pricing service e vou ter que importar esse meu pricing service aqui pra mim, né, vamos ver se ele acha não está achando, então vamos lá import pricing service aqui pra mim e agora ele não está mais utilizando, eu acho que o product repository.

**[06:29]** Então, eu vou apagar o product repository daqui e o product repository daqui também. Então, agora eu já tenho os meus itens. Agora, o grande ponto aqui está o seguinte, como é que funciona essa ordem de serviço? Se você perceber, eu estou que funciona essa ordem de serviço, né? Se você perceber, eu tô criando uma ordem de serviço aqui embaixo pra fazer o pedido, mas no final das contas, quem controla como é que faz a redução de preço, como é que faz os cálculos de preço, como é que junta todas essas opções, é a minha própria ordem de serviço. Então, o que que eu posso fazer? Aqui eu posso encapsular todas as características que eu tenho e colocar dentro da order e fazer a order realizar esses tipos de ação.

**[07:17]** Como assim? Eu tenho esse meu service aqui e eu tenho essa minha entidade order, legal? Então se eu olhar aqui, eu tenho uma entidade order aqui pra mim. Essa entidade order, se você perceber, ela está aqui totalmente anêmica. E por que que ela está realmente anêmica aqui nesse caso? Porque as regras de serviço que deveriam estar nelas estão aqui no final das contas, beleza? Então o que a gente vai fazer? No próximo vídeo a gente vai reescrever esse order pra gente conseguir colocar as principais regras de negócio pra fazer com que esse checkout fique mais limpo. Então vamos nessa.

---

← [Refatorando validação de estoque](../m03-srp/f413-m03-a11-refatorando-validacao-de-estoque.md) · [Order com regras de negócio](../m03-srp/f413-m03-a13-order-com-regras-de-negocio.md) →
