---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 15
titulo: "Implementando processamento de pagamento"
duracao: "10:40"
status: transcrita
conteudo_id: 9270
video_id: "bf771e45-5842-4c73-b645-bdfedf8a6ebf"
temas: []
---

# Implementando processamento de pagamento

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Criando test para place order não aprovado](../m09-checkout/f323-m09-a14-criando-test-para-place-order-nao-aprovado.md) · [Errata - Implementando processamento de pagamento](../m09-checkout/f323-m09-a16-errata-implementando-processamento-de-pagamento.md) →

## Transcrição

**[00:00]** Bom pessoal, agora chegou a hora de a gente seguir aqui com o nosso jogo, porque a gente tem que fazer o place order e gerar o invoice. Nesse caso o invoice não vai ser gerado ainda, porque o teste que a gente está fazendo não vai ser aprovado, mas eu estou querendo ajustar e deixar as coisas mais próximas um pouco da realidade. Por quê? Porque quando a gente gerar o invoice, no final do dia, o que a gente vai precisar? Do número, do documento, do cara e tudo mais. E o nosso client ADM não tem isso. Então o que eu fiz para a gente ganhar tempo? Lembrando, fiz isso para ganhar tempo, porque tudo que eu fiz, você já sabe fazer de uma forma ou de outra.

**[00:46]** Nesse nosso client ADM, por exemplo, se eu for no repositório e no model dele, você vai ver que eu adicionei alguns outros campos, como documento, street, number, complement, city, state, zip code. Eu adicionei esses campos aqui para ajudar a gente, porque a gente vai precisar desses dados, inclusive, para gerar o nosso invoice. Então esse é o primeiro ponto. Eu fiz essa alteração aqui nesse meu módulo client ADM, somente para dar um ar do nosso invoice e não ficar apenas com dados que não tem muito sentido, faltando dados e coisas dessa forma. Legal? Então esse é o nosso primeiro ponto. O segundo ponto, agora que a gente tem aqui, é o nosso Place Order Use Case, porque qual que é a nossa ideia?

**[01:36]** A gente vai, no final das contas, fazer o pagamento e para isso a gente precisa começar a injetar algumas dependências. Quais são essas dependências? Private Repository, que vai ser o nosso Checkout Gateway, Private Invoice Façade e o Private Payment Façade. E aqui a gente coloca também nessa ordem. Então a gente vai colocar o Repository, que vai ser o Checkout Gateway, Invoice Façade e o Payment Façade aqui. Está faltando uma vírgula aqui, por isso que ele está dando erro.

**[02:22]** E aqui a gente vai fazer esses caras funcionarem. E o porquê que eu estou fazendo isso, galera? Porque agora aqui, o que vai acontecer? Olha, mudou um pouco os dados do meu client, né? Eu posso colocar .street aqui, por exemplo, deixa eu ver como é que está vindo os dados do meu client, olha só, vou pegar como street mesmo. Legal? Então, o que acontece, galera? Uma vez que a gente está aqui, nós vamos precisar executar o pagamento, e para executar o pagamento, nesse caso, vai ser até que fácil. Eu vou dar const payment é igual a await this payment, vamos lá, payment façade ponto process, legal?

**[03:20]** E esse meu process aqui, ele vai receber alguns dados, que é o meu order id, que vai ser o order ponto id, e o amount, que é o order ponto total, aqui para a gente, legal? E aqui é um this ponto payment façade, e esse order id é esse cara aqui mesmo, order id. Por que que ele está dizendo que não é aqui, é um id ponto id, estou de bola, então com isso a gente consegue fazer o pagamento, mas a gente não tem certeza se esse pagamento foi aprovado ou não, tá? Então nesse momento, o que que eu quero fazer? Eu vou fazer uma jogada aqui, porque se for aprovado, a gente tem um invoice, se não, o nosso invoice, ele é nulo aqui nesse nosso caso.

**[04:15]** Então olha só o que eu vou fazer, eu vou fazer o seguinte, vamos lá, const invoice é igual a, e olha só que muito louco, se o payment ponto status for igual, aproved, olha só que muito louco, então a gente vai trabalhar com o operador ternário, eu vou dar um await this ponto invoice façade create, e esse order aqui que ele colocou aqui, a gente vai passar os dados, tá? Então esse que é o grande ponto agora aqui, então eu vou passar aqui o name do cara, é o client ponto name, o document do cara, é o client ponto document, eu vou colocar aqui o street do cara, é o client ponto street, o city, o client ponto city, o state, o country a gente não tem, a gente tem zip code, client ponto zip code, o que mais que a gente tem?

