---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "LSP"
aula: 4
titulo: "Processador de pagamento"
duracao: "06:31"
status: transcrita
conteudo_id: 15433
video_id: "ad4db219-b1d9-4ba3-9f00-1405a2d4bc69"
temas: []
---

# Processador de pagamento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [LSP](f413-m05-lsp.md)

← [Dados financeiros de um usuário](../m05-lsp/f413-m05-a03-dados-financeiros-de-um-usuario.md) · [Sistema de Log](../m05-lsp/f413-m05-a05-sistema-de-log.md) →

## Transcrição

**[00:00]** Bom, pessoal, vamos dar mais um exemplo para cada vez ficar mais claro quando esse princípio é quebrado. Então, vamos imaginar que eu tenho uma classe de processamento de pagamento. Então, basicamente, você passa o valor do pagamento e existe uma restrição para a gente fazer o processamento do pagamento. Que o valor que a gente está passando não pode ser menor ou igual a zero. Se for menor ou igual a zero, o valor do pagamento aqui tem que ser positivo e acabou. Beleza? Caso contrário, o pagamento aqui aconteceu. Maravilha? Agora que eu tenho o meu processador de pagamento, uma função aqui, uma classe que faz processamento de pagamento, vamos imaginar agora que eu vou estender esse Payment Processor numa outra classe que é de pagamento com cartão de crédito.

**[00:58]** Então agora eu tenho aqui o pagamento por cartão de crédito estendendo o payment processor então o que vai acontecer? eu vou aqui process payment e aqui eu fiz um outro if se o amount for maior aqui que 10 mil, por exemplo, eu vou retornar um erro falando que o limite de pagamento no cartão foi excedido se você perceber, eu adicionei mais uma restrição. E isso aqui está fazendo eu quebrar o princípio da substituição de Liskov. Por quê? Porque o que acontece é o seguinte, eu tenho essa minha função que ela vai utilizar, fazer o pagamento.

**[01:44]** Então eu tenho aqui, handle payment. E eu vou passar um process fazer o pagamento. Tá? Então eu tenho aqui handlePayment. E eu vou passar um processador de pagamento e o valor. E aí ele vai dar um console.log e vai dar aqui, ó, processar pagamento. O que que vai acontecer aqui? Se eu tenho o meu processador de pagamento padrão, né, que tem essa restrição de menor ou igual a zero, o que que vai acontecer? Ele vai botar e vai funcionar. O pagamento de 20 mil aqui foi processado. Quando eu coloco o meu cartão para processar 20 mil, eu tenho um erro que eu não esperava, que é o limite de pagamento no cartão excedido. O meu random payment, ele sempre vai esperar, nesse caso, que um pagamento seja processado independente do valor, desde que o valor seja positivo.

**[02:33]** Porque o meu random payment está preocupado aqui com essa classe. Ele vai tratar erros, restrições, baseados nessa classe. Se eu passar o cartão de crédito no lugar, essa minha função random payment, ela não está preparada para essa exceção. E aí vai quebrar o comportamento desse meu random payment. Então, o que seria o ideal aqui no meu processador de pagamento? Eu realizar o meu pagamento sem nenhuma outra restrição. E coloco o pagamento para ser realizado e acabou.

**[03:19]** Coloquei restrição, vai quebrar o comportamento da minha classe principal, né? Ou seja, vai fazer com que esse meu random payment, ele caia numa situação onde ele fala, do que que tá vindo esse erro de cartão excedido? Eu nunca nem ouvi falar que esse tipo de exception existia. Vou imaginar que essa meu random payment, ele tem algumas constantes aqui, né? de, sabe aquelas constantes que você coloca maiúscula tipo, é, error menor que zero sabe, que você coloca error error message então, a mesma coisa é o que acontece aqui, essa classe, ela só está, essa função ou classe, tanto faz ela só está preparada pra ou classe, tanto faz, ela só está preparada para lidar com esse tipo de exception.

**[04:10]** E nesse caso, né, mais especificamente, ela está preparada para sempre conseguir fazer o pagamento, inclusive. Tá? Ela está preparada para conseguir fazer o pagamento, inclusive. Agora, se o pagamento não deu certo ou não foi aprovado, não tem problema. Eu posso até dar um return aqui falando que o pagamento não foi aprovado ou qualquer coisa desse tipo. Desde que não faça com que esse cara que quebre. Então, a grande questão é aqui. Se você perceber especificamente nessas duas classes, esse Process Payment ele só fez uma coisa, adicionou uma nova restrição e aí executou o processo de fazer o pagamento. Então ele adicionou uma restrição e depois reexecutou esse Process Payment do pai. Então, colocou uma restrição a mais. Esse cara não tinha a mínima ideia que pode existir essa restrição, porque ele só tá preocupado com o pai, então a gente quebrou o comportamento e a gente tá quebrando o...

**[05:15]** o LSP. Quando que esse camarada não quebraria o pagamento? Quando, por exemplo, se eu fizesse algo do tipo, eu desse um return, eu assim, ó, pagamento processado via cartão de crédito. Pronto. Aqui eu não estou quebrando o comportamento. Eu tenho que o pagamento foi processado. A única coisa é que mudou o formato. Logo, em tese aqui, que a gente está trabalhando tudo com string, mas em tese aqui, que a gente está trabalhando tudo com string, mas em tese aqui o pagamento ele foi processado, logo eu não tenho o problema aqui de fazer com que esse handle payment quebre porque mesmo eu passando o credit card ele vai conseguir processar o pagamento e vai falar apenas que veio de um cartão de crédito, caso contrário eu não tenho nenhum problema, agora quando eu adiciono restrição é impossível esse camarada aqui saber que existe esse tipo de restrição porque ele só tá olhando pra minha classe pai e uma vez que isso acontece ele pode ter um comportamento inesperado, então mais um exemplo aqui do LSP sendo quebrado pra você ver, fechou?

**[06:29]** então vamos nessa, vamos seguir

---

← [Dados financeiros de um usuário](../m05-lsp/f413-m05-a03-dados-financeiros-de-um-usuario.md) · [Sistema de Log](../m05-lsp/f413-m05-a05-sistema-de-log.md) →
