---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 4
titulo: "Implementação óbvia vs não óbvia"
duracao: "08:51"
status: transcrita
conteudo_id: 14888
video_id: "c8cf42b3-9d47-46ae-a291-1c7aa1b8f6fd"
temas: []
---

# Implementação óbvia vs não óbvia

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Iniciando pelo range de datas](../m03-implementando-o-sistema-de-reserva/f410-m03-a03-iniciando-pelo-range-de-datas.md) · [Edges case](../m03-implementando-o-sistema-de-reserva/f410-m03-a05-edges-case.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior A gente parou aqui nessa parte De calcular o número de noites Que a pessoa fica Como que eu posso calcular? Eu tenho diversas formas Eu vou fazer de uma forma assim que eu acho que é super ok Pra gente fazer esse teste passar Que é o get Total nights Ele vai retornar um número aqui pra gente Esse número que ele pode retornar Nesse nosso caso é Eu vou criar uma diferença, tá? Então eu vou colocar aqui um diff time é igual a this.endDate .getTime menos this startDate getTime. Basicamente eu tô fazendo a subtração e pegando esse tempo aqui, né?

**[00:46]** Ele vem em timestamps, né? Aqui pra gente trabalhar. Então, basicamente, o que eu preciso fazer agora é dividir isso por um dia, né? Pra gente conseguir contabilizar quantos dias esse cara vai trazer aqui pra gente. Então, basicamente, aqui nesse caso, eu dou um return, é, diff time, dividido, ó, ele tá até soprando aqui pra mim, né? Por esse diff time, eu tô multiplicando basicamente, eu tô pegando um dia, né? Eu tenho os milissegundos, vezes 3.600, vezes 24 horas que aqui dá um dia para a gente. Então, eu estou pegando a diferença desse tempo, dividindo por um dia e ver quantos dias dá.

**[01:32]** O ponto é que esse número pode dar quebrado, né? E se esse número der quebrado, vai dar ruim para mim, porque eu vou ter um dia e sete horas. Um dia e uma fração no final das contas. Então, eu vou fazer o arredondamento pra cima. Então nesse caso aqui, eu vou colocar um math ponto seu pra ele fazer um arredondamento aqui pra mim pra cima. Então com isso eu consigo saber a quantidade de dias aqui pra mim. Então eu vou rodar meu teste e vamos ver se esse teste meu passa. Pessoal, disclaimer aqui pra você. Então eu vou rodar o meu teste e vamos ver se esse teste meu passa. Pessoal, disclaimer aqui pra você, tá? Se você perceber, esse meu teste ele está super frágil, tá? E por que que eu digo que é frágil? Porque eu tô apenas testando aqui uma opção, tá? Tô colocando cinco e deu certo.

**[02:22]** Mas às vezes a gente pode ter falsos positivos, falsos negativos e coisas desse tipo e por isso que quando a gente estava falando muito em teoria, a gente estava falando em triangulação ou seja você pode e deve a gente não vai fazer isso aqui, senão a gente vai ficar até amanhã só testando uma coisa e etc, mas tentar sempre triangular, criar diversas situações que podem parecer diferentes pra garantir que realmente esse teste ele não esteja pegando apenas né o número 5, por exemplo eu vou dar um exemplo simples aqui pra você como baby steps, tá se eu fosse fazer as coisas de forma a ferro e fogo aqui no TDD, eu poderia simplesmente fazer isso aqui, tá?

**[03:09]** Só para você conseguir perceber o que eu estou querendo dizer. Eu poderia fazer assim, ó. Return 5. E o meu teste vai passar. E o porquê que o meu teste passa? Porque eu estou fazendo o mínimo esforço possível, tá? Pra ele passar, que é o que o meu teste tá colocando. Mas, se eu começo a triangular, as coisas elas começam a mudar, né? Como assim? Eu posso dar um exemplo. Eu posso chegar nesses caras aqui, né? E agora eu coloco start date 2, esse cara 2 date range 2, night 2 aqui pra mim, e aqui eu poderia colocar, por exemplo a sei lá, dia 10 e aqui tá dia 25 por exemplo, né, então aqui a gente já tá tendo 15 dias de diferença né? Então nesse meu caso eu posso dar um expect aqui novamente e esse expect aqui, ele tem que ser 15 agora e aí, será que esse meu teste vai passar agora?

**[04:19]** ele não vai passar, né? Por que que ele não passou? Ele passou essa parte mas aqui ele não passou. Então quando a gente tá falando em implementações óbvias, né? Por que que ele não passou? Ele passou essa parte, mas é que ele não passou. Então, quando a gente tá falando em implementações óbvias, tá? É que no caso do TDD, se eu quisesse fazer da forma mais menos óbvia, mais óbvia possível, eu poderia forçar retornar 5, tá? Mas, né? Tá muito óbvio que a gente quer pegar o total de noite. Nesse caso, eu posso fazer uma implementação simples pra retornar o total. Ou eu posso ir com passos cada vez menores e falar, deixa eu retornar 5. Agora deixa eu aumentar meu teste, até fazer esse cara falhar, tá? Então, essa que é a ideia e é o bom senso que cada desenvolvedor pode ter. Porque se você faz passo muito óbvio, você tá gastando tempo né, se você faz testes muito abrangentes e grandes, você vai se perder no meio do código, então a ideia aqui é você aprender a se guiar, por isso que eu não gosto de dizer muito de certo e errado, depende muito de como você vai conduzindo e do que pode parecer um passo muito grande ou o que pode parecer um passo muito pequeno vamos rodar o nosso teste, ele tem que passar aqui opa, ele não passou ele recebeu, esperava deixa eu só olhar aqui espera um pouquinho, get total nights, aqui ó, date range 1, aqui, aqui tá errado, né?

**[05:57]** Meu teste tava errado. E, start date 1, end date 1 start range aqui total nights aqui, total nights 1 to be, cara, tá certo, deixa eu ver qual que é o erro que ele tá dando aqui pra mim ele tá esperando 15 e ele recebeu 5 aqui pra mim o que que estende errado aqui galera? vamos ver ah, tá muito claro né galera eu dupliquei as linhas, mas esse date range é aqui né então somente pra deixar claro né por isso que ele tava dando esse erro,ava usando as variáveis antigas ainda aqui.

**[06:47]** Então, vamos rodar. Agora vai funcionar. Maravilha? Então, pessoal, o seguinte, tá? Qual é a provocação desse vídeo que eu quero trazer aqui pra você, tá? Primeira coisa. Não fique fazendo teste de algo que é muito óbvio nesse nosso caso aqui, como eu disse eu poderia ter retornado 5 e o teste teria passado mas pra mim é óbvio que eu iria ter que mudar isso e mudar de uma forma muito grande então eu preferi tomar um passo maior e já resolver esse método dessa forma. Mas, esse Get Total Night, se você perceber, não é um algoritmo muito complexo, é algo simples.

**[07:33]** Então, eu tive a ousadia de fazer isso para fazer os meus testes passarem. O grande ponto é que você vai se deparar, conforme vai passando o tempo ao tempo, que alguns algoritmos que podem parecer óbvios, tá? Eles não são tão óbvios. E daí você começa a dar um passo maior que a perna. Então, é essa malícia que você tem que conseguir pegar. Tá? Então, por isso que eu quis dar esses dois exemplos de retornar ao 5, né? Ou de simplesmente já resolver o problema com essa forma. Isso vai depender muito dos passos que você queira dar, legal? E pessoal, seguinte, a gente tá falando aqui de um curso de teste, então se acostumem já nessa vibe, porque eu vou ficar o tempo todo fazendo comentários, mas principalmente te provocando, né?

**[08:26]** Ao ponto de você falar, poxa, mas isso eu faria assim. Esse passo que ele tá dando é muito largo, esse é muito pequeno, tá? E obviamente que ao longo do curso, a gente vai aumentando um pouco mais esses passos, dando um pouco mais de abertura ali pra gente não ficar gastando muito tempo com coisa óbvia, mas também não fazendo muita ali pra gente não ficar gastando muito tempo com coisa óbvia, mas também não fazendo muita coisa pra gente não se perder no meio do caminho, fechou? Então, vamos nessa.

---

← [Iniciando pelo range de datas](../m03-implementando-o-sistema-de-reserva/f410-m03-a03-iniciando-pelo-range-de-datas.md) · [Edges case](../m03-implementando-o-sistema-de-reserva/f410-m03-a05-edges-case.md) →
