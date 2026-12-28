---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "ISP"
aula: 3
titulo: "Refatorando formas de pagamento"
duracao: "03:08"
status: transcrita
conteudo_id: 15651
video_id: "43ec24fe-b073-4954-b0a2-902bd41c6dba"
temas: []
---

# Refatorando formas de pagamento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [ISP](f413-m06-isp.md)

← [Violando o ISP](../m06-isp/f413-m06-a02-violando-o-isp.md) · [Implementação e design de interfaces](../m06-isp/f413-m06-a04-implementacao-e-design-de-interfaces.md) →

## Transcrição

**[00:00]** Agora, pessoal, vamos para o nosso exemplo sem a violação do interface segregation. Agora, a coisa fica muito mais simples de se entender. Se você perceber, eu segreguei a interface payment processor que a gente tinha aqui no exemplo anterior, payment processor não, payment service, e eu mudei o nome dessa interface agora para credit card payment processor, tá? Ou poderia ser credit card payment service, qualquer coisa desse tipo. Agora, o grande ponto aqui dentro é que se você perceber, essa interface agora, ela implementa apenas dois métodos, tá? O primeiro método é o process credit card Payment e o segundo é Validate Credit Card. Já eu tenho uma outra interface chamada Loan Processor, tá? Que ele vai fazer apenas o processamento do meu empréstimo. Então, agora na hora de eu utilizar o meu Credit Card Service, você vai perceber que eu estou implementando o Credit Card Payment Processor, beleza? E agora que eu estou implementando o Credit Card Payment Processor, beleza?

**[01:06]** E agora que eu tenho essa implementação, eu sou obrigado a implementar apenas o quê no final das contas? Esses dois métodos. Eu não sou mais obrigado a processar o Process Loan. Mas da mesma forma que isso está valendoendo pro cartão de crédito, vale também pro loan, por quê? Porque aqui nesse caso, o que que acontece? O meu loan service, ele tá implementando apenas aqui o meu loan processor e eu tenho apenas o método process loan, então o que tá acontecendo agora é que a minha interface anterior né, que é o Payment Service, ela foi segregada, ou seja, ela foi dividida em duas interfaces, de uma pra duas. E essa segregação me ajudou a fazer com que o meu cartão de crédito, o serviço do meu cartão de crédito, e o serviço do meu Loan Service, não implementasse mais métodos que nós não precisaríamos.

**[02:06]** Então, esse, assim, na minha opinião, é um exemplo muito claro e transparente de como você faz a segregação de interface. Eu nem vou, na realidade, codar aqui pra vocês, porque esse exemplo, ele mostra muito essa característica. Agora, a gente tem a seguinte situação. Nós temos mais uma forma de desenhar o nosso sistema onde a segregação vai acontecer através de formas de componente para que a gente consiga deixar o nosso código ainda mais extensível, ainda mais modular. Então, eu vou trazer no próximo vídeo esse exemplo. E esse exemplo é exatamente aquela parte que eu te falei que durante a aula do Uncle Bob, ele acabou colocando e isso aí acabou abrindo bastante a minha mente, ainda mais em relação a esse padrão.

**[03:06]** Então, vamos nessa.

---

← [Violando o ISP](../m06-isp/f413-m06-a02-violando-o-isp.md) · [Implementação e design de interfaces](../m06-isp/f413-m06-a04-implementacao-e-design-de-interfaces.md) →
