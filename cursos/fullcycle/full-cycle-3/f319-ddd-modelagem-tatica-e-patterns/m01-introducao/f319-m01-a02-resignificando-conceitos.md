---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Introdução"
aula: 2
titulo: "Resignificando conceitos"
duracao: "06:38"
status: transcrita
conteudo_id: 7634
video_id: "d19e6021-b02b-4940-a6ca-10b7529753ba"
temas: []
---

# Resignificando conceitos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Introdução](f319-m01-introducao.md)

← [Introdução](../m01-introducao/f319-m01-a01-introducao.md) · [Elementos táticos](../m01-introducao/f319-m01-a03-elementos-taticos.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora eu quero falar pra vocês sobre ressignificação, tá? Como assim, Wesley? Do que que você tá falando? Eu vou contar uma história rápida que falaram um dia pra mim, eu tava fazendo um MBA e a professora lá foi e contou essa história e eu acho bem interessante em relação a isso, tá? Olha só que interessante, fizeram o seguinte experimento, tá? Fizeram uma jaula, colocaram cinco macaquinhos nessa jaula, colocaram uma escada e um cacho de bananas. Aí o que que aconteceu? Um macaquinho subiu nessa escada e tentou pegar uma banana, mas quando ele comeu essa banana, o que que aconteceu? Jogaram um jato de água bem gelada nos outros quatro macaquinhos que estavam ali embaixo.

**[00:47]** Aí o que que aconteceu? Um outro macaquinho subiu na escada, quando ele pegou a banana, jogou mais jato d'água. Aí outro macaquinho tentou subir a escada e iam jogando o jato d'água nos que ficavam lá embaixo. Como todo mundo que ficava lá embaixo percebeu que sempre quando alguém tentava subir a escada, ele ia tomar um jato d'água, eles começaram a fazer o seguinte, a bater em todo mundo que estava subindo a escada. Legal? Show de bola? Aí o que que eles fizeram? Eles pegaram um desses macaquinhos que estavam ali, tiraram e trocaram para o outro. E esse outro macaquinho, o que que aconteceu? Ele foi tentar subir para pegar a banana.

**[01:34]** Automaticamente o que que aconteceu? Ele tomou uma surra. Aí o que que aconteceu? Entrou um outro macaquinho, foi tentar subir e tomou uma surra. Até que chegou um momento que todos os macaquinhos eram novos e nenhum nunca deles tinha tomado um jato d'água. Mas se você chegasse e perguntasse para esse macaquinho, para qualquer um desses macaquinhos que ficaram lá, o porquê que eles estavam batendo naquele que estava tentando subir ali na escada, nenhum deles sabia. Então o que que essa história tem a ver com o DDD, com o Domain Driven Design? O lance da história, galera, é que nós hoje somos de forma geral, em muitos aspectos, esses macaquinhos.

**[02:20]** Por que que eu estou dizendo isso? Porque o que que acontece? Quando a gente começa a programar, a gente começa, por exemplo, a aprender a orientação a objetos, depois a gente aprende o que que são classes, o que que são atributos, o que são métodos, os comportamentos e tudo mais. Daí, por exemplo, você começa a aprender Java, e daí de repente vão colocar você num projeto, daí você aprende sobre JPA, Hibernate, o RM que seja, e daí falam o seguinte, o lance é o seguinte agora, você vai olhar a tabela do banco de dados, você vai criar uma entidade, e aí nessa entidade você vai criar os atributos, que são os mesmos que estão nessa tabela, você cria as annotations e faz o mapeamento relacional. Legal? E daí, como esse ORM, pra ele funcionar, ele exige que você crie getters e setters, o que que vai acontecer?

**[03:10]** Você cria os getters e setters e sai trabalhando. Então eu acho que quem nunca passou por uma situação dessa aí? Eu já passei e a maioria dos devs que eu conheço também passaram por essa situação. O grande ponto, e o que eu estou querendo dizer aqui, é que nesse momento, como a gente aprendeu dessa forma, provavelmente a pessoa que nos ensinou esse tipo de comportamento, provavelmente nem sabe de onde isso veio, o que ele sabe é que pra ele conseguir mapear dados e guardar esses dados no banco de dados, ele tem que fazer essa parada desse jeito.

**[03:56]** E daí, ele entendeu que todas as vezes pra gente fazer isso, a gente tem que criar algo chamado de entidade. E daí, o que que acontece? Nós aprendemos que entidades é uma classe que tem todos os atributos, que normalmente tem getters e setters, e que eventualmente, nem sempre, você pode utilizá-la pra conseguir fazer o mapeamento relacional com o seu banco de dados. Então, é muito comum a gente entender sobre isso, sobre entidade e aprender dessa forma. Eu mesmo não me lembro da última vez que eu entendi esse conceito sobre entidade. Eu lembro que foi mais ou menos automático, que nem as histórias dos macaquinhos, e muito louco que por muito tempo eu ensinei outros devs a fazerem exatamente dessa forma.

**[04:48]** Até que quando eu comecei a estudar sobre domain-driven design, as coisas acabaram tendo uma visão um pouco diferente. Eu comecei a ressignificar muitos conceitos, porque eu comecei a aprender de verdade o que que significava uma entidade, e o que que é uma entidade de verdade, e o que que é essa entidade que a gente faz esses getters e setters. E eu espero que nesse módulo aqui, você consiga ressignificar muitos desses conceitos. Eventualmente você até já sabe do que eu vou falar, mas eventualmente você, nesse momento, é essa pessoa que cria sua entidade, faz esse mapeamento, getters e setters, cria ali um arquivinho chamado services, coloca tudo com T, regra de negócio, ali dentro desse arquivinho, trabalhou ali com aquela famosa arquitetura em camadas, alguma coisa desse tipo, e saiu utilizando no dia a dia.

**[05:46]** Nesse módulo, eu quero mostrar pra você, e eu quero me comprometer aqui contigo que eu vou fazer de tudo pra fazer você ressignificar esses conceitos, e pra você entender a visão como tanto o Domain Driven Design, ou eventualmente, de uma forma um pouquinho parecida, a própria Clean Architecture, ela acaba mudando um pouco esses conceitos. Então o que a gente vai fazer, a gente vai entender agora no próximo vídeo como é que funciona, o que são esses elementos táticos, e depois a gente vai começar a pegar cada um desses elementos, ressignificar e entender como que eles são utilizados ali na prática pra ficar um pouquinho com... a coisa não ficar tão abstrata aí pra você. Maravilha? Então, vamos nessa, espero que você tenha entendido a ideia do que a gente vai fazer aqui.

**[06:35]** Um grande abraço pra você, e até o nosso próximo vídeo.

---

← [Introdução](../m01-introducao/f319-m01-a01-introducao.md) · [Elementos táticos](../m01-introducao/f319-m01-a03-elementos-taticos.md) →
