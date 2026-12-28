---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "SOLID Express"
modulo: "Solid"
aula: 3
titulo: "Open Closed Principle"
duracao: "07:21"
status: transcrita
conteudo_id: 7469
video_id: "e98378d4-9647-453d-b719-82ac2d55ba84"
temas: []
---

# Open Closed Principle

[Full Cycle 3.0](../../00-full-cycle-3.md) › [SOLID Express](../f317-solid-express.md) › [Solid](f317-m01-solid.md)

← [SIngle Responsibility Principle](../m01-solid/f317-m01-a02-single-responsibility-principle.md) · [Liskov Substitution Principle](../m01-solid/f317-m01-a04-liskov-substitution-principle.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente está indo para o nosso segundo item aqui do Solid, legal? Que é o O. E esse O, ele significa o Open, Close, Principal. Ou seja, o princípio, a regra do aberto e fechado. Que história que é essa aí e como que eu consigo entender? Vamos lá. Isso significa o seguinte, que toda classe tem que ser aberta para extensão, mas fechada para modificação. Eu sei que isso pode representar muita coisa e quase nada ao mesmo tempo. Aquela história, você olha e parece que entendeu, mas na prática você parece que não faz sentido de como você vai utilizar. Basicamente, a ideia é simples.

**[00:48]** Muitas vezes você tem uma classe e toda vez que você precisa adicionar um componente novo, um comportamento novo no seu sistema, você acaba vendo que você está simplesmente tendo que aumentar essa classe de tamanho. Você vai colocando novas condições nessa classe para ela suportar esse novo comportamento, esse novo requisito que o seu sistema está trazendo. Legal? Mas o que acontece? A gente está trabalhando com orientação a objetos. E uma vez que você trabalha com orientação a objetos, você tem que ser capaz de conseguir trabalhar com esses objetos e fazer com que esses caras consigam se relacionar e utilizar todo o poder da orientação a objetos para facilitar, inclusive, o seu processo de manutenção.

**[01:35]** Então, como você aplica esse princípio? Basicamente, ele está falando o seguinte, olha, ao invés de você criar uma classe e toda vez que mudar alguma coisa você tem que sair mudando essa classe, incrementando essa classe, cria uma base de uma classe e toda vez que você precisar, por exemplo, fazer uma modificação, adicionar algo novo no sistema, você simplesmente estende isso e consegue utilizar baseado no mesmo efeito. Ou seja, ao invés de você ficar colocando tudo dentro de uma classe, você consegue trabalhar de uma forma, vamos dizer assim, mais componentizada, de uma forma mais extensiva. Legal? Para facilitar a vida aqui e para que você consiga entender muito bem sobre o que a gente está falando, eu também tenho um exemplo sobre esse assunto.

**[02:27]** Vamos ver. Bom, pessoal, é o seguinte, vamos olhar aqui esse exemplo. Se você perceber aqui, eu tenho uma classe vídeo e ela tem um type aqui para mim, legal? E o que acontece? Eu tenho aqui um processo para eu calcular o interesse de um público em relação a um filme, legal? Vamos imaginar que eu tenho um método aí que eu quero calcular o interesse. Então, vamos lá. Se toda vez que eu for trabalhar com essa classe, eu for chamar, por exemplo, o interesse que eu tenho, eu falo assim, qual é o interesse desse usuário? Ali, a gente tem um algoritmo seguinte, olha, se o interesse desse cara for filme, eu vou calcular o interesse do usuário baseado em filme.

**[03:18]** Se, por exemplo, esse cara tiver com mais um jeito de ser um seriado, um TV show, eu vou rodar um algoritmo aqui baseado no processo de TV show. Ou seja, perceba-se que para cada item, para cada nova categoria, vamos dizer aqui, de interesse, eu estou criando um IF aqui no meu sistema e toda vez que surgir um novo camarada, vamos dizer que aparece aqui anime, sei lá, por exemplo, eu vou ter que colocar mais um if nesse sistema e conseguir rodar ali dentro desse if praticamente o comportamento que eu queira executar, legal? Nesse caso eu tenho um type, baseado no meu type eu consigo tomar uma decisão, legal? O que isso significa? Que essa classe está engessada, toda vez que eu precisar melhorar o meu sistema, adicionar uma nova categoria, eu tenho que ir modificando essa classe.

**[04:11]** O conceito que a gente quer trabalhar é o contrário disso. A ideia é que a classe fique fechada para modificação, mas ao mesmo tempo a gente consiga abrir essa classe para extensão. Legal? Como que a gente abre isso para extensão? Eu tenho um exemplo aqui para te mostrar também. Olha só. Olha só que interessante que eu fiz. Eu criei uma classe, nesse caso aqui, chamada de vídeo. E ela é uma classe abstrata. Provavelmente você já deve saber, mas uma classe abstrata você não pode instanciá-la. Ela acaba virando como se fosse um modelo. E aqui eu criei um método chamado calcula interesse. Baseado nisso, o que eu fiz? Eu criei uma classe chamada move, que estende de vídeo e ele tem um método calcula interesse.

**[05:03]** Da mesma forma, eu criei uma classe chamada TV Show, que estende de movie e que também calcula interesse. Agora, todas as vezes que eu precisar calcular interesse de um movie, o que eu vou fazer? Eu passo um new movie, por exemplo, um new movie e simplesmente eu calculo interesse do camarada. Se eu quiser um TV Show, eu instancio um TV show e calculo o interesse. Mas perceba que nesse caso aqui, essa minha classe, mesmo sendo abstrata, eu não tenho que ficar modificando ela o tempo inteiro. Por quê? Porque eu consigo estender essa classe e consigo rodar exatamente esse meu algoritmo que eu queria trabalhar. Então fica muito mais simples de eu conseguir trabalhar, muito mais organizado.

**[05:50]** Todas as vezes que eu precisar adicionar um novo componente, eu simplesmente estendo essa classe e daí eu consigo calcular o interesse. Diferentemente daqui. Olha só, eu tinha uma única classe que era de vídeo. Essa classe de vídeo tinha um tipo e eu ia fazendo um if aqui. Olha a, eu tinha uma única classe que era de vídeo, essa classe de vídeo tinha um tipo e eu ia fazendo um if aqui. Olha a diferença. Legal? Eu tenho a minha classe ainda que chama vídeo, mas um movie é um tipo de vídeo aqui. Eu estou colocando que um TV show é um tipo de movie, por exemplo. Ou eu posso falar que um TV show é um tipo de vídeo. Eu posso fazer isso aqui, né? Aqui, para não te complicar. Então perceba que eu consigo estender isso aqui tranquilamente e não vou ter o problema se amanhã surgir milhares de outros tipos de interesse e tipos de vídeo que eu possa criar no sistema, beleza?

**[06:39]** Então todas as vezes que você se pegar fazendo muitos gifs na classe, rodando coisas desse tipo, ou que toda vez que lança alguma coisa nova, você tem que sair modificando uma classe, provavelmente você pode estar, vamos dizer assim, vacilando e não criando, deixando de criar uma estrutura que fique muito mais limpa, muito mais bonita, muito mais elegante e fundamentalmente que funcione mais, que evite erros e que fique muito mais fácil para você dar manutenção. Beleza? Espero que você tenha gostado e até o nosso próximo vídeo.

---

← [SIngle Responsibility Principle](../m01-solid/f317-m01-a02-single-responsibility-principle.md) · [Liskov Substitution Principle](../m01-solid/f317-m01-a04-liskov-substitution-principle.md) →
