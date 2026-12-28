---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 9
titulo: "Entendendo componentes"
duracao: "09:38"
status: transcrita
conteudo_id: 15622
video_id: "cddba974-6487-4772-bff7-9d0ed6c6e328"
temas: []
---

# Entendendo componentes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Builder](../m02-padroes-criacionais/f414-m02-a08-builder.md) · [Builder sem director na prática](../m02-padroes-criacionais/f414-m02-a10-builder-sem-director-na-pratica.md) →

## Transcrição

**[00:00]** Bom, pessoal, para ficar um pouco mais fácil de você entender a ideia do padrão builder, eu resolvi aqui desenhar um pouco para você a solução que eu vou mostrar para vocês como exemplo, mas principalmente para você entender um pouco como que funciona a dinâmica dele aqui. Então, como que a gente vai fazer? Primeira coisa, a gente tem que entender os elementos que o padrão builder, ele tem e que ele utiliza aqui nos casos, tá? Então, deixa eu até aumentar o zoom aqui um pouco pra você, pra você conseguir ver um pouco melhor. Então, primeira coisa que a gente tem que entender, é que nós temos aqui, com o padrão builder, tá? Nós temos uma interface aqui no nosso caso.

**[00:46]** Então, essa interface aqui do nosso builder, ela faz o que no final das contas? Ela nos ajuda a fazer um construtor, ou seja, a base que todos os builders vão ter. Então, a gente tem a nossa interface aqui. O segundo ponto que a gente vai precisar ter aqui no final das contas é o quê? O nosso builder concreto, tá? Vou chamar ele de concrete builder aqui pra gente, tá? Ou seja, o builder concreto. Então, no final das contas, nós temos aqui esse cara utilizando, fazendo, no final das contas, a referência aqui para ele.

**[01:33]** Ou seja, ele está, no final do dia, implementando essa nossa interface aqui para a gente. Então, é mais ou menos nessa pegada que acaba acontecendo. Uma vez que a gente tem essa implementação aqui concreta, o que que a gente vai ter? Um outro cara. A gente tem um cara aqui chamado de product. Tá? O que que o product faz? O product é o que o builder gera como produto final. Tá? Ou seja, é o resultado gerado pelo builder, tá? Então, eu vou colocar aqui, ó. Resultado do que é gerado pelo builder. Bacana?

**[02:19]** Então, essa que é a ideia básica aqui nesse caso de como que funciona o builder. E aí, por último, nós temos um outro camarada que a gente chama de client. O client, ele é o cara mais simples da gente conseguir entender, porque o que o client vai fazer? O client é o cara que vai chamar o builder para pegar o nosso produto, que é o nosso resultado concreto aqui para a gente. Então, é basicamente isso que vai acontecer no meio dessa história. Então, por enquanto, é isso. Por quê? Porque a gente vai ter um outro elemento aqui nesse caso, que é chamado de director, tá?

**[03:08]** Ou diretor, ou director, o nome que você queira dar, tá? E esse cara, ele vai ser responsável por fazer a criação do resultado final utilizando o builder. Mas eu não quero falar especificamente dele nesse momento. Então, vamos pensar nessa construção aqui sem esse cara que a gente chama aqui de diretor ou director. No exemplo que eu vou mostrar para vocês, a gente tem alguns casos interessantes. O primeiro caso aqui é que a gente vai ter uma interface do nosso sistema. Essa nossa interface, no nosso caso, ela vai nos ajudar a criar um checkout. Então, somente pra gente entender, o produto final que nós vamos ter, no exemplo que eu vou te dar, o produto vai ser no final das contas um checkout. Deixa eu aumentar aqui a fonte pra você. Então a gente vai ter um produto queas um checkout. Deixa eu aumentar aqui a fonte pra você. Então a gente vai ter um produto que é um checkout.

**[04:08]** Legal? Pra gente ter o produto que é um checkout, a gente precisa ter uma interface. Então, como que vai ser a nossa interface? A gente vai ter uma interface que ela vai chamar de eu vou chamar ela de order checkout builder. Legal? Então pra eu fazer uma nova ordem de serviço ela de order checkout builder. Legal? Então, para eu fazer uma nova ordem de serviço através de um checkout builder aqui para mim. Beleza? Então, isso, cara, aqui para mim vai ser a minha interface. Essa minha interface, ela vai ter que ter alguns métodos que são importantes aqui para mim, e daí a gente fala disso. Mas, por exemplo, falar qual que é a order ID, adicionar os itens no nosso checkout, adicionar a forma de pagamento e todo esse tipo de coisa. Legal? Mas o grande ponto aqui no meio de toda essa história é que esse produto checkout pode ter variações.

