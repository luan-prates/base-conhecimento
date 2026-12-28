---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Domain Driven Design"
modulo: "Domínios, subdomínios e contextos"
aula: 4
titulo: "Contexto e rei"
duracao: "04:56"
status: transcrita
conteudo_id: 7108
video_id: "1d3df89a-6428-4da5-b114-b814b3a97502"
temas: []
---

# Contexto e rei

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Domain Driven Design](../f318-domain-driven-design.md) › [Domínios, subdomínios e contextos](f318-m02-dominios-subdominios-e-contextos.md)

← [O que é um contexto delimitado](../m02-dominios-subdominios-e-contextos/f318-m02-a03-o-que-e-um-contexto-delimitado.md) · [Elementos transversais](../m02-dominios-subdominios-e-contextos/f318-m02-a05-elementos-transversais.md) →

## Transcrição revisada pela plataforma

Agora vamos falar sobre contexto. Nós falamos sobre linguagem, falamos sobre a modelagem, mas vamos entender de uma forma um pouco mais clara o que queremos dizer sempre com contexto, e quando estamos falando em entender o que é, o contexto vai ficar mais fácil para você entender como esses limites se dão através da linguagem.

 

Então, vamos entender isso. Uma regra que sempre falamos é que contexto é rei. Isso significa que o contexto sempre vai determinar qual área da empresa estamos trabalhando, qual o tipo de problema estamos tentando resolver e que essencialmente, a linguagem que está sendo utilizada naquele contexto tem significados diferentes. Vamos imaginar o seguinte: eu tenho dois contextos delimitados aqui e esses contextos delimitados tem algo no meio que estamos modelando. E o que é? Ticket, e como eu sei que o contexto é rei? Um subdomínio que estamos trabalhando, é venda de ingresso e dentro da venda de ingresso, eu tenho o meu Ticket. Portanto, obviamente eu tenho que vender meu ticket, emitir o ticket para o evento e tudo mais. Em contrapartida, olha dentro de qual contexto aquele ticket está envolvido do outro lado, está em suporte ao cliente. Assim, quando eu tenho duas palavras iguais, mas que estão representando, significando, coisas diferentes, é claramente que você está em um contexto delimitado diferente. Logo, eu tenho um ticket com dois significados totalmente diferentes, então, está claro aqui para a gente que em um, estamos querendo falar de ticket da venda do ingresso e o outro, do ticket do suporte, mas ambos são tickets. Agora, eu quero que você imagine que está em um sistema monolítico que você está digitando ou que está desenvolvendo, você tem o ticket e vai criar a entidade ticket. Você tem ticket da venda de ingressos e o ticket do suporte ao cliente, você vai ter que criar entidades diferentes, fazer uma separação, modularizar o sistema, criar área diferente do sistema, conseguir adaptar, porque o seu sistema tem que trabalhar baseado em contextos, pois, se ele não tiver, você vai ter uma entidade chamada ticket, que tem pontos extremamente diferentes.

 

Portanto, o contexto sempre vai ser rei. Logo, quando você tem a mesma palavra com um significado diferente, provavelmente você está em um contexto diferente. Agora, tem outra coisa também. Quando eu tenho duas palavras diferentes, mas que significam a mesma coisa, provavelmente eu também estou em um contexto diferente. Vamos imaginar a história da francesinha do banco, vamos imaginar que a área da contabilidade do banco utiliza um relatório de boletos pagos e a área dos bancários que estão na agência, chamam isso de francesinhas, mas os dois representam a mesma coisa. Provavelmente eles estão em contextos diferentes, e isso é um ponto super importante de você conseguir entender. E olha só que interessante para a gente, eu tenho o suporte ao cliente, eu tenho as vendas de ingresso e em algum momento eles têm uma relação. E é isso que nós vamos ver no próximo vídeo e entender como eles acabam se conversando em algum momento. Então, vamos falar sobre isso, porque esse assunto também é super importante para você entender essas intersecções. Vamos lá!

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai falar sobre contexto, né? A gente falou sobre linguagem, a gente falou sobre a modelagem, mas vamos entender de uma forma um pouco mais clara o que a gente quer dizer sempre com o contexto. E quando a gente está falando e entender o que é o contexto, vai ficar mais fácil para você entender como que esses limites eles se dão através da linguagem, tá? Então vamos entender essa parada aí. Uma regra que a gente sempre fala é que contexto é rei. O que isso significa? Que o contexto ele sempre vai determinar qual área da empresa a gente está trabalhando, qual tipo de problema que a gente está tentando resolver e que essencialmente a linguagem que está sendo utilizada naquele contexto tem significados diferentes, legal? Então vamos imaginar o seguinte, olha, eu tenho dois contextos delimitados aqui, legal? E esses contextos delimitados ele tem um camarada aí no meio que a gente está modelando, legal? E o que é ticket, legal? E como que eu sei que o contexto é rei?

