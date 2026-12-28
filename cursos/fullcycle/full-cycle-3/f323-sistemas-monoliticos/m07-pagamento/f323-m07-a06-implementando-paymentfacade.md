---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 6
titulo: "Implementando PaymentFacade"
duracao: "08:20"
status: transcrita
conteudo_id: 8748
video_id: "0c882b07-5a49-468f-8c13-ed88a53247f4"
temas: []
---

# Implementando PaymentFacade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Criando repositório de Transaction](../m07-pagamento/f323-m07-a05-criando-repositorio-de-transaction.md) · [Finalizando Factory](../m07-pagamento/f323-m07-a07-finalizando-factory.md) →

## Transcrição

**[00:00]** Agora, meu povo, o que a gente vai fazer vai ser o seguinte. Nós vamos criar as nossas façades e elas vão ajudar para que nós possamos executar a nossa operação. Beleza? Então a primeira coisa que a gente vai fazer aqui vai ser o seguinte. Eu vou criar uma pasta chamada de façade, nada diferente do que a gente já fez. E eu vou criar aqui o nosso façade.interface.ts e nesse momento aqui, no final das contas, eu vou criar dois tipos, tá? Eu vou criar duas interfaces, tá? Uma interface vai ser um payment, opa, tá difícil, hein?

**[00:49]** Façade.input.getO, legal? Onde eu vou ter o orderId e onde eu vou ter o meu amount, aqui também, legal? E se você perceber, olha só que muito louco, se eu for aqui no meu use case e der uma olhada nesse cara, você vai ver que é exatamente o mesmo, mas é aquilo que eu sempre venho falando galera, são caras que podem ser alterados por razões diferentes, então não necessariamente eles têm que ser utilizados, tá? Ou seja, se eles alteram por razões diferentes, eles realmente são diferentes, apesar de temporariamente, nesse momento, eles serem iguais, tá?

**[01:37]** Então aqui é o nosso payment façade.output.getO. E agora o que eu vou fazer, eu vou dar um export default interface e aqui eu vou colocar payment façade interface, onde eu vou colocar aquele nosso método process que vai receber o input e que vai retornar o input aqui pra gente, legal? E com isso, eu já tenho essa minha interface feita bonitinha aqui pra mim. E agora, o que eu vou fazer, eu simplesmente vou criar o meu payment.façade.ts, legal? E eu também vou criar o meu payment.façade.spec.ts pra que a gente possa fazer os nossos testes, beleza?

**[02:32]** Então como é que vai funcionar o meu payment.façade.ts aqui? Então afinal das contas, ele é bem simples, né? Eu vou dar um export default class payment façade, implement o meu payment façade interface. Nossa, o meu autopilot, ele tentou botar um monte de coisa aqui, payment façade, aqui pra mim, payment façade está certo, export default class, deixa eu tirar esse monte de coisa aqui, galera, que tem hora que o nosso camarada aqui, ele mais atrapalha do que ajuda. Então, a gente vai precisar desse nosso cara, que é o nosso process, legal?

**[03:18]** Como é que funciona esse nosso process? No final das contas, a gente vai precisar de um construtor, então eu vou colocar aqui um constructor, e esse meu constructor, ele vai precisar o que aqui pra mim? Um process payment use case, que no final das contas aqui, ele é um tipo de um use case interface aqui pra mim, legal? Então esse aqui, esse é o meu camarada aqui, esse cara, ele inclusive, ele é privado, né? Private. Esse cara aqui. E aí, nesse momento, a gente já sabe como que a gente vai querer utilizar, legal? E agora, aqui, simplesmente, o que que eu vou fazer?

**[04:05]** Eu vou dar um return, dis payment process, payment use case, e tá feito aqui essa nossa façade. Então significa que quando eu der um process, ele vai chamar o meu use case, meu use case vai passar o input, e vai retornar o input que a gente tá precisando. Beleza? Então tá feita aqui a nossa façade, obviamente, galera, vamos testar esse nosso cara, tá? E pra gente testar, eu vou copiar aqui um pouquinho do nosso código, pra que a gente não perca tempo, né? Então vamos lá, payment façade, aqui, e aqui, vamos lá, o SQLite eu vou importar, e aqui é payment model, né?

**[05:00]** Que a gente criou, ou é transaction model? Deixa eu tentar lembrar, transaction model, é esse cara aqui mesmo. Show de bola! E agora a gente vai criar o nosso querido método pra gente criar uma transação, né? Então eu vou colocar, it should create a transaction, legal, e esse cara aqui no final das contas, ele é um async, beleza, e então, nossa, aqui tá, tá que tá, hein? Esse cara é um async, onde eu abro, fecho, esse cara sim.

**[05:49]** Show de bola! E agora, o que eu vou querer, galera? Basicamente, eu vou querer meu repositório, então const repository é igual a new transaction repository, aí eu vou querer também o meu const use case, que é igual a new transaction, ou não, é payment use case, né? Process payment use case, process payment use case, onde esse cara aqui vai receber o nosso repositório, e agora a gente vai criar a nossa façade, onde tem a nossa payment façade aqui pra gente, e uma vez que nós temos a nossa payment façade, eu vou ter que ter o meu input, onde eu vou ter o meu order ID e o meu amount aqui pra gente, legal?

**[06:46]** Com isso, galera, o que que a gente vai fazer? A gente vai chamar um output pra rodar a nossa façade e dar um process aqui nela. Essa nossa façade, o que que ela vai fazer? Ela vai executar o nosso use case e vai pegar o retorno. Então a primeira coisa que eu quero esperar agora aqui vai ser o seguinte, que o meu transaction ID, ele tem que ser defined, e na realidade eu quero que o meu order ID, ele seja igual ao meu order ID, quero que o amount seja igual ao amount, e eu quero que o status ele seja success, que se for maior ou igual a 100, se não me engano ele tinha que ser sucesso ali pra gente, legal?

**[07:38]** E agora vamos botar esse camarada pra rodar pra ver se ele funciona, pra ver se ele passa. Não passou, a gente tava, ah não é success, é approved, show de bola, mas isso aí é só um detalhezinho, né? Passou aqui, então a nossa façade tá toda bonitona, e agora, por último, o que nós vamos fazer é criar a nossa factory, apenas pra salvar a nossa vida aqui, pra que a gente não precise ficar fazendo isso aqui pra conseguir trabalhar com a nossa façade, legal? Então vamos nessa, até o nosso próximo vídeo.

---

← [Criando repositório de Transaction](../m07-pagamento/f323-m07-a05-criando-repositorio-de-transaction.md) · [Finalizando Factory](../m07-pagamento/f323-m07-a07-finalizando-factory.md) →
