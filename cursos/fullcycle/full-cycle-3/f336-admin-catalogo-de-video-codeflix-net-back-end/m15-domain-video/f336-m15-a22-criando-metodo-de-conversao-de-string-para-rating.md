---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 22
titulo: "Criando método de conversão de string para Rating"
duracao: "10:48"
status: transcrita
conteudo_id: 9513
video_id: "56390769-95fc-44ba-891e-e76a56f090f0"
temas: []
---

# Criando método de conversão de string para Rating

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Criando o enum Rating](../m15-domain-video/f336-m15-a21-criando-o-enum-rating.md) · [Criando método que converte de Rating para string](../m15-domain-video/f336-m15-a23-criando-metodo-que-converte-de-rating-para-string.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo a mais uma aula. E bom, nessa aula aqui a gente vai dar prosseguimento. Na última aula a gente fez o nosso Rating, né? Deixa eu pegar aqui. Enum de Rating. Nessa aula a gente vai fazer alguns métodos pra converter de Rating pra String e converter de String pra Rating. Primeiro a gente vai começar convertendo de String pra Rating, beleza? Então, vamos lá. Vamos criar um teste aqui pra isso. A gente vai fazer isso porque a gente vai precisar nos nossos use cases, talvez até no nosso controller e também nas notativas dos eventos ali, fazer algumas conversões de String. Então, é legal a gente deixar esse cara no jeito. Vem aqui no Domain, né? E a gente vai criar esse cara como uma extensão, um método de extensão. Então, eu vou vir aqui, Class Extensions, né? Que vai ser o Namespace Extensions que a gente vai estar criando.

**[00:48]** Add Class. E aí vai ser o Rating Extensions Test, ok? Certo, até aqui. Então, esse cara vai ser Public. Vamos deixar esses caras aqui. E aqui a gente vai ter um Terry, na verdade, né? Terry, ok? E aqui, deixa eu só trazer aqui o XUnit. Beleza. Display Name. Aqui. Display Name. Display Name vai ser NameOf. Que vai ser, né? StringToRating. Eu vou converter uma String para Rating. Ok? Deixa eu pegar esse cara aqui, ele vai criar o nosso método, então.

**[01:34]** Tá dando erro aqui, por quê? Tá certinho. Deve ser que ele tá faltando método, né? Vai ser Public void StringToRating. E a gente vai criar. E ele vai inflamar aqui, né? Porque, bom, precisa ser uma String. String, né? Vai ser o EnumString. Vai ser esse mesmo, EnumString. E o Rating. Opa. Rating como o ExpectedRating. ExpectedRating. Nossa, o Copilot aqui tá estilosando, criando umas coisas. Isso, beleza. Rating, vou trazer ele. Belezinha. E aqui eu vou dar um... Na verdade, nem preciso fazer nada aqui, porque tá dando erro. Theory method must have testData.

**[02:21]** Beleza, tem que colocar o testData, que eu não fiz ainda, né? Mas primeiro aqui também a gente vai colocar um Trait. Então, o meu Trait aqui vai ser... Esse cara vai ter um Domain. Então, Domain, beleza. E QuaseExtensions. Mas aqui eu vou pôr, na verdade, o nosso Rating. TraceExtensions. Ok. E aqui ele tá reclamando ainda, né? Porque eu preciso ver os datas aqui. Vamos colocar InlineDatas. InlineData. Beleza. E aí, o que eu vou passar aqui primeiro, né? Vou passar o meu ER, né? Que é o nosso... Extremamente Recomendável, né? Se certo que é o nome ali. Especialmente Recomendável pra crianças, né? Que é o ER. Então, ele tem que me retornar um Rating.ER.

**[03:07]** Ok? Vamos colocar o restante aqui. Aí a gente vai ter também o L, né? Que é o Libre. A gente vai ter o 10. Não Recomendável abaixo de 10 anos. Não Recomendável abaixo de 12 anos. Não Recomendável abaixo de 14, na verdade. De 6 e de 8. De 8. E aí a gente volta aqui fazendo tudo esse cara. Vai ser L. Vai ser 10. Vai ser 12. Opa! Aqui, na verdade, é Rate 10, né? Rate 10. Rate 12. Aqui também. Rate 14. Ok. Aqui também. Rate 16. E aqui, Rate 18. Ok? Então, a gente já vai converter toda essa galerinha aqui.

**[03:52]** O que a gente vai fazer? Eu preciso que o enum.toString.toRating.toB E tem que ser o carinha que a gente trouxe ali. O Expected Rating. Expected Rating. Ok? Bom, toRating aqui não existe, né? É o que a gente vai criar, de fato. Então, eu já vou adicionar ele aqui, né? Primeiro, eu vou adicionar o nosso 20 Astergeons. 20 Astergeons. E também vou adicionar o nosso... Vai ser exatamente igual aqui. Só que, ao invés de enum, a gente vai lá no Extensions. Extensions.

**[04:39]** Ok? Belezinha, então? Então, bom. O nosso teste é esse. Eu acho que posso até passar para o Expression Body aqui. Esse é o nosso teste. Então, vamos lá implementar esse cara agora. Vou lá no nosso Domain. Vou vir aqui no Domain, né? Posso criar uma pastinha aqui. Add. Uma nova pasta que vai ser Extensions. Extensions. E aí, dentro dessas Extensions, eu posso estar criando o meu... Rating Extensions. Beleza? Esse cara vai ser público. Public. Vai ser um classic tag. Envolve essa galera toda. Beleza? E aqui, a gente vai ter o nosso True Rating, né?

**[05:30]** Public. Vai retornar um Rating. Rating. Aqui, vai retornar um Rating. True Rating. Vai saber String. Na verdade, This String. And String. Beleza. And String. Rating String é melhor, né? Rating String. Ok. Vai ser isso aqui mesmo. E aí, o que ele vai fazer? Ele vai, na verdade, fazer exatamente isso aqui mesmo, que eu acho que o nosso... Esse último aqui não precisa ainda.

**[06:15]** O pilot entendeu certinho a ideia aqui. Vamos ver se ele fez certo. Vai retornar um Rating. Está dando erro. Meta de True Rating Never Used. Essa aqui é uma pasta estática, então ela tem que ser estática também. Static. Ok. Aí eu vou puxar aqui, fazer o Rating String. Vou dar um switch nele e passar toda essa galera. Acho que é isso mesmo. Vamos ver aqui. Agora já trouxe tudo. Vamos ver se esse cara está passando, né? Perdeu. O nosso carinha aqui descriu. Rating Extensions. Vamos rodar ele. Todos passaram. Bonitinho. Perfeito. Vamos voltar aqui no nosso teste. Rating Test. Criar um teste novo aqui. Vai ser um Fact dessa vez.

**[07:02]** Fact. E aqui eu posso mandar um display. O que vai ser? In-Off. True. Exception when Inverted String. Isso mesmo. Aqui vai ter um Trait. Trait. Vai ser a mesma coisa. Domain, Rating, Extensions. E aí eu vou criar esse cara. Na verdade, vamos ver. Trows. Exception when Inverted String. Beleza. Asserts. Trows. Na verdade, aqui eu posso fazer assim mesmo. Inverted. True. To Rating. Ponto. Should.

**[07:48]** Trow. Argument. Exception. Não vai ter Argument. Exception. O que ele está falando? Operator. You cannot graphite a brand of type Lambda expression. Acho que eu posso converter esse cara para um Action. I must declare a body because it is not marked Abstract. Rating Extensions. Test. I must declare a body. Ok. Acho que isso aqui vai ficar muito esquisito também. Vamos fazer certinho.

**[08:35]** Trow. Exception when Inverted String. A gente vai criar aqui. Domain. Var. Action. Igual a. E aí, de fato, eu vou mandar aqui um Invalid. Invalid. Ponto. To Rating. Rating. Beleza. E aí o que eu preciso aqui? Action. Argument. Exception. Pode ser. Pode ser o Argument. Mas, na verdade, eu vou mandar um Out of Range. Eu acho que faz mais sentido aqui. Out of Range. Argument. Out of Range. Exception. Acho que faz mais sentido. A mensagem eu não vou dar assertion, não, porque o Exception aqui já é o suficiente. Já vai passar certinho. Eu estou passando um cara que está fora do intervalo que eu consigo converter. Ok.

**[09:21]** Então, vamos testar isso para ver se realmente vai salvar o erro. Na verdade, eu acho que vai retornar NULL, na verdade. Vamos ver. Só para garantir. Quebrou? Quebrou porque esperava um Exception, né? Mas encontrou, na verdade, Compiler Service, Switch Expression, Exception. É. Foi um outro Exception do próprio compilador, né? Que não pegou aqui. Mas o que a gente pode fazer? Não é aqui, não. É aqui. Aqui. Que vai ser o Underline, né? Que é o Escape. Que vai ser, então, um True. True. New. Out of Range. Exception. Argument.

**[10:09]** Out of Range. E aqui a gente passa o nome, então, do nosso argumento, né? O argumento vai ser NameOf RatingString. Ok. Então, vamos rodar o nosso teste novamente. Agora, creio eu que vai passar. E está lá, passou os dois. Beleza. Bom, certo, então. A nossa conversão de String para Rating já está rolando. Na próxima aula, a gente vai partir para fazer a conversão de Rating para String. Ok? Bom, muito obrigado por estar comigo nesta aula e até a próxima. Abração. Valeu.

---

← [Criando o enum Rating](../m15-domain-video/f336-m15-a21-criando-o-enum-rating.md) · [Criando método que converte de Rating para string](../m15-domain-video/f336-m15-a23-criando-metodo-que-converte-de-rating-para-string.md) →
