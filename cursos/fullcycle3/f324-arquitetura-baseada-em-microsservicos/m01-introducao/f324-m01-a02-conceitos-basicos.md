---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Introdução"
aula: 2
titulo: "Conceitos básicos"
duracao: "09:31"
status: transcrita
conteudo_id: 9016
video_id: "a98a157f-8886-44fd-a285-fcd28741104c"
temas: []
---

# Conceitos básicos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Introdução](f324-m01-introducao.md)

← [Introdução](../m01-introducao/f324-m01-a01-introducao.md) · [Microsserviços vs Monolíticos](../m01-introducao/f324-m01-a03-microsservicos-vs-monoliticos.md) →

## Transcrição

**[00:00]** Bom pessoal, nesse vídeo aqui a gente vai iniciar entendendo alguns conceitos básicos aqui sobre os microserviços. Então não adianta a gente querer sair desenvolvendo sistemas, fazer um monte de coisa sem entender o básico. Normalmente é o que eu falo, a maioria dos desenvolvedores, desenvolvedoras, eles estão sofrendo muito com a falta de conceitos, fundamentos, e é aí que o bicho pega quando a gente vai trabalhar com arquitetura baseada em microserviços. Então a primeira coisa que a gente tem que entender é ter uma nota mental basicamente sobre o que são microserviços. Então o primeiro ponto da nossa nota mental aqui é o seguinte, que microserviços são aplicações comuns, e isso aí é um ponto importantíssimo aqui para a gente entender.

**[01:01]** Microserviços são aplicações comuns. Então assim, tem gente que pensa, nossa, o que é um microserviço, o nome é bonito, é isso e é aquilo. Galera, o seguinte, microserviço é uma aplicação como outra qualquer. Ela não tem nada demais no aspecto, vamos dizer, de código, de linguagem, de programação. Você pode utilizar a linguagem que você quiser, você pode fazer o que você quiser quando a gente está trabalhando com microserviços. Por outro lado, nem tudo é uma caixinha, nem tudo pode ser colocado na mesma caixinha. Quando a gente está falando em microserviços, por quê? Porque normalmente eles têm os objetivos bem definidos.

**[01:52]** E esse aqui é um dos pontos que diferencia bastante quando a gente está trabalhando com microserviços. Por que eu estou dizendo isso? Porque quando a gente trabalha com sistemas monolíticos, normalmente esses sistemas têm diversas responsabilidades. E você vai perceber que os microserviços, por essência, eles têm objetivos bem definidos. O grande ponto que você tem que se ligar também e que a gente não pode deixar de falar é o seguinte, ter objetivos bem definidos não significa ser uma aplicação extremamente pequenininha com 10 métodos contadinhos. Não. Por que eu digo isso? Porque toda vez que a gente vai trabalhar com microserviços, a gente está falando de um processo e um nível de evolução.

**[02:45]** Então conforme a banda toca, vamos dizer assim, conforme as soluções, as empresas vão crescendo nas suas soluções, os microserviços tendem a começar a ficar uma aplicação maior. E quando isso começa a acontecer, a gente começa a perceber que os objetivos extremamente bem definidos começam a quebrar. E aí, a partir daí, é quando a gente faz com que um microserviço que era pequeno e enxuto com objetivo bem definido, ele se quebre e se torne, por exemplo, mais dois, mais três microserviços. Então entenda, você vai perceber que tudo tem um nível de maturidade, um nível de maturação. Conforme você vai desenvolvendo o sistema, você vai descobrindo se você fez a decisão mais correta para criar aquele microserviço daquela forma.

**[03:41]** Eu acho muito difícil nos dias de hoje todo mundo sair e ter ali uma precisão cirúrgica do tamanho do escopo de cada coisa. Você é desenvolvedor, você é desenvolvedora, você sabe que isso na realidade não existe. Conforme o projeto vai andando, tudo aí vai ficando, como que eu posso dizer assim, mais claro. Beleza? Um outro ponto super interessante aqui, quando a gente vai falar sobre microserviços, é o seguinte, ele normalmente faz parte de um ecossistema. Como assim faz parte de um ecossistema? Porque não tem sentido você criar um microserviço que ele vai ficar isolado, que ele não se comunica e que ele vive ali naquela ilha dele.

