---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "ISP"
aula: 2
titulo: "Violando o ISP"
duracao: "06:38"
status: transcrita
conteudo_id: 15650
video_id: "2c4a2498-aa0f-4639-931b-8b4eca958d42"
temas: []
---

# Violando o ISP

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [ISP](f413-m06-isp.md)

← [Introdução ao ISP](../m06-isp/f413-m06-a01-introducao-ao-isp.md) · [Refatorando formas de pagamento](../m06-isp/f413-m06-a03-refatorando-formas-de-pagamento.md) →

## Transcrição

**[00:00]** Bom, pessoal, eu não sei se em algum momento da vida de vocês, vocês já passaram por alguma situação parecida. Você vai num banco, você vai comprar algo em alguma loja e você acaba recebendo uma espécie de proposta indecente. Vamos lá. Imagina que eu tô indo numa loja de eletrônicos. E daí chega nessa loja, eu gostei de uma televisão e eu quero comprar essa televisão. Mas o valor daquela televisão que eles estão oferecendo, ele, à vista, dá muito mais desconto. Porém, eu não tenho dinheiro o suficiente para pagar aquela televisão à vista. Então eu vou negociar com o vendedor e daí de repente o vendedor me fala, olha, eu consigo fazer você parcelar com esse valor à vista, mas, tá?

**[00:53]** Para você levar essa televisão, você tem que comprar uma garantia estendida de 5 anos e vai ser ótimo para você, porque se você tiver problema, você pode trazer a televisão aqui, que a gente troca para você sem você depender do fabricante. E muita gente no meio dessa história acaba tendo que levar a garantia estendida. Mas se você perceber, você não precisa da garantia estendida. O que eu preciso é poder comprar a televisão, mas na hora de comprar a televisão, né? Comprar a garantia estendida vem junto comigo. Então, vamos imaginar que eu tenho um método chamado comprar televisão e eu tenho um outro método chamado comprar garantia estendida. E na hora que eu vou fazer o pagamento, eu sou obrigado a comprar garantia estendida.

**[01:50]** Tá tudo bem, porque foi o combinado. Então eu realmente, nessa situação, pra eu ter o valor à vista, eu tenho que comprar garantia estendida. E vou lá, compro e acabou. Agora, vamos imaginar que o Pedrinho, ele vai também lá nessa loja e ele fala, eu quero comprar essa televisão à vista. Daí o vendedor fala, ok, não tem problema nenhum. E daí, na hora que eu vou fazer o pagamento, aparece ali pra mim que eu tenho obrigação de comprar a garantia estendida. E daí eu falo, eu não quero garantia estendida. E daí eu falo, eu não quero garantia estendida. Aí o vendedor fala o seguinte para mim, Wesley, Pedrinho, nesse caso, para comprar a TV você precisa ter a garantia estendida.

**[02:36]** E daí eu falo, eu vou pagar à vista. Ele fala, mesmo assim você tem que comprar. E daí eu falo, ok, eu não vou comprar, porque não faz sentido nenhum. Qual é o problema aí nesse caso? O problema é que as condições aí fazem com que eu sempre tenha que comprar a garantia estendida. Na primeira situação, apesar de eu achar que isso vai ferir a lei do consumidor, faz sentido pelo fato de que eu estou comprando a TV parcelada. Mas na segunda opção isso não faz sentido porque eu estou comprando a vista e eles vão deixar de ganhar porque eu preciso comprar a garantia estendida. Então se você perceber, na segunda condição eu deveria ter a opção apenas de pagar, mas eu estou sendo obrigado a implementar algo que eu não vou utilizar.

**[03:30]** Aí, o vendedor fala, ok, eu vou pagar a televisão à vista, na hora que aparecer para você comprar a garantia estendida, a gente vê o que a gente faz, mas mesmo assim, essa parte da garantia estendida, de alguma forma, vai aparecer no meu contrato, nem que coloque zero, mas ela vai aparecer ainda no meu contrato. O interface segregation, ele mostra exatamente isso. Ele fala que a gente não deve implementar algo que a gente não precisa. E isso é óbvio até mesmo no caso da gente comprar a televisão. Então, o que eu quero mostrar aqui para vocês nesse caso? Um exemplo claro de violação do interface segregation. Então, vamos lá. Eu tenho uma interface aqui chamada de interface payment service, onde eu tenho três métodos.

**[04:21]** Process credit card payment, validate credit card, e eu tenho o process loan, que é para Card Payment, Validate Credit Card e eu tenho Process Loan, que é para eu processar um empréstimo, caso eu queira fazer um empréstimo. Então, nesse meu caso aqui, eu tenho o Credit Card Service, que ele vai implementar o Payment Service. E lembre-se sempre, toda vez que você vê a palavra aqui, Implements ou Extends, o que eu estou dizendo é que o meu credit card, ele é um payment service. Então, implements ou extends, você coloca a letrinha E no lugar. Então, você está falando que isso aqui é um tipo de pagamento. E aí, nesse momento, eu preciso processar o meu pagamento do cartão de crédito, eu preciso validar o meu cartão de crédito e eu preciso processar o meu empréstimo.

**[05:07]** Mas espera um pouquinho, o meu cartão de crédito não tem nem a opção para eu fazer empréstimo. Para fazer empréstimo é um processo completamente diferente. Mas como o cartão de crédito service está implementando o payment service, o que acontece? Ele está sendo obrigado a ter o processamento do empréstimo. E daí, na hora que eu executar esse método, vai aparecer esse método não é suportado. Então, isso é uma violação clara do Interface Segregation, porque eu não deveria, como cartão de crédito, ser obrigado a implementar o Process Loan. A mesma coisa aqui do Loan Service. Se você olhar, o Loan Service ele implementa também o Payment Service. Então eu estou falando que o Loan Service é um método de pagamento.

**[05:54]** Porém, processar o cartão de crédito e validar o cartão de crédito não deveriam existir aí porque eu preciso apenas processar um empréstimo aqui nesse caso. Então perceba que interessante, galera, o seguinte, o long service não precisa de dois métodos e o credit card service não precisa de um método, porque todo mundo aqui nesse caso ainda está implementando o payment service. Então isso aqui é uma violação. Ambas as classes estão tendo que implementar métodos que elas não precisam, beleza? No próximo vídeo, eu vou mostrar para vocês, entre aspas, a solução de como que isso aí é resolvido. Vamos nessa.

---

← [Introdução ao ISP](../m06-isp/f413-m06-a01-introducao-ao-isp.md) · [Refatorando formas de pagamento](../m06-isp/f413-m06-a03-refatorando-formas-de-pagamento.md) →