**[05:02]** Como assim? Eu posso ter, por exemplo, um checkout onde eu vou utilizar, por exemplo, cartão de crédito. Então, eu quero um checkout pronto para eu fazer a utilização de cartão de crédito. Eu posso ter um outro checkout que eu vou utilizar para PIX, ok? vou utilizar pra PIX, ok? Mas, fora isso, eu posso ter outras formas ainda de eu trabalhar ainda com um checkout. Por exemplo, eu posso ter um checkout que é PIX, tá? Um checkout que é com cartão de crédito, eu posso ter um checkout que é PIX com cartão de crédito, mas nesse caso eu preciso, por exemplo, um endereço de entrega.

**[05:48]** Por quê? Às vezes eu estou comprando um produto virtual. O produto virtual eu não preciso de shipping address. Então, nesse caso, eu posso ter um checkout usando o cartão de crédito com endereço ou sem endereço. Então perceba que a gente começa a ter variações do mesmo produto final. E aí que o builder começa a brilhar, porque eu começo a ter acesso a essas diferentes opções. Então, por exemplo, eu posso ter cartão de crédito com endereço, um cartão de crédito sem endereço. Eu posso ter, por exemplo, um cartão de crédito que eu vou utilizar para uma Black Friday ou um cartão de crédito, uma forma de pagamento com cartão de crédito, que eu posso ter múltiplos itens e com desconto.

**[06:44]** Então, quando eu tenho múltiplos itens e com desconto. Então, quando eu tenho múltiplos itens, eu posso dar um desconto. Então, se você perceber, esse meu checkout, no final das contas, eu posso ter diversas opções. E essas opções ainda, elas podem ser subopções de acordo ainda com a forma de pagamento. Então, nesse momento, gera uma complexidade realmente de negócio. Por que eu posso ter PIX com endereço, PIX sem endereço? Eu posso ter PIX com múltiplos itens, eu posso ter cartão de crédito com múltiplos itens, sem desconto, com desconto, e todos esses formatos de construção do objeto vão depender muito de como eu vou fazer a organização dessas opções.

**[07:33]** Então, nesse tipo de caso, o que a gente pode fazer? A gente pode utilizar o padrão Builder para nos ajudar nessa tarefa. Então, a primeira coisa que eu quero que você entenda para o próximo exemplo que a gente vai dar, nós vamos fazer isso de uma forma um pouco mais simplificada. Nós vamos ter a nossa interface, nós vamos ter o produto final, que é o nosso checkout, que a gente tem as formas de pagamento e, obviamente, a gente vai ter que ter o nosso builder em si, tá? Como assim o nosso builder? Eu vou precisar criar um builder para o meu cartão de crédito. Então, eu vou chamar esse cara aqui de credit card checkout builder, por exemplo.

**[08:20]** E eu posso ter Pix checkoutout Builder aqui pra mim tá? Tanto esses caras aqui, todos eles implementam quem? Essa interface aqui de cima, todos esses caras usam essa interface aqui beleza? Então, essa que é a nossa ideia principal do que a gente vai trabalhar agora é importante que você consiga entender pra ficar um pouquinho mais claro na hora que eu mostrar código porque cada vez mais, quando a gente tem um monte dessas opções, a gente vai aumentando a complexidade com a quantidade de código, óbvio que eu não vou passar horas e horas programando isso do zero porque não faz sentido se é pra a gente explicar como que o pattern funciona, tá?

**[09:07]** Então, a nossa ideia principal aqui é essa. Ter uma interface, que é o nosso checkout builder. A gente tem um concrete builder, que são os caras que vão gerar o nosso checkout, baseado na forma de pagamento. E eu vou ter o meu product, que vai ser exatamente a minha classe de checkout, que vai ter as variações de acordo com a forma de pagamento. Então, essa que é a ideia inicial que a gente vai fazer. Beleza? Então, no próximo vídeo nós vamos ver como é que funciona essa dinâmica.

---

← [Builder](../m02-padroes-criacionais/f414-m02-a08-builder.md) · [Builder sem director na prática](../m02-padroes-criacionais/f414-m02-a10-builder-sem-director-na-pratica.md) →