**[04:35]** Se isso acontece, você não está nem trabalhando necessariamente com arquitetura baseada em microserviços. Então você vai perceber que quando você está trabalhando com microserviços, esses microserviços normalmente tendem a cumprir ou participar de um contexto, de um domínio muito claro ali da sua aplicação. Se você percebe que aquela aplicação que você criou não faz parte do restante das soluções que você está criando, basicamente o que você tem provavelmente é um sistema monolítico pequeno que está distribuído ali para a gente. Então isso aí é um ponto importantíssimo para você entender também.

**[05:21]** Outro ponto importante para você ter como nota mental sempre quando a gente falar sobre microserviços, eles são independentes ou autônomos. O que isso significa? Então é fácil, essa parte aqui é a parte mais desafiadora quando a gente está trabalhando com microserviços. Por que eu estou dizendo isso? Normalmente quando a gente trabalha ali em uma arquitetura baseada em microserviços, a gente tende a fazer com que esse microserviço se comunique, e nesse processo de comunicação a gente acaba gerando uma série de dependências.

**[06:10]** E essas dependências aí de forma geral fazem com que esse microserviço não consiga sobreviver sozinho. Significa que se um outro microserviço cair, que ele depende, esse microserviço simplesmente vai cair junto, porque ele não consegue realizar as operações. E isso aí a gente acaba gerando dependências. Então por essência, esses microserviços têm que ser independentes. O que isso significa? Que se todos os microserviços ao redor dele caírem, ele ainda fica de pé e ele ainda consegue fazer o trabalho dele.

**[06:55]** Obviamente ele vai fazer o trabalho dele de forma mais limitada pelo fato dos outros microserviços terem caído, mas de forma geral ele não vai cair junto. Ele vai fazer o serviço dele e ele vai ter que ter políticas de fallback, a gente vai falar muito também aqui sobre resiliência. Então esse aí é um ponto extremamente importante para você ligar. E por último, e obviamente não menos importante, a gente acabou de tocar nesse assunto, eles se comunicam o tempo todo. Então o que acontece? Quando a gente está falando de microserviços especificamente, normalmente a gente está falando em sistemas, esses sistemas vão se comunicar.

**[07:49]** Às vezes essa comunicação não é direta, às vezes a chamada de um microserviço não cai em outros microserviços, às vezes a gente trabalha com esquemas de mensageiria, com message brokers e coisas desse tipo, mas de forma geral a gente sabe que a input de um sai na output de outro microserviço. Então esses microserviços acabam se comunicando. Novamente, o microserviço não se comunica, ele faz um trabalho ali, ele não faz parte de um ecossistema, normalmente esse cara é um sistema monolítico bem definido e que fica sozinho ali. Então esse é o nosso grande ponto. Microserviços são aplicações comuns, com objetivos definidos, eles fazem parte de um ecossistema, eles são independentes ou autônomos, eles se comunicam o tempo todo.

**[08:40]** E aqui, quando eu digo independentes e autônomos, eu esqueci de falar isso, é importante, eles têm normalmente, cada um o seu próprio banco de dados, ou seja, cada microserviço tem o seu próprio banco de dados, ele não compartilha banco de dados com outros microserviços. Ah, Wesley, eu tenho um monte de sistema pequenininho, mas eles compartilham, são microserviços? Sim, eles podem ser microserviços, mas que não estão num processo de maturação correto, vamos dizer, eles estão passando por uma transição de maturidade e está tudo ok, mas eventualmente você vai ter que fazer essa migração. Legal? Maravilha, galera! Então, passamos aí por um ponto importante e a gente vai continuar daqui pra frente.

**[09:29]** Um grande abraço e até mais!

---

← [Introdução](../m01-introducao/f324-m01-a01-introducao.md) · [Microsserviços vs Monolíticos](../m01-introducao/f324-m01-a03-microsservicos-vs-monoliticos.md) →
