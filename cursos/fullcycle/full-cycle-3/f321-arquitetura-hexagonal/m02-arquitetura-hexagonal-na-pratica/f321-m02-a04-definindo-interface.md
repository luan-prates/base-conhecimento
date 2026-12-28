---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 4
titulo: "Definindo interface"
duracao: "10:20"
status: transcrita
conteudo_id: 6972
video_id: "a2ef6b12-1f62-44ff-a196-57a42153b699"
temas: []
---

# Definindo interface

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Setando ambiente](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a03-setando-ambiente.md) · [Implementando e testando Enable](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a05-implementando-e-testando-enable.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora vamos começar a colocar a mão na massa aqui pra gente brincar. Legal? Então vamos lá, vamos começar a organizar aqui a nossa forma de como nós vamos trabalhar. Lembra que dentro do exagnum a gente tem ali a nossa application. Então eu vou colocar aqui, não precisava ter esse nome, mas eu vou chamar aqui de application o nome de uma pasta que nós vamos trabalhar. E agora aqui dentro de application eu vou criar um arquivo chamado de product.go Esse arquivo aqui é onde nós vamos ter basicamente o nosso produto. Ou seja, o que vai ser um produto? Vai ser basicamente algo que tenha um nome, um preço e o status desse camarada.

**[00:51]** Também vai ter o ID do nosso produto. Então vamos dizer como se isso fosse a nossa entidade, isso faz parte do coração da aplicação. Isso aí pode ser levado em qualquer lugar, em qualquer aplicação, em qualquer framework. Então essa aqui é a ideia que a gente quer fazer, a gente quer isolar essa camada para que essa camada seja independente do mundo externo. Então esse aí é o nosso maior desafio agora aqui. Primeira coisa que a gente tem que pensar é que na hora que a gente está criando o nosso produto eu vou setar uma interface para que o nosso produto faça parte. Então é como se a gente tivesse uma especificação de como que vai ser o nosso produto.

**[01:38]** Se você nunca trabalhou com Go, o Go é muito bacana porque você consegue criar tipos. Então por exemplo, eu consigo colocar assim, type nome é uma string. Então eu posso colocar var nome, que é do tipo nome. Eu consigo fazer coisas muito louco, porque eu consigo criar novos tipos usando o Go. E um tipo que eu consigo criar é uma interface. Então olha só o que eu vou fazer, eu vou tentar deixar sempre o mais explícito aqui para fim didáticos para a gente. Então eu vou criar aqui um type chamado product interface, que é do tipo interface. E quando eu falo que vai ser um tipo interface aqui para mim, eu vou falar quais são os métodos que esse cara, esse nosso product vai implementar para fazer parte dessa interface.

**[02:31]** Então eu vou colocar assim, um método que ele vai ter é um isValid, que eu vou retornar um booleano ou um erro. Ou erro não, é um erro. Então o que significa? Se todas as vezes que eu for trabalhar, eu verificar se os dados que compõem o nosso produto são válidos, vamos dizer que eu coloco o preço menos 10 e eu vou dar um isValid, ele vai retornar que o isValid é falso e ele vai dar um erro que o preço não pode ser menor que zero. Então o goal retorna mais do que um valor quando você está trabalhando com uma função ou com um método. Então isso é bem legal na linguagem. Um outro camarada que a gente vai poder ter no nosso produto é enable o produto.

**[03:17]** E ele retorna um erro, ou seja, se eu tentar dar um enable com alguma condição aqui que não dê certo, ele vai retornar um erro. Se o erro retornar vazio, quer dizer que deu tudo certo para a gente ativar o nosso produto. Um outro ponto aqui que eu vou fazer, eu vou dar também um disable para eu poder desabilitar o nosso produto. E agora eu vou fazer algumas coisas que são importantes aqui para a gente. Nem todo mundo que está trabalhando com o Goal necessariamente faz dessa forma, porque eu quero trabalhar estritamente baseado nas interfaces. Então eu não precisaria fazer isso. Mas como a gente vai focar, ser mais purista nesse caso, então eu vou colocar um método getId, que vai retornar uma string.

**[04:04]** Eu vou colocar um getName, que vai retornar uma string. Eu vou colocar um getStatus, que vai retornar uma string. E eu vou colocar um getPrice, que vai retornar um float64. Nossa Wesley, por que float64? Porque eu gosto de gastar memória. Brincadeira, eu poderia estar colocando obviamente um float32. O Goal infelizmente não tem ainda um tipo específico para a gente trabalhar com preço. De qualquer forma eu vou deixar um float64 mesmo, não precisava. Mas ok, eu vou deixar dessa forma. Então o que acontece aqui para a gente? A gente tem a interface que a gente vai definir, que a gente vai utilizar, para que nós possamos ter um produto definido com esses métodos aqui para a gente.

**[04:51]** Uma outra coisa que eu vou fazer aqui, para facilitar um pouco a nossa vida, eu vou definir algumas constantes. Uma constante aqui para mim vai ser disabled, que vai significar disabled. E eu vou colocar aqui enabled, que vai significar enabled. Por que eu estou fazendo isso? Porque eu não vou agora, toda vez que eu vou setar o status de alguma coisa no nosso produto, eu vou utilizar essa constante aqui para ficar mais simples. Eu poderia colocar 1, 2, 0, 1 ou qualquer coisa desse tipo, mas na hora que a gente vai gravar, persistir no banco de dados, eu quero que fique enabled mesmo para a gente, para ficar mais fácil para a gente visualizar simplesmente. Mas de qualquer forma eu estou definindo aqui uma constante. E agora chegou um ponto importantíssimo que a gente vai fazer, que a gente vai definir o nosso produto.

**[05:42]** Se você é uma pessoa que vem da orientação objetos, você está muito acostumado com o que? Com uma classe, produtos ou qualquer coisa desse tipo. E muitas vezes a gente fala assim ainda, implement product interface. Se você vem de uma linguagem orientada a objetos. No Go, a gente não tem classes, a gente tem algo que a gente chama de struct. Struct ele monta a estrutura de um objeto que a gente pode seguir essa estrutura. E uma struct você pode criar métodos. Então nesse nosso caso, o que vai acontecer? Eu vou criar um novo tipo, que vai ser product, e isso aqui vai ser uma struct. E nessa minha struct eu vou ter os atributos. Então perceba aqui que em relação a classe eu não vou trabalhar dessa forma.

**[06:31]** Outra coisa é que quando eu estou criando e trabalhando com uma struct aqui no Go, eu não preciso falar que ela tem que implementar uma interface. Somente dessa struct que tem esses métodos, ele já implementa automaticamente. É assim que o Go faz, ele faz de forma implícita. Então eu vou colocar aqui, id vai ser uma string, o name vai ser uma string, o price vai ser o float que eu falei aqui pra gente, o status vai ser uma string. Legal? Então com isso agora eu tenho a minha struct. Bonitinha pra gente trabalhar. Agora que eu já tenho essa minha struct, o que eu vou fazer? Eu vou criar aqueles meus métodos que eu falei pra você, que são esses métodos aqui que implementam essa interface.

**[07:21]** Então como que eu vou fazer aqui? Eu vou fazer o seguinte, eu vou digitar func, eu vou colocar p de product, e aqui eu vou colocar, quer dizer que eu estou atachando a esse meu product. Eu vou colocar aqui, falando que esse product aqui é um ponteiro. Relaxa com isso por enquanto, depois eu posso até passar um vídeo explicando como que isso funciona, mas de qualquer forma, relaxa nesse momento com esse camarada. E aqui eu vou criar o meu método, que é o isValid, que vai retornar um booleano, ou vai retornar um erro aqui pra mim. Legal? Então a gente criou aqui o nosso primeiro método.

**[08:06]** Legal? Aí a gente tem os outros métodos que nós vamos querer criar aqui durante todo esse processo. Eu vou criar alguns métodos aqui, agora somente pra gente já deixar registrados todos que a gente vai precisar. Então eu vou colocar func p, product, legal? Que eu vou colocar enable, e ele retorna um erro pra gente. Vou colocar aqui func também, p, product, disable, e vou retornar um erro aqui pra gente. Também eu vou dar um func, p, product, getId, que vai retornar uma string pra gente.

**[08:57]** Também eu vou colocar um func, p, product, getName, aqui pra gente que vai retornar uma string. E agora é aquele momento que você cansa de ficar digitando tudo do zero, e que você dá um getStatus, que você também dá um getPrice aqui pra gente, e nesse getPrice eu vou retornar o float aqui pra gente. Legal? Então nesse momento agora aqui, você vai perceber que a minha ideia já está marcando o erro. Por que está dando um erro? Porque eu não estou retornando esses tipos aqui.

**[09:42]** E como eu não estou retornando esses caras, ela vai ficar me pentelhando a vida aqui pra mim. Então esse aqui é o nosso grande ponto. Uma vez que eu tenho esses métodos, significa que esse meu product está implementando essa interface. Somente eu fazer isso quer dizer que esse meu product implementa essa nossa product interface aqui pra gente. Maravilha? No nosso próximo vídeo, o que a gente vai fazer? A gente vai começar a implementar todos esses métodos bonitões aqui. Legal? Então vamos lá, até o nosso próximo vídeo. Legal? Então vamos lá, até o nosso próximo vídeo.

---

← [Setando ambiente](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a03-setando-ambiente.md) · [Implementando e testando Enable](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a05-implementando-e-testando-enable.md) →
