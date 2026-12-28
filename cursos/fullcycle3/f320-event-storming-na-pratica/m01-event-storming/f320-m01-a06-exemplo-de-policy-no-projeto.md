---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 6
titulo: "Exemplo de Policy no projeto"
duracao: "02:24"
status: transcrita
conteudo_id: 7880
video_id: "164d053a-9ad2-448e-a7a9-fbaca11808e0"
temas: []
---

# Exemplo de Policy no projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

← [Pontos de decisão e policies](../m01-event-storming/f320-m01-a05-pontos-de-decisao-e-policies.md) · [Definição de cronologia](../m01-event-storming/f320-m01-a07-definicao-de-cronologia.md) →

## Transcrição revisada pela plataforma

Bom pessoal, vamos entender um pouquinho como é que funciona essa história de policies, a gente vai encontrar diversas aqui na nossa modelagem. Mas, eu quero mostrar esse exemplo, estamos na parte de comandos, nessa parte de comandos você vai perceber que temos uma policy. Olha só que interessante o que acontece, eu posso ter o seguinte: o cliente faz a assinatura e eu vou ter o processo de assinatura iniciado e não assinatura realizado. Por quê? Porque minha assinatura vai ter que ser processada por uma gateway e a gateway pode rejeitar ou aprovar a minha assinatura. Então, quando a minha assinatura é iniciada, o que acontece? Esses dados são enviados, os de pagamento são enviados para uma gateway e a gateway, no final das contas, pode gerar um evento, qual o evento? O pagamento realizado e o pagamento aprovado, e essa assinatura é que os gateways têm sistemas de recorrência, então, estou partindo desse princípio. Mas, você poderia colocar aqui, pagamento aprovado e pagamento rejeitado, e baseado quando isso acontece, eu posso ter aqui a assinatura confirmada, por exemplo, aprovada ou alguma coisa desse tipo. Agora, o grande ponto, de uma forma ou de outra, você pensar aqui, é que quem iniciou esse aqui, no fim, foi esse evento. Portanto, esse evento é um trigger, ele é um gatilho para que uma policy comece a ser executada, legal? E você vai perceber que diversas policies vão poder acontecer, e o grande ponto aqui para se ligar é o seguinte: entenda essa ideia de policies, se você entender para que realmente isso funciona, como isso vai funcionar, etc, vai fazer cada vez mais sentido. Eu espero e acredito que, de forma geral, não tenha muito segredo, mas ainda assim é super importante você entender essa dinâmica de como estamos trabalhando. Maravilha! A gente vê no nosso próximo vídeo.

## Transcrição

**[00:00]** Bom pessoal, vamos entender um pouquinho como é que funciona essa história de policies. A gente vai encontrar diversas aqui na nossa modelagem, mas eu quero mostrar esse exemplo aqui. A gente está na parte de comandos. Nessa parte de comandos aqui, você vai perceber que a gente tem uma policy. Olha só que interessante o que acontece. Eu posso ter o seguinte, o cliente faz assinatura e eu vou ter o processo de assinatura iniciada e não assinatura realizada. Por quê? Porque a minha assinatura ela vai ter que ser processada por uma gateway e a gateway ela pode rejeitar ou aprovar a minha assinatura. Então, quando a minha assinatura é iniciada, o que acontece?

**[00:45]** Esses dados são enviados, os dados de pagamento são enviados, os dados de pagamento para uma gateway e a gateway, no final das contas, ela pode gerar um evento. Qual o evento? A assinatura, o pagamento realizado e o pagamento aprovado. Essa assinatura é que os gateways têm sistemas de recorrência, então estou partindo desse princípio, mas você poderia colocar aqui assinatura, pagamento aprovado, pagamento rejeitado e baseado quando isso acontece, eu posso ter aqui assinatura confirmada, por exemplo, aprovada ou alguma coisa desse tipo. Agora, o grande ponto, de uma forma ou de outra, você pensar aqui, é que quem iniciou esse cara aqui, no final das contas, foi esse evento.

**[01:35]** Então, esse evento, no final das contas, ele é um trigger, ele é um gatilho para que uma policy comece a ser executada. E você vai perceber que diversas policies elas vão poder acontecer. Então, o grande ponto aqui, para você se ligar, é o seguinte, entenda essa ideia de policies. Se você entender para que realmente isso funciona, como é que essa parada vai funcionar e etc, vai fazer cada vez mais sentido. Eu espero, eu acredito que assim, de forma geral, não tenha muito segredo, mas ainda assim é super importante você entender essa dinâmica de como que a gente está trabalhando. Maravilha? Então, é isso aí, a gente se vê no nosso próximo vídeo.

---

← [Pontos de decisão e policies](../m01-event-storming/f320-m01-a05-pontos-de-decisao-e-policies.md) · [Definição de cronologia](../m01-event-storming/f320-m01-a07-definicao-de-cronologia.md) →
