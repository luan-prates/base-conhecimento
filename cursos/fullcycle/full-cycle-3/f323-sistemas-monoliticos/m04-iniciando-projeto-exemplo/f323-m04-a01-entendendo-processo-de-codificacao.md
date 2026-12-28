---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Iniciando projeto exemplo"
aula: 1
titulo: "Entendendo processo de codificação"
duracao: "03:37"
status: transcrita
conteudo_id: 8496
video_id: "fb7e96ec-6c43-43e2-a18e-4b2972d250b5"
temas: []
---

# Entendendo processo de codificação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Iniciando projeto exemplo](f323-m04-iniciando-projeto-exemplo.md)

← [Comunicação interna vs externa](../m03-estrutura-do-projeto/f323-m03-a05-comunicacao-interna-vs-externa.md) · [Criando pacote shared](../m04-iniciando-projeto-exemplo/f323-m04-a02-criando-pacote-shared.md) →

## Transcrição

**[00:00]** Bom, pessoal, nesse capítulo a gente vai começar a integrar toda essa parada, legal? E pra isso eu quero mostrar pra vocês algumas regras do jogo pra que nós possamos alinhar as expectativas sobre tudo que a gente vai desenvolver daqui pra frente, beleza? Primeira coisa que eu vou falar aqui pra vocês, 1. Nós utilizaremos conceitos de Clean Architecture, basicamente nós vamos seguir nessa linha que a gente já estava seguindo em relação a essa parte de Clean Architecture. Obviamente também nós utilizaremos diversos patterns que normalmente a gente vê também no Domain Driven Design. Por outro lado, o que eu quero deixar muito claro aqui nesse módulo?

**[00:50]** Nesse módulo eu não vou focar em algumas coisas na parte da codificação. E o porquê que eu estou dizendo isso? Porque o meu objetivo aqui, nesse capítulo, é o que? É mostrar como que eu consigo criar módulos nos sistemas monolíticos e fazer com que esses módulos possam se comunicar de uma forma mais desacoplada possível. Logo, eu não vou adicionar validações, não vou trabalhar com eventos nesse caso, não vou trabalhar com Notification Pattern, então eu não vou trabalhar com praticamente nada. Grande parte, inclusive, das nossas entidades, elas vão ser anêmicas mesmo. Por quê? Porque o meu foco aqui não está nas regras de negócio, tá?

**[01:38]** Tá no que? Em mostrar essa dinâmica de comunicação e só, legal? Então, uma vez que você consiga entender o propósito do que a gente está criando aqui, vai ficar muito mais fácil de você entender esse processo de comunicação. Por outro lado, obviamente, eu espero que você consiga entender que a gente não vai fazer todos esses outros pontos que eu acabei de falar, porque senão nós ficaríamos no final das contas desenvolvendo muito mais, muito mais, muito mais código, simplesmente para mostrar a comunicação. Sendo que esses pontos, esses códigos de Notification, de validação, de eventos e todos esses tipos de coisa, a gente já viu nos módulos anteriores.

**[02:27]** Então por favor, eu queria que você tivesse esse bom senso somente para a gente ficar aqui na mesma página, legal? Bom, o que a gente vai começar? Por onde nós começaremos toda essa história? Nós vamos trabalhar aqui com TypeScript e o nosso primeiro ponto é fazer esse cara aqui, Product ADM. No que esse cara, o que esse módulo vai ter? Ele vai ter a possibilidade de a gente adicionar novos produtos e a possibilidade de a gente checar quanto desse produto a gente tem em estoque. Somente isso, legal? Somente isso nesse momento. Então é isso que esse módulo vai fazer aqui para a gente.

**[03:14]** Depois disso a gente vai seguir para os outros módulos também. Por outro lado, como eu disse para você, é importante a gente entender esse mecanismo, entender como é que a gente pode, uma sugestão aqui de como que a gente pode organizar essa façade, inclusive para facilitar um pouco mais as nossas vidas, beleza? Então no nosso próximo vídeo a gente vai começar a codificar para que nós consigamos chegar nesses objetivos. Maravilha? Então, um grande abraço para você e até o nosso próximo vídeo para a gente colocar a mão na massa.

---

← [Comunicação interna vs externa](../m03-estrutura-do-projeto/f323-m03-a05-comunicacao-interna-vs-externa.md) · [Criando pacote shared](../m04-iniciando-projeto-exemplo/f323-m04-a02-criando-pacote-shared.md) →