**[05:23]** Tá faltando o number, o client ponto number, o que mais que a gente vai ter que ter? São os nossos itens do produto né, que vai ser products map, onde a gente vai no final das contas, vamos lá, eu acho que a melhor forma de products ponto map, ele recebe aqui o p e aqui ó, eu já vou dar um return desse cara, que é o id dois pontos produto ponto id ponto id, o nome do produto, e aqui a gente tem o price que é o p ponto sales price aqui pra gente, show de bola?

**[06:17]** Depois a gente fecha esse camarada, e depois fecha esse cara, aqui também, caso contrário retorna nulo, agora vamos tentar entender agora aqui galera, só pra gente não se perder, só pra gente não se perder o motivo desses tantos vermelhinhos agora aqui, provavelmente ele tá estranhando os nossos tipos, name string, document string, street string, o complement tá faltando aqui, client ponto complement, tava faltando aqui, então olha só que legal galera, caso seja aprovado o invoice, a gente vai gerar um invoice, senão o nosso invoice ele vai ser nulo, e depois no final das contas o que eu vou fazer?

**[07:16]** Eu vou falar o seguinte, caso o payment ponto status for igual a approved e a order ponto approved aqui pra mim, eu vou deixar a ordem como approved, e agora eu vou simplesmente adicionar o cara no repositório, ou seja, eu vou adicionar a ordem, passando a ordem de serviço aqui pra gente, e uma vez que nós fazemos isso, mudar o status da minha ordem pra approved, agora eu tenho que retornar o meu DTO, e esse DTO aqui tem coisa pra caramba, então vamos lá, o id é a order ponto id ponto id, o invoice id aí vai depender se foi aprovado ou não, então eu vou fazer assim, payment ponto status, caso ele for aproved invoice id ponto id, senão ele retorna nulo, e é só invoice id, o status é igual a order ponto status, o total é igual a order ponto total, e os products aqui, eu vou colocar order ponto products ponto map, onde eu vou receber o produto, e onde eu vou retornar o meu product id, que é o meu ponto id ponto id, e depois disso eu tenho esse cara aqui, ufa galera, a gente fez coisa pra caramba aqui né, vamos dar uma revisada só pra gente

**[09:02]** não se perder, então o lance é o seguinte, até aqui a gente tinha feito, e agora a gente tem que realizar o pagamento, pra eu realizar o pagamento, eu tô chamando esse process, esse process tá lá na outra façade, onde ele pede a ordem id e o amount, agora é o seguinte, quando ele terminar de processar, eu vou ter aprovado ou não, caso a ordem tenha sido aprovada, o que eu vou fazer, eu vou criar uma invoice, uma nota fiscal, caso não, é nulo, e aqui eu faço o seguinte, se o status for aprovado, e a ordem estiver ali como aprovada pra gente, o que que a gente vai fazer, simplesmente eu vou adicionar a ordem no repositório, pra gravar essa informação aqui pra mim, no meu checkout, sabendo que eu tenho uma nova ordem, e daí eu retorno de acordo com o nosso DTO, legal, provavelmente quando a gente chegar aqui nos testes, vamos dar uma olhada aqui, pra ver se não tem nada errado, aqui tem que colocar um SN, e o mock checkout, pessoal o seguinte, o nosso próximo passo vai ser escrever mais testes e fazer esse teste rodar, como eu não quero deixar esse vídeo muito grande, eu vou cortar aqui, e daí a gente volta no próximo vídeo, inclusive ajustando esse detalhe aqui, pra depois a gente mandar ver, fechou?

**[10:36]** Um grande abraço e até o nosso próximo vídeo.

---

← [Criando test para place order não aprovado](../m09-checkout/f323-m09-a14-criando-test-para-place-order-nao-aprovado.md) · [Errata - Implementando processamento de pagamento](../m09-checkout/f323-m09-a16-errata-implementando-processamento-de-pagamento.md) →
