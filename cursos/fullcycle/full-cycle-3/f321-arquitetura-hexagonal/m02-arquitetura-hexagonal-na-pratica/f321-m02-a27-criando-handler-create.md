---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 27
titulo: "Criando Handler Create"
duracao: "06:22"
status: transcrita
conteudo_id: 7020
video_id: "8c47e1f7-0877-4518-976d-6654a19f6101"
temas: []
---

# Criando Handler Create

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Trabalhando com DTO](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a26-trabalhando-com-dto.md) · [Testando processo de criação](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a28-testando-processo-de-criacao.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem o nosso DTL pronto, a única coisinha que eu vou fazer aqui, que eu acabei esquecendo no vídeo anterior, é criar uma funçãozinha para a gente poder criar um novo objeto aqui com ele, né? Então, eu vou colocar aqui, ó, func new product, onde eu vou retornar o nosso product aqui para ele, e eu vou falar que eu vou dar um return a product aqui, legal? Agora o que a gente vai fazer? Nós vamos voltar aqui para os nossos handlers e o próximo handler que a gente vai criar vai ser o nosso create product no final das contas. Então o que eu vou fazer?

**[00:45]** Eu vou pular uma linha aqui e vou fazer mais ou menos o mesmo esquema, né? Eu vou copiar esse cara e agora aqui vai ser diferente, porque eu vou passar apenas o barra product, legal? Aqui esse método vai ser create product, aqui para a gente, onde esse cara no create product recebe um service e aqui ele vai ter um método post, legal? E agora, nós vamos agora na labuta, né? Vamos lá, create product aqui para mim, onde esse nosso create product, ele vai receber o nosso product service interface, vamos lá, opa, service que vai ser um product service interface, onde ele vai retornar para a gente também um HTTP handler, aonde eu vou retornar aqui, deixa eu copiar só essa paradinha, vou zerar o conteúdo aqui, somente para a gente ficar com a função bonitinha aqui para a gente agora.

**[01:50]** Então a primeira coisa que a gente vai fazer é aproveitar essa linha aqui do JSON, legal? E agora o que a gente vai fazer? A gente vai criar uma variável chamada var product dto, que vai ser do tipo dto.product, legal? E agora o que eu vou fazer? Eu vou falar aqui, error dois pontos igual a json.newDecoder, ou seja, perceba, agora eu vou decodar, ou seja, eu vou pegar os dados que estão no body da requisição, no formato json, então eu vou colocar r.body, legal? E eu vou jogar essa informação para onde? Vou dar um decode desse json e mandar para o meu product dto aqui para mim, olha que maravilha.

**[02:41]** Então quando eu faço isso, basicamente eu estou pegando tudo que está vindo no corpo e jogando e preenchendo esse meu dto. Então agora meu dto tem todos os dados que foram mandados para o método post e somente os dados que me interessam, legal? Agora o que a gente vai fazer aqui de cara? Eu vou fazer aquele famoso error aqui, então se der algum erro eu vou colocar o right header e aqui eu vou colocar htp.status internal server error aqui para a gente e agora a gente vai ser capaz de fazer o que no final das contas, retornar o erro que a gente estava trazendo. Então eu vou colocar w.write e eu vou passar aquele método que a gente fez jsonError e eu vou passar o error que foi retornado ali para a gente, legal?

**[03:38]** Então olha só que maravilha esse camarada trazendo aqui para a gente, legal? Então se a gente tem um erro e aqui eu vou dar um return aqui nessa função. Agora é o seguinte, caso não tenha dado erro e a gente tenha conseguido fazer o decode certinho dos dados que a gente está recebendo para o nosso product dto, o que vai acontecer no final das coisas, a gente vai para o próximo passo que é conseguir criar um novo produto. Para criar um novo produto, o que eu preciso fazer? Eu preciso ter um product, vírgula error, dois pontos igual, a service.create, legal? E o create eu vou colocar o product dto.name e o product dto.price, porque eu confio nesse cara aqui dessa forma.

**[04:31]** E agora o que vai acontecer? Se acontecer algum erro, basicamente eu vou retornar esse cara aqui para a gente, legal? E em tese está ok, legal? Eu consigo criar esse cara aqui. Caso agora não dê um erro, então vamos ver, não deu erro, então vou colocar agora aqui error dois pontos igual, não, error igual, json.newEncoder, agora eu quero encodar o meu product, então encoder w.encode, eu vou encodar meu product, que é o meu resultado final, ou seja, o produto que foi criado. Se não teve nenhum erro nesse cara aqui, então eu vou recolar essa parada aqui e acabou.

**[05:26]** Essa história aqui para a gente. Então a gente já consegue agora criar um novo produto. Então perceba que a gente utilizou o DTO apenas como um objeto base para a gente conseguir fazer com que ele seja utilizado diretamente no serviço e não o objeto que está vindo diretamente lá do servidor, porque a gente pode passar com diversas validações, fazer transformações da forma como a gente está trabalhando aqui. Obviamente que a gente trabalhou de uma forma extremamente simples, provavelmente no update vai ser um pouquinho diferente. Maravilha? Então no nosso próximo vídeo a gente vai fazer um teste para ver se essa parada aqui está funcionando de verdade, se a gente está conseguindo criar novos produtos através do nosso servidor web.

**[06:19]** Então bora lá para o nosso próximo vídeo.

---

← [Trabalhando com DTO](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a26-trabalhando-com-dto.md) · [Testando processo de criação](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a28-testando-processo-de-criacao.md) →