**[01:16]** Olha só que interessante, um subdomínio que a gente está trabalhando aqui é venda de ingresso e dentro da venda de ingresso o que eu tenho aí dentro? Eu tenho o meu ticket, então obviamente eu tenho que vender meu ticket, emitir o ticket, ir para os caras, para o evento e tudo mais. Por outro lado, olha só que interessante dentro de qual contexto no outro lado aquele ticket está envolvido, está em suporte ao cliente, olha só que interessante. Então quando eu tenho duas palavras iguais, preste bem atenção nisso, se eu tenho duas palavras que são iguais ali, mas que estão representando, significando coisas diferentes, é claramente que você está em um contexto delimitado diferente, você está num contexto diferente.

**[02:10]** Então eu tenho ticket com dois significados totalmente diferentes, então está claro aqui pra gente que uma gente está querendo falar de ticket da venda do ingresso, outra o ticket de suporte, mas ambos são tickets. Agora eu quero que você imagine que você está num sistema monolítico que você está digitando, ok? Que você está digitando ou que você está desenvolvendo e daí você tem o ticket e daí você vai criar a entidade ticket. E daí o que acontece? Você tem ticket da venda do ingresso e o ticket do suporte ao cliente, você vai ter que criar entidades diferentes, você vai ter que fazer uma separação, você vai ter que modularizar o sistema, você vai ter que criar em diferentes sistemas, você vai ter que conseguir adaptar, por quê? Porque o seu sistema ele tem que trabalhar baseado em contextos, porque se ele não tiver, você vai ter uma entidade chamada ticket que tem pontos extremamente diferentes, então o contexto sempre vai ser rei. Então olha só, quando eu tenho, presta bem atenção novamente, a mesma palavra com significado diferente, provavelmente você está num contexto diferente. Agora tem outra coisa também, quando eu tenho duas palavras diferentes, mas que significam a mesma coisa, ok? Provavelmente eu também estou num contexto diferente, ok? Então vamos imaginar a história da

**[03:50]** francesinha no banco, então vamos imaginar que a área da contabilidade do banco utiliza um relatório de boletos pagos, então ele vai lá, boletos pagos, legal? E a área dos bancários que estão ali na agência, ele chama isso de francesinha, mas os dois representam a mesma coisa, ok? Provavelmente esses caras estão em contextos diferentes, legal? Então isso aí é um ponto super importante você conseguir entender. E olha só que interessante aqui pra gente, eu tenho suporte ao cliente, eu tenho as vendas de ingresso e esses caras em algum momento tem uma relação, e é isso que a gente vai ver no próximo vídeo e entender como que esses caras acabam se conversando em algum momento. Então vamos lá, vamos falar sobre isso porque esse assunto e essa parte é super importante também pra você entender essas interseccões. Maravilha? Então vamos lá!

---

← [O que é um contexto delimitado](../m02-dominios-subdominios-e-contextos/f318-m02-a03-o-que-e-um-contexto-delimitado.md) · [Elementos transversais](../m02-dominios-subdominios-e-contextos/f318-m02-a05-elementos-transversais.md) →
