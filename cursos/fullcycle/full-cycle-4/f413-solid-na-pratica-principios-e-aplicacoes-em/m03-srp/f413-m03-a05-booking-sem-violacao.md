---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 5
titulo: "Booking sem violação"
duracao: "05:11"
status: transcrita
conteudo_id: 15416
video_id: "11341cda-225b-49c2-831d-a4a080fa2581"
temas: []
---

# Booking sem violação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Exemplo de Booking](../m03-srp/f413-m03-a04-exemplo-de-booking.md) · [Checkout simplificado](../m03-srp/f413-m03-a06-checkout-simplificado.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente mostrou, vamos dizer assim, essa violação, mas novamente como eu falei para vocês, um orquestrador ele faz realmente muita coisa. O ponto é a forma de como ele implementa isso aí. Vamos pensar nisso agora como um componente de forma geral. Olha só que interessante. Vamos imaginar que para eu fazer essa validação, eu posto um componente específico só de validação de booking. Então, nesse momento, eu criei um booking validator onde ele consegue fazer essas validações de data. Da mesma forma como eu tenho o cálculo de preço. Ou seja, eu tenho um componente somente para calcular preço que faz exatamente a mesma fórmula que a gente estava calculando aqui. E eu tenho um serviço de e-mail que vai mandar a confirmação de e-mail.

**[00:48]** Então, se você perceber, essas três partes aqui utilizam três componentes diferentes que vão ter um determinado fluxo, sendo executados um após o outro. A grande sacada aqui é que se esse fluxo tem que ser dessa forma, não tem jeito. A gente tem uma espécie de um acoplamento que esse fluxo acaba virando como se fosse uma regra de negócio. Se esse comportamento tiver motivos muito diferentes de mudança, é importante que você tenha outro booking service que tenha um fluxo diferente pra você não ficar tratando fluxos diferentes na mesma classe. Ok? Ou seja, toda vez que você tiver motivos diferentes pra mudança em uma determinada classe, é melhor que você duplique essa classe, cada uma de uma forma muito mais expressiva e a gente vai falar muito sobre isso em outros momentos aqui pra gente falar do Solid, né? Por exemplo, na parte da substituição de Liscov a gente vai falar isso também na parte da segregação de interface, nós vamos falar isso também do Open and Close Principle ou seja, tudo está interligado nesse momento. Então se eu pego cada um desses caras e faço eles virarem componentes, o que vai acontecer aqui nesse momento?

**[02:10]** eu vou passar o componente que vai ser utilizado obviamente aqui eu não estou utilizando interface então há sim um acoplamento forte mas a questão não está a gente falar nisso, nesse ponto, nesse momento a gente vai chegar numa hora que a gente vai falar de inversão de dependência e tudo mais, mas a grande sacada aqui tá o seguinte, na hora de eu processar meu booking agora, eu chamo um componente que tá sendo validado e esse componente é um componente externo, logo, se ele precisar de modificação, ele é feito apenas nele, mesma coisa com o cálculo de preço, mesma coisa com o cálculo de preço, mesma coisa com o serviço de e-mail. Perceba o seguinte então, qual o objetivo do meu Booking Service? Fazer nesse momento um processamento de Booking que tenha uma regra clara de negócio, que é validar, calcular preço e enviar o e-mail.

**[02:56]** A questão é que essas regras que estão sendo aplicadas utilizam componentes externos que vão poder ser substituídos caso eles tenham alguma razão para mudar. Mas, novamente, é importante dizer, se em algum momento nós tivermos um conflito de como que um processamento de agendamento, um process booking, acontecer, ou seja, se eu tiver que ficar mudando esse fluxo, significa que eu tenho conflitos de áreas ou de outros componentes que podem gerar uma razão pra mudança diferente. E quando isso acontece, nesse caso seria melhor eu até mesmo duplicar o meu componente ou trabalhar com outra abordagem. Mas aqui nesse caso, ele é um orquestrador, mas que agora usa componentes externos e esses componentes eles estão isolados e minimiza essa necessidade. Eu acredito que o ponto principal aqui desse exemplo seja, existem momentos que você vai ter métodos que vão fazer orquestrações, vão executar diversas tarefas. E isso não significa que ele tem múltiplas responsabilidades.

**[04:06]** Esse cara aqui, ele tem apenas uma responsabilidade, que é fazer o processamento do booking. E pra isso ele precisa de dependências. É simples assim. Agora, se a forma de como esse booking vai ser realizada começa a mudar por áreas diferentes, esse cara aqui também precisa ser segregado. É isso que é o ponto principal que eu quero que você entenda. Então, é muito... é muito... muitas vezes acaba caindo numa zona cinzenta porque depende muito do contexto em que você está inserido. Nesse momento aqui eu estou bem porque é a única regra de negócio. Agora, se existissem outras formas de eu fazer um agendamento e dependendo de cada razão, talvez isso aqui ainda estivesse fazendo essa violação. Mas, com certeza, você olhando os dois exemplos, a gente já começa a perceber que o booking agora, ele não calcula o preço.

**[04:58]** Ele utiliza um calculador de preço. Então, isso aí é o ponto que eu quero mais frisar nesse momento, beleza? Vamos andando porque a gente tem diversos outros exemplos pra gente trabalhar em cima disso.

---

← [Exemplo de Booking](../m03-srp/f413-m03-a04-exemplo-de-booking.md) · [Checkout simplificado](../m03-srp/f413-m03-a06-checkout-simplificado.md) →
