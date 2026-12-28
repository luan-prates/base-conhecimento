---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Value Objects"
aula: 2
titulo: "Entendendo Value Objects"
duracao: "10:39"
status: transcrita
conteudo_id: 7644
video_id: "fab7fee0-4c56-408f-8f81-e4dee13597e9"
temas: []
---

# Entendendo Value Objects

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Value Objects](f319-m04-value-objects.md)

← [Introdução aos objetos de valor](../m04-value-objects/f319-m04-a01-introducao-aos-objetos-de-valor.md) · [Value Objects na prática](../m04-value-objects/f319-m04-a03-value-objects-na-pratica.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora vamos direto ao assunto, a gente vai falar sobre Value Objects e a gente vai entender como que isso vai nos ajudar a conseguir modelar o nosso domínio de uma forma mais rica, legal? E para isso vamos entender um pouco mais sobre a definição disso, acredito que quando a gente entende a definição ou como que isso foi pensado, esse conceito, fica mais claro para a gente trabalhar. Então vamos lá. Quando você se preocupa apenas com os atributos de um elemento, de um model, classifique isso como um Value Object. Então o que está dizendo aqui na realidade é que se eu tenho um modelo de dados e eu não estou preocupado necessariamente com o comportamento desses caras, mas efetivamente apenas com os atributos que ele tem, normalmente isso a gente vai tratar esses caras como Value Objects.

**[00:58]** Tem um outro ponto aqui que é importante, trate o Value Object como imutável. Então um objeto de valor, ele é algo que não muda, ele é trocado, por quê? Porque ele representa apenas uma propriedade e uma propriedade ela é trocada, um atributo de uma modelagem ele é trocado. Você não necessariamente faz alteração nesse cara, porque esse cara ele pode ser um conjunto de dados ali para você. Quem definiu isso aqui é o Eric Evans, vendo o próprio livro azulzinho dele de Domain Driven Design.

**[01:46]** Então vamos tentar entender e trazer isso aí de uma forma um pouco mais concreta. Vamos imaginar que você tem um endereço, o que eu tenho no endereço? Eu tenho a rua, eu tenho a cidade, eu tenho o estado, eu tenho o zip code aqui pra gente. Legal? Agora, tem o número também, é que normalmente quando isso aí é em inglês o nome da rua já tem o número junto, mas o grande ponto aqui é, vamos pensar da seguinte forma, como que a gente mapeia ali um endereço de forma comum ali no nosso modelo, na nossa aplicação? Vamos lá, eu tenho o meu customer, aí esse customer ele tem a rua, ele tem a cidade, ele tem o número, ele tem o estado, ele tem o zip code, e a gente fala que todos esses caras aí eles são o que?

**[02:42]** Uma string. Maravilha! Agora olha só que interessante, existe a possibilidade de eu mudar o estado do cara sem mudar a rua, a cidade, o número e o zip code? Existe a possibilidade de eu mudar uma coisa sem afetar a outra? Na maioria das vezes não. Por quê? Porque eu não troco, eu não altero o endereço, eu troco de endereço. Então vamos imaginar que eu moro na mesma rua, eu moro na minha rua, na minha casa, e eu mudo de casa, na frente da minha casa, mudo pra rua do lado, nem na rua do lado, eu mudo de calçada, ou seja, o número da minha casa era 50 e agora vai virar 51, legal?

**[03:46]** Mas perceba, você não mudou de número, você mudou de endereço, é isso que a gente tem que conseguir entender, por quê? Porque o endereço representa a sua nova casa ali nesse nosso caso. Então perceba que quando a gente está falando de endereço, a gente está falando num conjunto de dados que representam aquilo para um determinado sistema, ok? Isso aí que é importante a gente conseguir entender, legal? Agora se você pensar comigo, esse endereço, ele precisa, por exemplo, de um identificador único, né?

**[04:33]** Eu acredito que não, esse cara, ele não precisa de um identificador único, e o porquê que ele não precisa? Porque ele pode ser trocado, porque esse cara, no final das contas, ele tem ali apenas um conjunto de propriedades que representa ele, mas não necessariamente esse cara aí, ele tem que ser único nesse sistema, a não ser que para o contexto desse sistema faça sentido ele ser único. Vou dar um exemplo ali para você, vou imaginar que eu trabalho numa companhia de energia onde eu mapeio todas as minhas casas, e essas casas têm um endereço, essas casas, esse endereço em si, na minha casa, esse cara aí, ele é único, tá?

**[05:32]** Eu tenho um ID desse cara, ou eu estou ali, sei lá, no mercado livre e eu vou cadastrar os endereços de entrega, então se você olhar aí nesse caso, esse endereço, ele pode ser considerado uma entidade, por quê? Porque ele é único realmente ali naquele sistema para aquela entrega, depende muito do contexto, mas pensando na modelagem de um domínio rico, num simples endereço que a gente está trabalhando num sistema, o endereço ele não é algo necessariamente que tenha necessidade de ser único, ele é apenas um conjunto de propriedades, legal? Vamos agora para um outro exemplo, sem ser um endereço, vamos pensar aqui num CPF, quando a gente vai modelar um CPF, sei lá, na nossa entidade, a gente coloca CPF string, mas pô, o CPF ele não é uma string, o CPF é um CPF, é um conjunto de caracteres que tem uma fórmula, que tem uma máscara específica, que faz sentido para um país, então será que a gente precisa realmente mapear aquele CPF como uma string?

**[06:54]** Ou se aquele CPF, aquele campo CPF que você vai colocar, um campo documento lá, ele não deveria ser do tipo CPF, onde nesse tipo ele poderia carregar uma série de argumentos, por exemplo, dígito verificador e números do CPF, e esses caras aí, sim, serem números inteiros, entende o que eu estou querendo dizer? O nosso grande ponto aqui é que a gente tem que começar a modelar as coisas de uma forma tão expressiva, ao ponto de quando você olha para o seu domínio, você realmente consegue entender cada propriedade e que cada coisa esteja ali no seu lugar, e isso é tão importante, sabe por quê?

**[07:48]** Porque o sistema, quando você olha ele de forma geral, de fora para dentro, você vai perceber uma coisa, você vai perceber que quanto mais para fora o sistema estiver, mais instável ele é, por quê? Porque para fora eu troco biblioteca, eu troco protocolo de comunicação, eu atualizo o servidor que essa parada vai rodar, eu posso mudar os controllers para uma coisa, eu posso mudar o padrão da API, mas quando a gente vai indo para o miolo do sistema, mais estável ele é, o porquê que ele é mais estável? Porque o coração do negócio de uma empresa não fica mudando o tempo inteiro, uma fábrica de alumínio raramente ela vai virar uma empresa de software, o coração dessa parada não muda tão facilmente, então isso é mais estável, e como que você deixa algo estável, criando expressividade, colocando os pingos nos is, e uma forma de você dar expressividade para tudo isso, é evitar de trabalhar com tipos primitivos para tudo, e começar a criar os seus próprios tipos que representam um conjunto de propriedades que vão fazer sentido para o seu sistema, e para isso a gente tem os velho objects.

**[09:24]** Então nós temos algumas regras quando a gente vai falar de velho object, primeira coisa, o velho object ele tem que estar sempre se auto validando, porque o estado dele sempre tem que estar coeso, não tem como eu criar um novo CPF sendo que a fórmula dele não bate por exemplo, então ele não pode ser um CPF se a fórmula dele não bater, legal? Esse cara além disso, ele não tem um ID, porque ele não é único, ele é só um conjunto de propriedades, então o velho object ele não tem um ID, e o terceiro ponto de um velho object, é que ele é imutável, como eu disse, você não muda de número, você não muda de estado, você troca de endereço, então se eu quiser mudar o endereço no sistema, falando em modelagem de domínio, eu vou criar um outro velho object e vou substituí-lo pelo velho object atual, bacana?

**[10:27]** No próximo vídeo a gente vai fazer um exemplo disso, a ideia é muito simples, então a gente vai trabalhar nessa pegada aqui, maravilha? Um grande abraço para você e até o nosso vídeo agora.

---

← [Introdução aos objetos de valor](../m04-value-objects/f319-m04-a01-introducao-aos-objetos-de-valor.md) · [Value Objects na prática](../m04-value-objects/f319-m04-a03-value-objects-na-pratica.md) →
