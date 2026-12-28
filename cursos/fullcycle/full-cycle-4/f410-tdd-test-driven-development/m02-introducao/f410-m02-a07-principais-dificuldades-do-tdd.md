---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 7
titulo: "Principais dificuldades do TDD"
duracao: "08:07"
status: transcrita
conteudo_id: 14880
video_id: "b670725a-a2ab-4098-827f-8a2bd2d4c45b"
temas: []
---

# Principais dificuldades do TDD

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Test driven development](../m02-introducao/f410-m02-a06-test-driven-development.md) · [Por onde comecar](../m02-introducao/f410-m02-a08-por-onde-comecar.md) →

## Transcrição

**[00:00]** bom pessoal, no vídeo anterior eu tinha trazido, introduzido isso rapidamente aqui pra vocês sobre esse processo de trabalho e esse processo de trabalho depois que você entende ele é simples mas a curva de aprendizagem desse cara pode ser difícil porque simplesmente você vai fazer algo ao contrário curva de aprendizagem desse cara pode ser difícil. Porque simplesmente você vai fazer algo ao contrário. É como se você fosse dirigir um carro dando ré. Ok? E eu acho que a maioria das pessoas que não conseguem trabalhar com TDD até hoje é porque elas não entenderam a ideia de como que isso funciona e elas também não quiseram se dar abertura pra conseguir fazer isso. Porque se você perceber, é mais fácil do que você imagina.

**[01:00]** Nosso maior problema como desenvolvedor é que a gente já quer sair criando código. A gente já quer sair criando código, a gente já quer sair fazendo, mas na maioria das vezes a gente não sabe o que a gente quer sair fazendo. Você não tem claramente o que precisa ser desenvolvido. E quando você não tem claramente aquilo que precisa ser desenvolvido, você não consegue criar teste. Afinal, eu vou testar o quê se eu não sei o que eu vou fazer? afinal, eu vou testar o quê? Se eu não sei o que eu vou fazer. Então, quando você trabalha com TDD, ele te obriga a pensar mais. Então, parece que você nem começou o software, o software ainda não está fazendo nada e você já teve aquele desgaste mental para tentar iniciar a criação do software. E é por isso que existem diversos desafios, tá?

**[01:48]** E dificuldades que muitos devs têm aí com o TDD, e eu sou um deles, já passei por isso, e eu espero, com a experiência que eu tive durante muitos anos trabalhando com o TDD, eu consiga te ajudar nesse processo, tá? Tudo que eu tô colocando aqui pra vocês é o que eu já passei, inclusive, tá? E a primeira pergunta é, por onde que eu começo? Eu vou criar um software, o que que eu faço? Eu crio um arquivo? Eu dou um npm init? Eu dou um gomod init? Eu crio um novo projeto no Spring? O que que eu faço? Começa por aí. Outra dúvida. Qual tipo de teste que eu vou escrever? Eu já faço um teste de integração, um teste unitário, um teste end-to-end.

**[02:37]** Como que eu escrevo esse teste de algo que não existe? Outro ponto. Eu já falei os dois na realidade, né? Qual teste escrever, ou seja, o teste em específico, e esse teste específico, qual tipo que ele é, né? Tem essa ponto. A outra coisa também que traz aqui muita questão é, cara, eu sinto que eu sou mais improdutivo utilizando o TDD do que quando eu estou programando normalmente, tá? Ou seja, não vai demorar muito para criar o teste antes, para depois fazer passar? E aí que depende, tá? Às vezes pode demorar mais e às vezes pode demorar menos.

**[03:24]** Você vai perceber que tudo depende da clareza que você tem do que você vai desenvolver e da forma como você pensa. O que eu posso dizer para vocês, pessoal, é que o Test Driven Development, pelo menos para mim, ele me deixou um desenvolvedor melhor. Porque eu era aquele desenvolvedor que saía fazendo. Eu nem lembrava direito as especificações. Eu sabia que ia ter que ter um negócio de usuário, um cadastro de usuário, o que que eu fazia? Eu fazia um crew de usuário. Aí eu ia ver o que tinha naquele usuário de regra, aí eu ia alterando o que eu ia fazendo pra depois eu ir ajustando pra daí o software ir ficando pronto. Eu acho que muita gente faz isso. Você não fica olhando especificação por especificação, você já sai fazendo e nessa ir fazendo você vai reajustando, vai mudando, vai mexendo e vai para frente, vai para trás.

