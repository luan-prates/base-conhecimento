---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "ISP"
aula: 4
titulo: "Implementação e design de interfaces"
duracao: "07:24"
status: transcrita
conteudo_id: 15652
video_id: "09b707bf-8495-4c7a-a830-1ab4d937c0e5"
temas: []
---

# Implementação e design de interfaces

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [ISP](f413-m06-isp.md)

← [Refatorando formas de pagamento](../m06-isp/f413-m06-a03-refatorando-formas-de-pagamento.md) · [Segregação da segregação](../m06-isp/f413-m06-a05-segregacao-da-segregacao.md) →

## Transcrição

**[00:00]** Bom, pessoal, seguinte, agora vamos para essa segunda parte de entender componentização baseados em segregação de interfaces, que nesse caso vão segregar componentes, tá? Então, o que eu quero que você olhe agora aqui nessa imagem, tá? Essa imagem, ela tem algumas coisas interessantes. Se você olhar aqui, eu tenho um checkout service. E esse checkout service, se você olhar, ele tem interfaces que ele criou para que outros serviços e sistemas possam participar dessa orquestração. Ou seja, o meu checkout service, ele precisa verificar o estoque, o meu checkout service, ele precisa fazer o cálculo ali do shipping, e ele precisa fazer o pagamento.

**[00:54]** Então, se você perceber aqui, o checkout service, tendo essa interface aqui, a gente diz o seguinte, que o checkout service, né, com essa setinha aqui preta, ele é, né, ele tem essa interface. O estoque aqui, com a setinha em branco, né, essa ordem da setinha, ele diz que ele implementa essa interface. Então, sempre quando você olhar aqui, shipping implementa essa interface, payment implementa essa interface, e o dono dessa interface, pode ver, está verdinho aqui também, é o checkout, ou seja, ele criou essa interface e definiu o padrão. Quem quiser trabalhar junto comigo, tem que falar a minha língua, e a minha língua é essa minha interface.

**[01:45]** Então, aqui eu tenho os métodos obrigatórios, certo? Se está disponível e contar o estoque por itens, né? Aqui tem para pegar o endereço, calcular a taxa, calcular o peso, e aqui tem para a gente processar o pagamento. Então, esses métodos aqui para a gente são obrigatórios. O que acontece aqui, pessoal? Tem alguma coisa de errado aqui, se você perceber? Na realidade, não tem. Isso aqui, inclusive, que vocês estão vendo, é uma forma da implementação do último padrão do SOLID, que é o Dependency Inversion Principle. A gente vai falar isso daqui a pouco. Mas, se você olhar aqui, eu, aparentemente, está tudo certo.

**[02:33]** E eu acho que 98% das pessoas fazem algo parecido com isso. E não está errado, eu trabalho muito dessa forma, é uma forma que eu estou respeitando modularizações, tá? Então, é uma forma recomendada, inclusive, de se trabalhar. Agora, uma coisa que a gente tem que pensar aqui nesse caso é o seguinte, tá? Quem criou essa interface aqui? Foi o Checkout seguinte, tá? Quem criou esse... essa interface aqui? Foi o Checkout Service, né? Então, o Checkout Service nesse momento ele tá olhando apenas para os interesses dele, tá? O Checkout Service tá olhando aqui apenas para os interesses dele. Quem tá mandando o que o estoque, o shipping e o payment tem que fazer é o checkout service, apenas com o interesse deles.

**[03:32]** Agora, eu não sei se você consegue entender uma coisa. Para o checkout service, tanto faz se é cartão de crédito ou se é empréstimo. O importante é que tenha um método de Process Payment, ok? Agora, para essa classe Payment aqui, você concorda comigo que ela precisa de muito mais coisas para fazer o pagamento, né? Então, provavelmente, esse Payment, caso eu queira utilizar, sei lá, o Pagar.me, caso eu queira utilizar, sei lá, o Pagar.me, caso eu queira utilizar o Paypal, caso eu queira utilizar o Mercado Pago, caso eu queira trabalhar com empréstimo, esse meu serviço aqui de payment, ele precisa muito mais do que o Process Payment.

**[04:20]** Ele precisa também de, no final das contas, interfaces que garantam a padronização desse payment para todos os processadores, as formas de pagamento. O checkout service só está pensando nele nesse momento, mas o payment service é muito mais abrangente para que ele precise ter apenas o process payment. E é aí que a gente começa abrangente para que ele precise ter apenas o Process Payment. E é aí que a gente começa a entrar em ligeiros conflitos. Por que eu digo ligeiros conflitos? Porque é o seguinte, uma vez que o Checkout Service está ditando como o problema que eu acabo tendo aqui é que a responsabilidade do checkout service é apenas processar o pagamento.

**[05:15]** Essa é a responsabilidade desse nesse momento. Vamos dizer, seria o único motivo que a gente teria para fazer a mudança do payment. Vamos pensar no nosso primeiro exemplo do Solid, que é o Single Responsibility. Já o payment aqui, ele tem outras responsabilidades também. Então, ele, apesar de estar fortemente ligado a essa interface aqui, ele tem outras responsabilidades que não podem também ser misturadas apenas com essa interface. Então, nesse caso, seria muito mais interessante eu ter um sistema que ainda modularizasse ainda mais esses serviços para que eles tivessem um controle sobre si mesmos e não dependessem diretamente da interface do checkout service. Então, eu acho que a grande sacada pra gente aqui tá essa. A razão de mudança de um payment service é diferente tá, para a mudança de um checkout service. Payment Service é diferente para a mudança de um Checkout Service.

**[06:30]** Ok? Payment Service tem mais responsabilidade para pagamentos do que o Checkout Service. Então o Checkout Service tem uma razão para mudança, que é a mudança de como o processamento pode ser processado. O Payment tem outras razões para mudanças, caso eu tenha peculiaridades de diferentes formatos de pagamento. E nesse caso, eles têm um conflito, apesar de eles terem uma intersecção, que é o process payment. Então, no próximo vídeo, eu quero te mostrar como que isso poderia ser solucionado, vamos dizer assim, segregando ou, na realidade, ainda adicionando interfaces para facilitar a nossa vida e a nossa modularização. E eu espero com que eu vou mostrar agora aqui para vocês, faça um boom na sua cabeça e vai mudar realmente a forma de como você projeta software.

**[07:22]** Então, vamos olhar aí, pessoal.

---

← [Refatorando formas de pagamento](../m06-isp/f413-m06-a03-refatorando-formas-de-pagamento.md) · [Segregação da segregação](../m06-isp/f413-m06-a05-segregacao-da-segregacao.md) →
