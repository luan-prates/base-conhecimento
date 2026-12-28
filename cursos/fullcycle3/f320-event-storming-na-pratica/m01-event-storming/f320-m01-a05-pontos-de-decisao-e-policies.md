---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Event Storming na Prática"
modulo: "Event Storming"
aula: 5
titulo: "Pontos de decisão e policies"
duracao: "04:02"
status: transcrita
conteudo_id: 7879
video_id: "937103b1-e9b0-4301-9454-f4f143b3cd02"
temas: []
---

# Pontos de decisão e policies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Event Storming na Prática](../f320-event-storming-na-pratica.md) › [Event Storming](f320-m01-event-storming.md)

← [Entendendo eventos e comandos na prática](../m01-event-storming/f320-m01-a04-entendendo-eventos-e-comandos-na-pratica.md) · [Exemplo de Policy no projeto](../m01-event-storming/f320-m01-a06-exemplo-de-policy-no-projeto.md) →

## Transcrição revisada pela plataforma

Bom pessoal, agora que entendemos essa base de comando, o ator e também o domain event que é gerado, o que vamos fazer no final das contas? Nós vamos para o nosso próximo passo, que é o seguinte: tomada de decisão. O que é que isso faz no final das contas? Muitas vezes precisamos tomar uma decisão, e para tomarmos a decisão precisamos de dados. Às vezes esses dados estão em um banco de dados, às vezes podem estar em uma fila, às vezes esses dados podem estar em uma API, para o sistema aqui, para o event storming, tanto faz. Por quê? Porque esses dados, de onde ele vai buscar, simplesmente é uma informação que sabemos que precisamos, mas não estamos querendo pensar nesse momento onde necessariamente esse dado é tomado. Por quê? Porque onde esse dado está, o detalhe, isso é complexidade acidental, não é complexidade de negócio, e o event storming e o Domain Driven Design, a grande ideia é resolver problema no coração do software, onde o coração do software é complexidade de negócio, então essa é a ideia. Portanto, podemos ter momentos em que vamos tomar uma decisão e essa decisão pode ser baseada em um modelo de dados, e é esse o grande ponto que precisamos. Assim, eventualmente, no nosso sistema, vamos ter momentos que teremos um post-it verde, que vamos pegar esse dado, esse dado pode ser utilizado para uma decisão ou para fazer alguma comunicação entre áreas ou qualquer coisa desse tipo. 

 

Um outro ponto importante aqui e que você, de forma geral, vai ver e isso acontece bastante, é algo que chamamos de policy ou uma política. Basicamente, o que você vai ter que pensar é a política, ela é sempre algo que acontece através de um gatilho, quando algo acontecer, faz isso. Por exemplo: quando eu criar um vídeo, envia um e-mail. Então, muitas vezes essas políticas podem ser algo totalmente automatizadas, ou seja, quando acontecer isso, envia um e-mail. Mas esse e-mail que é enviado, pode ser tanto enviado automático pelo sistema ou pode ser feito diretamente, manualmente pelo usuário final. O grande ponto é que a política acontece quando algo é feito, assim, toda vez que você perguntar, acontece, quando fizer isso, algo acontece. Você provavelmente vai precisar de uma policy, ela tem essa cor roxinha, meio clara, e a palavra chave ele coloca até em inglês, que é whenever, ou seja, ‘quando algo”, quando basicamente é isso que temos que pensar. Portanto, policy é algo que acontece a todo momento no sistema. Quando um evento X acontecer, vai fazer isso. Então, se você pensar dessa forma, é bem simples identificar quais são essas policies. E um outro ponto, eu não quero chegar nessa parte de agregado ainda, eu vou pensar aqui nessa parte de policies. No próximo vídeo vamos navegar um pouco em relação a quando podemos trabalhar com essas policies e depois vamos seguindo. Maravilha! É isso aí galera, vamos que vamos!

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente entendeu essa base de comando, o ator e também o domênio evento que é gerado, o que que a gente vai fazer no final das contas? Nós vamos chegar aí e a gente vai para o nosso próximo passo, que é o seguinte, tomada de decisão. O que que isso faz no final das contas? Muitas vezes a gente precisa tomar uma decisão e para a gente tomar a decisão a gente precisa de dados. Às vezes esses dados estão num banco de dados, às vezes esses dados podem estar numa fila, às vezes esses dados podem estar numa API. Tanto faz para o sistema aqui, para o event storming, tanto faz. Por quê?

**[00:47]** Porque esses dados de onde ele vai buscar simplesmente é uma informação que a gente sabe que a gente precisa, mas a gente não está querendo pensar nesse momento aonde necessariamente esse dado é tomado. Por quê? Porque aonde esse dado está, o detalhe, isso aí é complexidade acidental, não é complexidade de negócio. E o event storming e o Domain Driven Design, a grande sacada é resolver problema no coração do software, onde o coração do software é complexidade de negócio. Então essa que é a ideia aqui pra gente. Então a gente pode ter momento que a gente vai tomar uma decisão e essa decisão ela pode ser baseado no modelo de dados.

**[01:33]** Então esse aí que é o nosso grande ponto aí que a gente precisa. Então eventualmente aí no nosso sistema a gente vai ter momentos que a gente vai ter um post-it verde, que a gente vai pegar esse dado, esse dado pode ser utilizado para uma decisão ou para fazer alguma comunicação entre áreas ou qualquer coisa desse tipo. Legal? Um outro ponto importante aqui e que você de forma geral vai ver, e isso aí acontece bastante, é algo que a gente chama de policy, ou uma política. Basicamente o que você vai ter que pensar é a política, ela é sempre basicamente algo que acontece através de um gatilho.

**[02:21]** Quando algo acontecer faz isso. Por exemplo, quando eu criar um vídeo envia um e-mail. Então muitas vezes essas políticas elas podem ser algo totalmente automatizados, ou seja, quando acontecer isso envia um e-mail, mas esse e-mail que é enviado ele pode ser tanto enviado automático pelo sistema, ou pode ser feito diretamente, manualmente pelo usuário final. O grande ponto é que a política ela acontece quando algo é feito. Então toda vez que você perguntar acontece, quando fizer isso algo acontece, você provavelmente vai precisar de uma policy. Ela tem essa cor meio roxinha, meio clara, e a palavra-chave ele coloca até inglês que é whenever, ou seja, quando algo, quando basicamente é isso que a gente tem que pensar. Então policy é algo que acontece a todo momento no sistema. Quando um evento X acontecer vai fazer isso. Então se você pensar dessa forma é bem simples de forma geral identificar quais são essas policies. E um outro ponto, eu não quero chegar nessa parte de agregado ainda, eu vou pensar aqui nessa parte de policies ainda. No próximo vídeo a gente vai navegar um pouco em relação a quando que a gente pode trabalhar com essas policies, e depois a gente vai seguindo aí. Maravilha? Então é isso aí galera, vamos que vamos!

---

← [Entendendo eventos e comandos na prática](../m01-event-storming/f320-m01-a04-entendendo-eventos-e-comandos-na-pratica.md) · [Exemplo de Policy no projeto](../m01-event-storming/f320-m01-a06-exemplo-de-policy-no-projeto.md) →
