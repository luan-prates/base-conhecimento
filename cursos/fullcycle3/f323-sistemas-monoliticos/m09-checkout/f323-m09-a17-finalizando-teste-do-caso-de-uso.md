---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 17
titulo: "Finalizando teste do caso de uso"
duracao: "10:51"
status: transcrita
conteudo_id: 9271
video_id: "d949bea0-47aa-460d-b779-ec1b688e2cca"
temas: []
---

# Finalizando teste do caso de uso

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Errata - Implementando processamento de pagamento](../m09-checkout/f323-m09-a16-errata-implementando-processamento-de-pagamento.md) · [Últimas palavras e desafios](../m09-checkout/f323-m09-a18-ultimas-palavras-e-desafios.md) →

## Transcrição

**[00:00]** Bom pessoal, então agora chegou a hora de a gente fazer o que? Rodar o teste, e depois que a gente roda o teste, a gente quer criar mais um teste garantindo que quando eu der um place order, ele vai realmente gerar o invoice e tudo mais. Então aqui, atualmente para a gente garantir o tipo, porque isso aqui são façades, são façades não, são MOCs, eu tenho que colocar isso aqui as n, e aqui eu vou mandar esse cara rodar. Vamos lá, passou galera, passou de primeira, então estou feliz aqui, então quando eu dou um place order, a parada toda está funcionando. Agora aqui ó, agora aqui eu vou criar um outro camarada, que é o outro should be approved aqui embaixo, para a gente, porque esse should be approved, é o cara que vai nos ajudar, opa, espera um pouquinho, esse cara aqui, ele vai nos ajudar a o que?

**[01:06]** A fazer o pagamento e garantir que esse pagamento, ele vai ser aprovado aqui para a gente, legal? Então a primeira coisa que eu vou fazer, é fazer com que o MOC do payment, traga para a gente um resultado específico, como se o pagamento tivesse sido aprovado. Então eu vou colocar assim ó, MOC payment façade ponto process, é igual MOC payment façade, vamos ver se esse cara aqui me ajuda o autopilot, MOC payment façade transaction IT, isso aqui está certo, que é o que eu quero que ele retorne, e daí eu tenho um const input place order input GTO, que ele recebe o meu cliente, e eu vou ter um output, que é o execute aqui para mim, perfeito.

**[01:59]** E agora que vem o bicho, vamos ver se a parada funciona. Primeira coisa, que eu vou esperar que o meu invoice ID, ele seja o I1, vou esperar que o total seja 70, vou esperar que ele seja strict to equal o meu produto, vou esperar que o find, que eu vou trabalhar, ele vai ser chamado uma vez, que o find tenha sido chamado com IC, que o meu produto, o validate product tenha chamado uma vez, e que o validate product, essa aqui eu não preciso, essa aqui eu não preciso, que o get product ele tenha sido chamado duas vezes, porque eu tenho dois produtos, o add order ele tenha chamado uma vez, e o process ele tenha sido chamado uma vez também, e quando o process foi chamado, o que ele vai ter que chamar aqui para mim, ele tem que ter chamado com essas informações aqui que eu não acho que são essas que a gente precisa no final das contas.

**[03:34]** Vamos lá. Deixa eu só tentar ajustar agora essas indentações aqui, malucas aqui, vamos lá, aqui tá certo, aqui tá certo, o expect tá certo, esse cara fecha aqui, aqui, daqui a pouco eu já arrumo essa nossa indentação, vamos dizer assim.

**[04:19]** Agora outras coisas a gente precisa trazer como esperado, que é o seguinte, o nosso invoice ele foi criado, e quando o invoice ele é criado, ele foi chamado uma vez, mas eu quero que esse meu invoice, além de ser criado, eu quero saber com quais dados ele foi criado, então eu vou ter que dar esse cara aqui, e esse cara ele vai trazer, name, que é client, props.name, document, street, que é o que eu preciso aqui, client.street, outra coisa, eu preciso de number, complement, city, state, zip code, e daí eu preciso de itens, que esse cara ele vai ter que ter aqui dentro, e esses itens aqui, aí não tem muito que fugir, a gente vai ter que colocar um objeto com o id, que é products1.id, depois eu vou ter o name, e depois eu vou ter o price, e aí eu tenho que fazer a mesma coisa

