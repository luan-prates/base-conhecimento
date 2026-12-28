---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 1
titulo: "Entendendo o projeto prático"
duracao: "08:11"
status: transcrita
conteudo_id: 14885
video_id: "d932594c-80fe-433e-9cda-e00464fc4af7"
temas: []
---

# Entendendo o projeto prático

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Resumo do capítulo](../m02-introducao/f410-m02-a11-resumo-do-capitulo.md) · [Configurando ambiente](../m03-implementando-o-sistema-de-reserva/f410-m03-a02-configurando-ambiente.md) →

## Transcrição

**[00:00]** Bom, pessoal, chegou a hora da gente colocar a mão na massa, ir para a prática e começar a trabalhar aí com o Test Driven Development, tá? E para isso, eu quero alinhar um pouco as expectativas com você em relação a esse projeto, para você entender o processo de desenvolvimento aqui dele e qual que é o escopo que a gente está setando exatamente para que nós possamos entender qual é a dor, qual o problema que esse nosso projeto resolve. Então, a nossa ideia não é criar um projeto grande, mas um projeto que tenha regras de negócio o suficiente para que a gente consiga aplicar a TDD e simular mais ali no dia a dia, tá?

**[00:46]** Um outro ponto importante que eu já quero trazer aqui para vocês é o seguinte, a gente vai separar esse projeto em algumas partes. A gente vai começar esse projeto pelo miolo, ou seja, o domínio, tá? As principais entidades e objetos de valor, tá? Para que nós façamos com que essas regras de negócio sejam implementadas. E depois a gente vai para uma camada superior de aplicação, que é no momento onde a gente vai falar com o banco de dados, a gente vai trabalhar com algumas outras técnicas para a gente conseguir testar o software de uma melhor forma, tá? Então, de forma geral aqui, o que nós vamos fazer basicamente nessa primeira etapa é criar o domínio e trabalhar necessariamente com testes de unidade ou testes unitários, como eu falei.

**[01:37]** Mas, em diversos momentos, você vai perceber que eu não vou testar apenas uma classe. Eu vou testar a uma classe, tá? Eu vou testar a combinação de uma classe com a outra, tá? E é exatamente nesses momentos onde existem algumas controvérsias, se isso é realmente um teste de unidade ou se ele já acaba virando um teste de integração. Mas nesses momentos eu vou comentar com vocês e vou trazendo aí a minha opinião. De uma forma ou de outra, independente de como você categorize isso, é importante você entender que trabalhar com esses tipos de teste que não tenham dependências fortes externas faz com que eles rodem rapidamente e que a gente consiga garantir ali mais coesão da nossa aplicação como um todo.

**[02:27]** Fechou? E para isso, tá? Eu quero trazer aqui qual é o projeto que nós vamos ali desenvolver, tá? O projeto que a gente vai criar, ele é bem simples, tá? Ele é um exemplo ultra super simplificado de um sistema de reserva de propriedades inspirado ali no Airbnb, tá? O nosso objetivo principal é fazer o seguinte, reservar propriedades, pode ser um apartamento, pode ser casa, não interessa, para um período específico. E a gente também pode cancelar essas reservas baseadas em políticas de reembolso. E por que a gente escolheu um exemplo parecido como esse? Um projeto como esse? Porque ele possui diversas regrinhas e essas regras normalmente são regras que a gente encontra em qualquer sistema por aí.

**[03:15]** Então ele não é um simples crude. Eu não queria testar ali para vocês um insert no banco, mas eu queria ter um espectro aqui com vocês para que a gente realmente trabalhe ali com testes e regras de negócio e tudo mais. Então, eu estou trazendo aqui as principais funcionalidades, regras que a gente vai usar durante essa aplicação, beleza? Então, é o seguinte, a primeira coisa que a gente vai poder fazer é fazer uma reserva. Então, um usuário vai poder reservar uma propriedade para um período específico, desde que a propriedade esteja disponível para o período solicitado e que o número de hóspedes não exceda a capacidade máxima da propriedade. Então, quando a gente começa a pensar dessa forma, a gente já começa a entender que existem entidades, ou seja, algo no nosso sistema que seja único, né?

