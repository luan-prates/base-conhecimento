---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "ISP"
aula: 5
titulo: "Segregação da segregação"
duracao: "10:11"
status: transcrita
conteudo_id: 15653
video_id: "b051533b-ec10-45a0-bd12-926be3da316f"
temas: []
---

# Segregação da segregação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [ISP](f413-m06-isp.md)

← [Implementação e design de interfaces](../m06-isp/f413-m06-a04-implementacao-e-design-de-interfaces.md) · [Introdução e consequências](../m07-dip/f413-m07-a01-introducao-e-consequencias.md) →

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior eu mostrei esse formato aqui de trabalho, que tá super ok tá, de forma geral, mas como eu disse, eu quero trazer uma forma que isso aqui fique ainda melhor, mais modular e que não dê um trabalho tão forte pra mim, e como que a gente pode fazer isso, é o seguinte a gente vai falar da segregação da segregação. Então, o que acontece? Somente para resumir. Limitação realizada pelo checkout. O serviço checkout, ele definiu uma interface pensando apenas em suas próprias necessidades imediatas, sem considerar as complexidades mais amplas do serviço de pagamento. O que o payment deve implementar?

**[00:46]** Será que uma única interface definida pela perspectiva do Checkout é o suficiente para representar todos os requisitos e responsabilidades de um serviço de pagamento complexo? Provavelmente não. Como eu disse, eu preciso muito mais do que o Process Payment para eu implementar um método de pagamento. Então, quando a gente fala da segregação da segregação, eu estou querendo dizer que eu posso separar as minhas interfaces ainda mais. E nesse caso, é uma segregação invertida. Como assim? Olha só que interessante aqui. A segregação da segregação de componentes, eu quero dizer o seguinte olha só que interessante quando a gente acaba olhando aqui eu tenho duas formas de pagamento eu tenho pagarme e eu tenho o meu mercado pago e o que acontece aqui para que eu possa trabalhar tanto com o Pagar.me quanto com o Mercado Pago, eu sou obrigado nesse momento a implementar uma interface aqui. Aqui, ó. Agora, se você olhar essa interface, ela é rosinha.

**[02:05]** Por quê? Porque ela está sendo definida para as formas de pagamento. Ou seja, ela está sendo definida para o escopo dos processos de pagamento. Da mesma forma que aqui no checkout service, eu criei essa interface interface no final das contas, eu disponibilizei essa interface para que a minha área de pagamentos possa no final das contas implementar e falar com esse universo do Checkout Service. Então se você perceber agora, existem duas interfaces na jogada. Uma está no universo do Checkout, a outra está no universo do checkout, a outra está no universo do pagamento. Elas têm um ponto em comum, o process payment aqui pra gente. Então, se você olhar aqui, no mercado pago e no pagarme, eu tenho um método check tax e isAvailable, e eu tenho o process payment.

**[03:04]** No checkout, eu tenho apenas o process payment. Então, o que eu estou dizendo aqui nesse momento? Que essa minha interface rosinha, da área de pagamentos, vai implementar a interface do checkout service. O que isso quer dizer? Que agora, essa interface aqui, ela depende e está grudada, acoplada à do meu checkout service. Ou seja, ela vai ser obrigada a implementar o process payment. Então a relação agora do pagarme com o mercado pago não está mais diretamente ligada ao checkout. Ela está ligada diretamente a uma abstração, que é essa interface aqui definida para a área de pagamentos.

**[03:56]** E o mercado pago, tanto o mercado pago quanto o pagarme, eles não são obrigados necessariamente a entenderem ou saber da existência do checkout service. O que eles são obrigados a fazer é implementar essa interface. E somente essa interface aqui sabe que ela possui uma dependência forte com um outro universo que é o checkout service. Então, aqui é a forma de como você consegue modularizar. Porque agora, toda forma de pagamento que eu tiver, o que vai acontecer no final das contas? Eu vou plugar ele nessa interface. Ok? E todo Checkout Service que eu for criar, eu posso ter diversos Checkout Services.