**[06:00]** com o meu produto 2, então eu vou passar o produto 2, 2 e 2, esses são os itens que eu preciso aqui passar, depois desses itens, eu simplesmente vou fechar essa parte aqui, depois desses itens eu fecho essa parte, depois eu tenho essa parte que eu fecho, aqui também, e essa parte que eu fecho, eu acho que é isso, aqui para mim, e galera, eu acho que é isso, eu acho que o meu maior problema agora é fazer o alinhamento dessa parada, porque se você olhar aqui, ele já não está batendo, mas se você olhar a gente está conseguindo testar bem legal aqui, porque eu consigo ver os dados do invoice, consigo ver os produtos, ver quantas vezes cada cara foi chamado, eu consigo saber que o invoice foi chamado, e quais dados com que o invoice foi criado aqui para a gente, então isso aqui é um ponto mais importante, agora o ponto chato, como sempre, é essa parada aqui de alinhar as coisas, então vamos lá, eu tenho esse cara aqui, esse cara fechou esse meu objeto, esse cara fechou o meu outro, esse cara fechou o meu outro, depois se não me engano tem um outro cara aqui, e aqui, show, então em tese é isso aí galera, vamos

**[07:56]** rodar e ver o que acontece aqui para a gente, vamos rodar tudo aqui, vamos lá, place order, e passou galera, então should not be approved, should be approved, se eu quiser fazer alguma prova do 100 aqui, eu poderia fazer uma sacanagem aqui, e mudar qualquer valor, ou fazer qualquer coisa diferente, mas o grande ponto é que realmente está funcionando, então eu estou conseguindo fazer o produto ser recusado, e quando ele é aprovado, eu consigo garantir até a geração do invoice que foi chamado aqui, lembrando pessoal, a gente está fazendo sempre isso no formato de unidade, perceba que o meu repositório aqui, eu não tenho, eu não estou gravando em banco de dados, eu não estou fazendo nada, está tudo mocado, isso aqui dá uma tranquilidade para mim, porque eu sei que se acontecer algo muito diferente no meu programa, eu sei que provavelmente o meu problema não é o use case, o meu problema provavelmente está em coisas que o use case usam, e tem uma diferença danada, entre a gente fazer isso, e outra coisa, então se você olhar, o nosso use case não ficou um use case gigante, está fácil de entender, pega o cliente, pega os produtos, garanto que eu pego os produtos, validando, crio o objeto do meu cara aqui, crio a minha ordem,

**[09:36]** faço o pagamento, se o pagamento foi aprovado, eu gero o invoice, se não foi, o invoice é nulo, adiciono isso no meu banco de dados, e depois retorno com o cara, se está aprovado ou não. Então esse aqui foi o nosso caso de uso, esse invoice façade aqui eu não preciso, esse cara aqui foi o nosso caso de uso, e o ponto mais importante que a gente tinha que chegar aqui no nosso módulo, porque de uma forma ou de outra, eu só estou trabalhando com façades, o meu caso de uso não sabe nada o que tem por trás dessas façades, essas façades poderiam estar fazendo uma chamada síncrona, através de uma API, elas poderiam estar fazendo um monte de coisa, mas de uma forma geral, o que aconteceu?

**[10:31]** Nós estamos felizes e contentes porque o caso de uso conseguiu utilizar essas façades, a gente consegue inclusive moquear esses caras aí. Maravilha? No próximo vídeo eu vou falar aqui pra vocês como que você vai terminar esse módulo com chave de ouro. Beleza? Um grande abraço e até a próxima.

---

← [Errata - Implementando processamento de pagamento](../m09-checkout/f323-m09-a16-errata-implementando-processamento-de-pagamento.md) · [Últimas palavras e desafios](../m09-checkout/f323-m09-a18-ultimas-palavras-e-desafios.md) →
