---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 4
titulo: "Criando entidade Product"
duracao: "06:26"
status: transcrita
conteudo_id: 8616
video_id: "890a2fc3-0cd5-4b65-8ef6-56c70b391a29"
temas: []
---

# Criando entidade Product

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Testando facade para verificação de stock](../m05-store-catalog/f323-m05-a03-testando-facade-para-verificacao-de-stock.md) · [Implementando teste do FindAllProducts Usecase](../m05-store-catalog/f323-m05-a05-implementando-teste-do-findallproducts-usecase.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente inicia o nosso próximo módulo que nós vamos desenvolver aqui, nesse módulo, nesse capítulo que a gente vai trabalhar, legal? Até agora nós temos prontinho, prontinho, aqui o nosso Product ADM, onde a gente pode adicionar um novo produto, onde a gente pode verificar o estoque. Por outro lado, nós sabemos que a nossa loja, vamos dizer assim, ela tem, no final das contas, um estoque, ela tem estoque, ela tem produto, tem. Mas na hora da pessoa navegar, tem um catálogo de produtos, e é nesse catálogo de produtos que a gente vai focar, legal?

**[00:47]** Então o que a gente vai fazer? Primeira coisa, eu vou criar um outro módulo aqui para mim, e esse módulo eu vou chamar de Store Catalog, legal? Ou seja, tudo referente a catálogo de produto vai estar aqui, e você vai perceber que nós vamos ter também o nosso domínio, tá? E nesse nosso domínio, no final das contas, adivinha o que a gente vai ter? Nós vamos ter o nosso Product, tá? Então eu vou colocar aqui, Product.Entity.ts. E é agora que vem a pergunta, ou às vezes vem aquela situação, Wesley, mas eu já não tenho um Product aqui, você vai ter duas entidades com o mesmo nome?

**[01:38]** Sim, ela não necessariamente tem o mesmo nome, além de ter o mesmo nome, ela representa a mesma coisa. O grande ponto é que ela representa o produto por uma perspectiva diferente, por um contexto diferente. Então não há problema algum você repetir as suas entidades em vários lugares dos seus sistemas, desde que você consiga modularizar isso, como a gente está falando agora, legal? Então sim, nós teremos a nossa entidade de produto, e não necessariamente os atributos que a gente vai ter agora vão ser iguais aos atributos que nós temos lá no nosso Product ADM, legal?

**[02:27]** Então vamos criar esse cara rapidão aqui, novamente e somente para te lembrar, nosso ponto aqui é a gente testar a comunicação no sistema monolítico, entender essas regras. Eu não estou querendo aqui focar em validações, notifications, etc, etc, isso você pode ver no nosso módulo de Clean Architecture, legal? Então vamos lá, meu povo, o que nós temos aqui? Eu vou ter um export, default, legal, class, product, extends o nosso base entity aqui para mim, legal, implements o nosso aggregate root, porque esse cara é um root aggregator aqui para a gente, legal?

**[03:17]** Fora isso a gente vai pensar nos nossos atributos, então vou colocar aqui private name, que é uma string, vou colocar private description e vou colocar private price, mas o price aqui é o sales price, somente para você lembrar, no nosso Product ADM a gente tem o purchase price, ou seja, o preço de compra, e aqui nós temos o que? O preço de venda, então olha só que interessante, o produto é o mesmo, esse mesmo produto tem preço de venda, ele tem preço de compra, mas na entidade que a gente está separando, esses atributos simplesmente não estão juntos, mas eles estão e eles representam a mesma entidade, legal?

**[04:12]** E agora, somente para ficar um pouco mais fácil, eu vou criar um type aqui chamado de Product Props, e esse meu type aqui eu vou falar que ele tem um ID, que é do tipo ID aqui para mim, vamos lá, e o ID nesse nosso caso ele é obrigatório, por quê? Porque eu não vou criar novo produto aqui para mim de forma geral, é isso? Na realidade eu preciso sempre ter um ID, de uma forma ou de outra, vou colocar aqui um name, vou colocar um description e vou colocar o meu sales price, sales price aqui para mim, que é um number, legal? E agora no meu constructor, aqui ó, constructor, eu vou receber o meu props, porém, nesse meu props aqui, eu vou precisar ter algo mais ou menos assim, eu vou passar o props ID, o name, o description e o sales price aqui para mim, legal?

**[05:16]** E depois disso meu povo, o que a gente vai precisar ter? Eu vou simplesmente colocar alguns getters que a gente vai precisar, que é o get name, o get description e o meu get sales price, por quê que eu não estou colocando setter? Porque no contexto que eu estou, do meu catálogo, aqui nesse meu momento, eu não preciso ter um set, porque eu não vou alterar em momento nenhum o meu produto, tá? O meu contexto do store catalog é somente para exibir os produtos na tela, então nesse meu caso eu não preciso de setter, a minha regra é clara aqui galera.

**[06:02]** E com isso eu acabo de terminar, opa, o que esse string tá fazendo aqui? Eu acabo de fechar essa pegada aqui galera, a gente já tem agora aqui a nossa entidade product, que representa o mesmo produto daqui, porém, numa visão diferente. Maravilha? Próximo vídeo a gente continua firme, vamos que vamos!

---

← [Testando facade para verificação de stock](../m05-store-catalog/f323-m05-a03-testando-facade-para-verificacao-de-stock.md) · [Implementando teste do FindAllProducts Usecase](../m05-store-catalog/f323-m05-a05-implementando-teste-do-findallproducts-usecase.md) →