**[04:44]** Eu posso ter um Checkout para clientes e pessoa física.. Eu posso ter um checkout para clientes e pessoa física. Eu posso ter um checkout para clientes e pessoa jurídica. Não interessa. Tudo que for checkout service é obrigado a utilizar essa interface verde. Legal? Agora, tudo que é pagamento é obrigado a usar essa interface rosa. E a interface rosa depende diretamente do Checkout Service. Com isso, eu tenho muito mais liberdade de fazer com que essas classes aqui consigam atender essa classe de alto nível, sem fazer com que essas classes saibam da existência do Checkout Service. A única existência que elas sabem é essa interface aqui para que elas consigam responder.

**[05:32]** Então, se um dia eu quiser fazer alterações na forma de como o Pagar.me e o Mercado Pago funcionam em relação à disponibilização de novos métodos específicos para pagamento, eu adiciono novos métodos aqui em preto, por exemplo, na interface rosa. E aí não tem problema algum. Eu simplesmente implemento e eu não tenho nenhum impacto aqui no meu checkout service. Se você olhar, galera, pode parecer uma mudança sutil, mas isso é uma mudança muito grande, porque agora eu tenho muito mais liberdade para trabalhar de uma forma mais modular. E o importante aqui nesse nosso caso é você entender que eu poderia fazer o pagar-me e o mercado pago e implementasse essa interface rosa, e o pagar-me e o mercado pago também implementasse a interface verde do checkout.

**[06:32]** Mas o que isso faria? Faria com que, novamente, o tanto pagar-me quanto o mercado pago tivessem uma dependência direta com o meu checkout. E é exatamente isso que eu não quero. Eu quero que o meu pagar-meme, o Mercado Pago, tenha uma dependência apenas no escopo dele. E é por isso que a interface da interface acaba sendo implementada aqui. Então, eu segreguei ainda mais a forma da implementação dos meus pagamentos para evitar um acoplamento ainda mais forte com o checkout service. Então, isso aqui, galera, muda a forma de como que você vai conseguir trabalhar e enxergar o design do seu software.

**[07:21]** Então, eu acho que é uma modularização bem bacana pra se trabalhar. Como que isso vai ficar implementado no meio dessa história? Então, funciona o seguinte, eu tenho, né, uma interface de checkout básica, ou seja, a gente define uma interface base com apenas o método process payment, mantendo a responsabilidade minimalista e quem está fazendo essa interface é o Process Payment, ou seja, é a interface do Checkout. Então, essa interface aqui, é a interface verdinha. Agora, a interface de pagamento estendida, o que ela faz aqui nesse nosso caso? Ela tem a interface de payment interface, que é a interface rosinha aqui pra gente, e ela estende do meu checkout interface, que é essa interface verdinha aqui. E agora eu tenho aqui o check tax e o is available.

**[08:24]** Agora, o ponto importante aqui é que uma vez que essa interface estendeu da checkout interface, a gente sabe que ela também precisa implementar o process payment. E agora, as coisas acabam ficando muito mais simples, porque simplesmente toda vez que eu vou fazer um mercado pago ou pagar-meme fazer uma implementação, vai acontecer algo bem interessante, que o checkout service vai poder utilizar o Pagar.me e o mercado pago diretamente, mas ao mesmo tempo, o mercado pago e o Pagar.me não conhecem o Checkout Service. Eles só conhecem a interface de Payment.

**[09:10]** E isso agora me dá uma liberdade muito maior. Fechou? Então, essa é a ideia de como que você pode modularizar ainda mais sua aplicação colocando mais uma interface no jogo. Eu acho que a ideia nesse caso é aquele famoso dividir para poder multiplicar. Então, eu fiz essa divisão clara do Process Payment para poder dar mais opções para o meu Payment Interface. Essa que é a grande... Eu acho que é o grande ponto aqui de como a gente consegue trabalhar. Beleza? Então, pense bem nisso, né? Não sei se isso precisa ser aplicado para todos os casos, mas eventualmente, se você precisar, né, de uma modularização ainda maior, seria importante você utilizar essa forma de trabalho.

**[10:02]** Fechou? Então, um grande abraço e espero que você tenha curtido aí a nossa... o princípio da segregação de interfaces.

---

← [Implementação e design de interfaces](../m06-isp/f413-m06-a04-implementacao-e-design-de-interfaces.md) · [Introdução e consequências](../m07-dip/f413-m07-a01-introducao-e-consequencias.md) →
