---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Coreografia vs Orquestração"
aula: 2
titulo: "Como funciona a Coreografia"
duracao: "07:11"
status: transcrita
conteudo_id: 9181
video_id: "dfd121e6-a412-4af7-b935-b03fc405cdda"
temas: []
---

# Como funciona a Coreografia

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Coreografia vs Orquestração](f324-m05-coreografia-vs-orquestracao.md)

← [Coreografia e Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a01-coreografia-e-orquestracao.md) · [Dinâmica de Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a03-dinamica-de-orquestracao.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, como eu falei pra vocês, nesse capítulo ele não vai ser muito longo e também não tão aprofundado, porque a minha ideia aqui é que você entenda o conceito principal aqui quando a gente está falando sobre coreografia e orquestração de microserviços. Como assim Wesley? Vamos tentar entender alguns pontos aqui, eu vou copiar isso aqui, vou colar esse cara aqui embaixo e eu vou colocar assim ó, coreografia, legal? Então o que acontece, se a gente pensar quando as pessoas estão fazendo uma coreografia, cada pessoa tem uma parte nessa história e as coisas elas acabam acontecendo de forma cada vez mais descentralizadas.

**[00:55]** E quando a gente vai passar isso para microserviços, a gente vai mais ou menos nessa linha aqui, eu tenho o microserviço 1, vamos colocar ele aqui bem pequenininho, eu tenho o microserviço 1, eu tenho o microserviço 2, o 3, o 4, o 5, o 6, posso criar outros aqui, somente para a gente ter essa ideia. Então cada microserviço desse aqui, ele tem um papel dentro da nossa organização. Cada microserviço desse é um sistema independente, mas que quando eles estão trabalhando em conjunto, o que vai acontecer, a gente vai ter no final da história o nosso objetivo final, legal?

**[01:53]** Por outro lado, o que acontece, a grande beleza dos microserviços, de quando a gente está falando sobre coreografia, esses caras acabam se comunicando de forma independente. Como assim? Vamos imaginar que para o microserviço 1 conseguir responder uma chamada, ele tem que bater no microserviço 5, e o microserviço 5 para responder essa chamada, ele precisa bater no microserviço 7, e o 7 para responder essa chamada, ele precisa bater no 6, legal? Agora vamos imaginar que para o 4 responder uma chamada, ele tem que bater no 7, para o 7 responder uma chamada, ele tem que bater no 5, para o nosso 5 responder uma chamada, uma outra chamada, ele tem que bater no 2, legal?

**[02:51]** Para o 3 responder uma chamada, ele tem que bater no 2, para o 2 responder uma chamada, ele tem que bater no 6, e para o 1 responder uma outra chamada, ele tem que bater no 4. Então quando você começa a olhar essa loucura aqui de comunicação entre os nossos microserviços, você vai ver que as coisas acontecem organicamente, não foi o Wesley que combinou, não foi o fulano que combinou que a comunicação ia ser assim, o ponto é que os microserviços foram surgindo, e o que acontece no meio dessa história?

**[03:38]** Eu sei que o microserviço 4 tem o que eu preciso, eu chamo o 4, o 4 sabe que o 7 tem o que ele precisa, então ele chama o 7. Então não tem, vamos dizer aqui, um maestro falando como a comunicação deve acontecer, e obviamente num ecossistema com muitos microserviços, e com muito tráfego, e com muitas chamadas, o que você vai acabar percebendo é que essa comunicação vira insana. Existe algo, acredito que eu já falei, mas vamos falar novamente, que a gente chama de Estrela da Morte, ou Death Star, a Netflix veio muito com essa história de Estrela da Morte.

**[04:25]** O que é isso aí? Eu vou até digitar aqui no Google para você ver, Death Star, Netflix, e se você começar a pegar as imagens, você começa a pegar algumas imagens muito loucas como essas aqui, eu vou pegar essa aqui e até vou copiar aqui para a gente conseguir colar aqui do lado. O que é uma Estrela da Morte, uma Death Star aqui para a gente? Significa que cada pontinho desse é um microserviço se comunicando com outro, e isso aqui vira algo extremamente insano. Então é como se você, entre aspas, perdesse o controle de toda a comunicação da sua rede, porque a comunicação dela é tão forte, as chamadas acontecem de uma forma tão orgânica, que você começa a ter resultados como esse, como esse, como esse aqui.

**[05:35]** Então, olha só que interessante aqui, Amazon versus Netflix, então a gente sempre consegue entender e ter uma noção de como a coreografia dos microserviços acabam eventualmente gerando isso aqui. Obviamente, quanto mais chamadas dessa forma a gente tiver, quanto mais louco seja isso, mais difícil é administrar tudo. E obviamente existem técnicas para conseguir mitigar um pouco essa loucura aí, mas de uma forma ou de outra, quando a quantidade de trabalhar com microservices é tão grande, não tem muito o que você fazer.

**[06:23]** Eventualmente você vai chegar num cenário como esse, mas é importante você entender que grande parte dessas coisas acontecem porque está havendo uma coreografia entre os microserviços. Esse é o grande ponto, legal? Então tá entendido aí o conceito de coreografia em relação à parte de microserviços? Então esse aí é o nosso grande ponto. Então coreografia está aqui, no próximo vídeo a gente vai falar de um outro conceito que a gente vai falar de orquestração, legal? Então vamos nessa, até o nosso próximo vídeo.

---

← [Coreografia e Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a01-coreografia-e-orquestracao.md) · [Dinâmica de Orquestração](../m05-coreografia-vs-orquestracao/f324-m05-a03-dinamica-de-orquestracao.md) →
