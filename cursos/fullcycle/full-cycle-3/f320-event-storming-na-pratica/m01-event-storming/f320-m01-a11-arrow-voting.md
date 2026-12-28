---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 11
titulo: "Arrow voting"
duracao: "04:30"
status: transcrita
conteudo_id: 7885
video_id: "cc328f21-455d-43d3-af81-8ad35aafba6f"
temas: []
---

# Arrow voting

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

← [Definindo Contextos Delimitados](../m01-event-storming/f320-m01-a10-definindo-contextos-delimitados.md) · [Agregados fluxos e bounded contexts](../m01-event-storming/f320-m01-a12-agregados-fluxos-e-bounded-contexts.md) →

## Transcrição revisada pela plataforma

Pessoal, apenas fazendo um complemento de algo que eu não falei no vídeo anterior. Muitas vezes quando entramos em um corner case, entramos em uma situação que gera esse conflito e não sabemos muito bem como lidar, acabamos colocando aquele hotspot, ou seja, falamos que temos esse problema. Porém, às vezes, realmente esse problema entra em um impasse. Então, vamos imaginar que eu tenho três domain experts, dois acham uma coisa, mas o outro fica batendo o pé que não é bem assim. E como saímos deste impasse normalmente com o event storming? Essa é uma sugestão que eventualmente é válida, que é fazer o seguinte: trabalhar com o que chamamos de arrow voting. Basicamente, o que ele faz é o seguinte: você tem aquele evento, tem uma oportunidade, por exemplo. Você tem um problema, é um hotspot e você está travado. Portanto, nesse momento, falamos: “olha, deu um impasse”, o que eu vou fazer? Eu vou colocar post-its normalmente azuis, eles podem ser menores e com uma setinha apontando para esses hotspots e oportunidades. O que isso significa? Significa que a tomada de decisão para eles podem ser baseadas em votos.

 

Logo, eu tenho três domain experts divergindo, e isso aqui vemos depois. Mas já que a gente travou, vamos votar, e quem é maioria vence, tira esse post-it dali e o evento está colocado, está definido. Obviamente vai depender de empresa para empresa. Normalmente, como você está trabalhando e conduzindo um workshop, essa condução tem que ser muito bem feita para não gerar um clima ruim. É aquela história, eu acredito que, de forma geral, 80% das nossas opiniões, a minha e a sua que está assistindo, provavelmente são iguais. Todo mundo quer paz mundial, todo mundo quer um monte de coisa, mas, provavelmente, tem 20%, 5%, 10% das nossas opiniões que não batem, e os conflitos muitas vezes acontecem exatamente por conta dessa porcentagem e é por conta disso que em algum momento a decisão vai ter que ser tomada. Então, uma sugestão de quem está conduzindo o evento, no final das contas vai ser, vamos votar? E tiramos isso da frente, mas a forma de fazer isso, tem que ser muito bem feita, porque senão o outro fala assim: “eu não concordo”, vocês vão votar, o expert perde a votação, sai batendo a porta e acabou a brincadeira. Gera aquele climão e você perde um domain expert que era super importante para a definição do projeto. Portanto, essas coisas têm que ser feitas com carinho, ela tem que ser feita com muito cuidado para que, não necessariamente, todo mundo saia agradado. Mas, eventualmente, aquela pessoa tem que entender que foi voto vencido e que em algum outro momento, o voto dela vai ser o voto que vai sobrepor. Porém, o grande ponto é que o arrow voting, normalmente, você pode colocar caso, vocês determinem que para tomar aquela decisão, você vai precisar de uma votação. Então, essa é a ideia sobre arrow voting.

## Transcrição

**[00:00]** Pessoal, apenas também fazendo um complemento aqui de algo que eu não falei no vídeo anterior, é que muitas vezes, quando a gente entra num corner case, a gente entra numa situação que gera esse conflito e a gente não sabe muito bem como lidar, a gente acaba colocando ali aquele hotspot, ou seja, a gente fala que a gente tem esse problema. Porém, às vezes, realmente, esse problema, ele entra num impasse. Então vamos imaginar que eu tenho três domênios experts, dois acham uma coisa, mas o outro fica batendo o pé que não é, e é isso e aquilo, e como que a gente sai desse impasse normalmente com o event storming?

**[00:48]** Essa é uma sugestão, mas é uma sugestão que eventualmente ela é válida, que a gente faz o seguinte, trabalhar com outro cara aqui, que a gente chama de arrow voting, basicamente o que ele faz é o seguinte, você tem aquele evento, você tem uma oportunidade, por exemplo, você tem um problema, um hotspot, e você está travado ali, então nesse momento a gente fala, olha, deu o impasse, o que eu vou fazer? Eu vou colocar post-its, normalmente azuis, eles podem ser menores, e com uma setinha apontando para esses hotspots e oportunidades.

**[01:37]** O que isso significa? Significa que a tomada de decisão para esses caras aí, elas podem ser baseadas em votos, então eu tenho três domênios experts divergindo, então galera, isso aqui a gente vê depois, mas já que a gente travou, vamos votar? E daí vota, quem a maioria vence, arranca esse post-it dali e o evento está colocado, está definido. Obviamente, vai depender de empresa a empresa, normalmente como você está trabalhando e conduzindo um workshop, essa condução tem que ser muito bem feita para não gerar um clima ruim, e normalmente, galera, é aquela história, se você pensar bem, todo mundo, eu acredito que, sei lá, de forma geral, 80% das nossas opiniões, vamos dizer a minha e a sua que está assistindo agora, provavelmente elas são iguais.

**[02:50]** Todo mundo quer a paz mundial, todo mundo quer um monte de coisa, mas provavelmente tem 20%, 5%, 10% das nossas opiniões que elas não batem, e os conflitos, muitas vezes as brigas acontecem exatamente por conta dessa porcentagem, e é por conta desse momento que em algum momento a decisão vai ter que ser tomada. Então, uma sugestão de quem está conduzindo o evento, no final das contas, vai ser, galera, vamos votar? E daí a gente tira isso de frente? Mas a forma de fazer isso, ela tem que ser muito bem feita, porque senão, o outro cara fala assim, ah, não concordo, vocês vão votar e eu perdi a votação, sai, bate a porta e acabou a brincadeira.

**[03:45]** Gera aquele climão, você perde um doménio experto e aquele cara era super importante para a definição do projeto. Então, essas coisas, elas têm que ser feitas com carinho, elas têm que ser feitas com muito cuidado, para que, não necessariamente todo mundo tenha que ser agradado, mas eventualmente aquela pessoa, ela tem que entender que ela foi voto vencido, e que em algum outro momento o voto dela vai ser o voto que vai sobrepor. Mas o grande ponto é que o Error Voting, normalmente, você pode colocar caso vocês determinem que, para tomar aquela decisão, você vai precisar de uma votação. Legal? Então, essa que é a ideia aí sobre Error Voting. Legal?

---

← [Definindo Contextos Delimitados](../m01-event-storming/f320-m01-a10-definindo-contextos-delimitados.md) · [Agregados fluxos e bounded contexts](../m01-event-storming/f320-m01-a12-agregados-fluxos-e-bounded-contexts.md) →
