---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design Patterns na Prática - Gang of Four e Aplicações Reais"
modulo: "Padrões criacionais"
aula: 12
titulo: "Abstract Factory e conceitos"
duracao: "04:07"
status: transcrita
conteudo_id: 15778
video_id: "7cafb335-550e-4645-8f77-99355684fd5b"
temas: []
---

# Abstract Factory e conceitos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design Patterns na Prática - Gang of Four e Aplicações Reais](../f414-design-patterns-na-pratica-gang-of-four-e.md) › [Padrões criacionais](f414-m02-padroes-criacionais.md)

← [Builder com utilização de director](../m02-padroes-criacionais/f414-m02-a11-builder-com-utilizacao-de-director.md) · [Abstract Factory na prática](../m02-padroes-criacionais/f414-m02-a13-abstract-factory-na-pratica.md) →

## Transcrição

**[00:00]** Bom, pessoal, e agora a gente vai falar sobre um padrão que eu não vejo ele ser tão utilizado, mas ele é extremamente útil, principalmente quando a gente está falando em famílias de objetos que fazem sentido estarem trabalhando em conjunto. Então, enquanto a gente fica pensando nas factors, que a ideia é a gente conseguir construir um objeto em específico, o Abstract Factory cria diversos objetos ao mesmo tempo. Mas a ideia não é só ele criar diversos objetos ao mesmo tempo, é ele conseguir criar esses objetos onde, num contexto, esses objetos em conjunto façam sentido.

**[00:46]** Então, o negócio é o seguinte, quando eu preciso criar uma compatibilidade entre objetos relacionados, quando eu preciso manter uma consistência entre famílias de objetos, de produtos, quando eu preciso ter um acoplamento forte entre essa cadeia de objetos, tá? A ideia principal do Abstract Factory é conseguir construir em conjunto todas essas dependências, vamos dizer assim, tá? Então, a ideia funciona da seguinte forma, tá? Eu tenho uma interface abstrata que vai fabricar diversos produtos que tem relação uma com as outras, tá? E o interessante é o que eu vou fazer, eu vou implementar essas fábricas pra criar diversos produtos, e quando eu falo produto é exatamente o resultado final que eu quero de cada tipo de objeto, tá? Eu acho que Abstract Factory, pra entender, fica muito melhor com exemplos, tá? Eu acho que Abstract Factory, para entender, fica muito melhor com exemplos, tá?

**[01:48]** E como ele é um pouquinho chatinho, eu vou fazer questão de a gente digitar um pouquinho junto esse camarada, tá? Mas, de forma geral, olha só algumas famílias de objetos para você entender e fazer um pouco mais de sentido para você. Vamos dar uma olhada aqui nesses exemplos de uso. Então vamos lá. Imagina que eu tenho um sistema de entrega. Então eu tenho um SEDEX e eu tenho o PAC, que é aquela encomenda normal dos correios. Então vamos imaginar que o objeto que faz o cálculo de rastreio de SEDEX é diferente do que faz do PAC. O prazo de entrega, de como ele é calculado, do SEDEX, é diferente do PAC. E o preço também muda de acordo com as características dos produtos.

**[02:36]** Então, se você perceber, o SEDEX faz parte de uma família de objetos relacionados. Porque para que eu consiga fazer um envio, eu preciso ter o sistema de rastreamento, o sistema que gera o preço e o sistema que gera o prazo. A mesma coisa com o PAC. Mesmo esquema de vendas, né? Eu tenho uma família para vendas nacionais, então eu tenho uma nota, como eu vou emitir a nota fiscal, como que eu vou fazer o boleto, como que eu vou entregar. Internacional, eu já não tenho nota, eu tenho invoice. O boleto é substituído por um wire transfer. O processo de entrega é o processo de shipment. E aqui, um sistema de reservas. Por exemplo, eu tenho uma reserva de um pacote família para viagens nacionais, onde eu tenho um voo doméstico, um hotel no Brasil, e um transfer de hotel para eu estar ainda nacional.

**[03:25]** E eu tenho um pacote internacional, onde eu tenho o voo internacional, mas o hotel que fica no exterior e eu tenho um seguro viagem, por exemplo. Então, se você perceber aqui nesses casos, você vai entender que eu tenho agrupamentos. E somente para ficar melhor, tá pessoal vamos esconder esse seguro de viagem, vamos colocar um transfer internacional, porque o seguro viagem seria mais uma categoria aí de objetos aí nesse caso, tá então essa é a ideia do abstract factor, eu acho que com os exemplos isso aí ficou mais claro, mas eu quero mostrar como é que a gente vai implementar isso aí, fechou? Então vamos nessa

---

← [Builder com utilização de director](../m02-padroes-criacionais/f414-m02-a11-builder-com-utilizacao-de-director.md) · [Abstract Factory na prática](../m02-padroes-criacionais/f414-m02-a13-abstract-factory-na-pratica.md) →