**[04:13]** E que possa ter diferentes comportamentos. Por exemplo, um usuário, né? Então, olha só que interessante, né? Um substantivo aqui. Um usuário pode reservar uma propriedade. Então, só de você perceber aqui, eu tenho um usuário, eu tenho um processo de reserva, eu tenho aqui uma propriedade, eu tenho verificações de período, de período, eu tenho cálculos aqui de preço, e tudo mais. Além disso, você vai perceber que a gente pode dar alguns descontos aqui quando a gente aplica, por exemplo, para uma reserva de sete ou mais noites. Legal? E também, quando uma reserva é confirmada, ou seja, quando a gente faz a determinada reserva, a propriedade vai ficar indisponível para a reserva no período.

**[05:03]** Parece óbvio, mas estamos aqui tentando trazer uma especificação que não é nem tão completa, se você perceber, mas dá para a gente entender o que o sistema faz. Legal? Um outro ponto aqui importante é a área de cancelamento. Então, como que eu cancelo uma reserva? Os usuários podem cancelar suas reservas seguindo as seguintes políticas. Mais de sete dias antes do check-in, a gente vai reembolsar o cliente de forma total. Se a reserva for cancelada entre um a sete dias do check-in, de quando a pessoa entra, a gente vai ter um reembolso parcial de 50% pelo valor pago. E menos de um dia antes, não vai ter reembolso. Basicamente, os cancelamentos, eles vão mudar um status ali da reserva, né, pra cancelado, e vai liberar a propriedade pra um...

**[05:57]** de reserva pra esse mesmo período, tá? E um outro ponto importante, obviamente, né, a gente não vai poder reservar algo que já esteja reservado, mas a gente pode fazer uma reserva de uma propriedade que teve uma reserva cancelada. Então, isso aí é um ponto importante. Obviamente, a gente tem que verificar a disponibilidade, ou seja, o nosso sistema tem que verificar se a propriedade está disponível no período solicitado para permitir uma reserva. E após o cancelamento de uma reserva, a propriedade volta a ficar disponível naquele período. Legal? Outra coisa interessante aqui é, a gente tem que validar o número de hóspedes. O sistema tem que validar que o número de hóspedes seja maior do que zero e não exceda a capacidade máxima definida por uma propriedade.

**[06:48]** As reservas que não atendem esses critérios, elas são rejeitadas e o sistema informa o usuário com alguma mensagem. Então, se você olhar aqui, galera, é algo bem simples que a gente vai realizar, mas elas têm diversas regrinhas. E, normalmente, essas regrinhas estão a fundação de um sistema, como qualquer outro sistema que você já desenvolveu. A grande sacada é que, uma vez que eu sei o que eu tenho que desenvolver, começa a ficar um pouco mais simples para eu trabalhar com TDD, para eu trabalhar com Test Driven Development, porque eu sei o que eu tenho que desenvolver. As coisas já estão um pouco mais claras pra mim. Então, eu consigo pensar, criar meu teste, antes de eu sair implementando, porque as coisas têm um nível de clareza, apesar de não ser algo tão específico. Obviamente, se a gente está falando em sistemas grandes, tem milha de clareza apesar de não ser algo assim tão específico, obviamente se a gente está falando em sistemas grandes, tem milhares de nuances, tá? Mas nesse caso aqui, a gente tem dado suficiente, né, pra um projeto didático aqui, a gente brincar e conseguir trabalhar com TDD fechou? Então, próximo vídeo a gente vai começar a fazer o setup do nosso projeto, pra que nós possamos aí desenvolver, criar os nossos testes e tudo mais. Fechou? Um grande abraço e vamos nessa!

---

← [Resumo do capítulo](../m02-introducao/f410-m02-a11-resumo-do-capitulo.md) · [Configurando ambiente](../m03-implementando-o-sistema-de-reserva/f410-m03-a02-configurando-ambiente.md) →