**[04:19]** E se você perceber o tempo que você gastou com isso, às vezes ele é muito maior do que você ter tido essa clareza e pensado antes de sair desenvolvendo. Normalmente, tá, eu faço a seguinte comparação. Eu não sei se em algum momento você já parou no trânsito, tá, e você tá ali num engarrafamento total, e daí sempre tem aquela história, você tá parado, nérafamento total. E daí sempre tem aquela história. Você tá parado, né? E daí tem as faixas ali do seu lado, né? Ou seja, tem uma faixa da direita, uma da esquerda. E parece que os outros carros sempre tão andando mais que você. Né? E eu já fiz várias vezes essa experiência. Eu falava assim, não, eu vou trocar de faixa.

**[05:04]** Essa tá andando mais rápido aí de repente a faixa do meio que eu tava parecia que tava andando mais rápido na realidade, eu tava ali vendo dois contra um sempre ia ter carro andando mais do que eu, porque tinham duas faixas contra a minha ou não sei se você já viu aquelas brincadeiras que mostram eu na fila do banco fila está grande, daí eu mudo de fila, daí a fila que eu vou diminuiu, daí eu volto para a fila, outra diminuiu. O que acontece com isso, pessoal? A gente sempre tem a impressão de quando a gente fica parado, pensando, a gente não está trabalhando. Quando eu estou pensando no teste que eu vou escrever, quando eu estou elaborando o teste que eu vou escrever, a impressão que eu tenho é que eu estou parado no trânsito. E as pessoas que estão do meu lado, que não estão trabalhando com TDD, elas já estão desenvolvendo.

**[05:57]** E, de fato, elas estão. Mas, na maioria das vezes, elas estão desenvolvendo um monte de coisa errada ou, para não dizer que é errado, elas estão desenvolvendo um monte de coisa que elas vão ter que refazer o tempo todo pra chegar naquilo que você tava querendo fazer. Então quando você tá pensando e escrevendo seus primeiros testes primeiro, você vai tá parado. E esse momento é aquele momento que gera ansiedade, que você tem a impressão que você não tá trabalhando. Mas você tá. A única diferença é que você é um sniper nesse caso. Você mira num alvo extremamente específico e acerta. As outras pessoas saem atirando pra tudo quanto é lado e uma hora acerta. Entendeu? Então você vai ser muito mais preciso. Tá? Agora o ponto é o seguinte, por que não fazer o código e ir cobrindo com os testes? Não é mais simples?

**[06:48]** Dependendo da situação, é. Às vezes eu posso, sim, ir fazendo o código e cobrindo os testes. Ou seja, eu vou ter os testes e eu vou desenvolvendo o meu código. E, às vezes, eu faço isso. Wesley, mas você estava falando bem do TDD até agora e agora você tá falando que você não trabalha com TDD? Eu vou trazer isso num contexto pra vocês um pouco mais pro final, tá? Mas saiba que nem sempre você vai precisar usar o TDD, beleza? E outro desafio é, eu fico perdido, eu prefiro do outro jeito. Ah, não sei, realmente fiquei parado, não saí do lugar, meu dia foi improdutivo. Duas coisas aí que eu quero trazer aqui pra você. Sim, no início você vai ficar perdido, no início vai demorar mais e depois você vai ser muito rápido e normalmente mais rápido que a média dos desenvolvedores, tá?

**[07:38]** Mas sim, tudo tem uma curva de aprendizagem e eu não vou dizer pra você que não existe, porque existe porque muda a forma de você pensar em desenvolver software e qualquer coisa que mude esse seu pensamento vai fazer sem dúvidas com que no início você demore um pouco mais próximo vídeo eu quero falar desse slide aqui, dessa imagem aqui que o Martin Fowler fez vamos nessa

---

← [Test driven development](../m02-introducao/f410-m02-a06-test-driven-development.md) · [Por onde comecar](../m02-introducao/f410-m02-a08-por-onde-comecar.md) →
