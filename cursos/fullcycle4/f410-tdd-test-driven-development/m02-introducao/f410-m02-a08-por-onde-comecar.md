---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Introdução"
aula: 8
titulo: "Por onde comecar"
duracao: "05:31"
status: transcrita
conteudo_id: 14881
video_id: "377a3c55-f93f-48fa-86e4-dd4a3a1d276c"
temas: []
---

# Por onde comecar

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Introdução](f410-m02-introducao.md)

← [Principais dificuldades do TDD](../m02-introducao/f410-m02-a07-principais-dificuldades-do-tdd.md) · [Leis e Padrões](../m02-introducao/f410-m02-a09-leis-e-padroes.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou aqui sobre as dificuldades que a gente tinha para trabalhar com o TDD. A gente falou um pouco sobre aquele processo de Red, Green e Refactor. Mas tem um artigo do Martin Fowler, é um artigo extremamente curto na realidade, é um post de um blog bem curto tá, mas que tem uma imagem interessante, e essa imagem muda tudo, e por que que essa imagem ela muda tudo? Porque todo mundo que tá falando em TDD em Test Driven Development o que que eles acabam fazendo? Eles pensam naquele círculo.

**[00:47]** Red, green, refactor. Faço o teste, faço o teste passar e refatório. Por que há dificuldade de trabalhar com o TDD? Porque você não tem, na maioria das vezes, uma listinha clara dos test cases que você tem que fazer. Então, se você não sabe o que você tem que testar, você não consegue escrever o teste. Mas para você saber escrever o teste e conseguir, você tem que saber o que você vai fazer. E para você saber o que você vai ter que fazer, você precisa de uma lista de test cases. Você precisa de uma lista de coisas que você quer implementar no sistema. Então, a dica que eu dou aqui pra você é a dica de ouro que muda o jogo pode parecer uma coisa muito boba tá pessoal, mas na hora de você criar um software as suas features, o que for faça uma listinha com checkbox com tudo que você quer que o software faça eu preciso criar um usuário.

**[01:47]** Esse usuário precisa ter essas validações. O usuário precisa fazer isso. O usuário precisa fazer aquilo. O usuário precisa ter uma senha. A senha do usuário precisa ter oito caracteres. E etc. Você cria esses test cases, essa lista de coisas que você precisa implementar. Quando você tem essa listona clara pra você, aí o jogo muda. Por quê? Você fala, deixa eu pegar o item número um, crio o teste, faço passar, refatório. Vou pro próximo item, escrevo o teste, passo, refatório. Tá? Por que que muita gente, quando vai trabalhar com TDD, fica perdido? Porque ele não tem uma listinha. É simples assim, tá? Cria uma lista do que você quer que o software faça.

**[02:37]** Quando você tá criando essa lista, você cada vez vai tendo inclusive mais clareza se o que você vai fazer vai cumprir os requisitos. Lembra quando eu falei que o Cantback tinha o grande ponto de cumprir os requisitos do usuário? Quando você escreve o teste antes, significa que você está falando o requisito antes para daí criar o código. O problema é que quando você cria o código antes, você cria o código e depois vê se o requisito bate com o código. Agora, se você já escreve o requisito que o software precisa naquele momento o seu software simplesmente vai ter que passar naquele requisito tá então a melhor técnica a melhor forma que eu vejo pra você trabalhar com o teste de venda e vela o cliente é que um check list tudo que precisa ter para ser você trabalhar com Test Driven Development, é, crie um checklist.

**[03:26]** Tudo que precisa ter para ser implementado naquela funcionalidade, naquele recurso. Com todos os detalhes que você precisa. Vai ter que estar a validação? O que vai ter que validar? Por quê? Qual é a regra de negócio? Como é que isso vai funcionar? Fiz isso aí? Tenho essa listinha bonitinha comigo? Perfeito. Agora, Fiz isso aí? Tenho essa listinha bonitinha comigo? Perfeito. Agora eu vou sair implementando uma por uma. E aí você não vai ficar parado no trânsito, porque no final das contas, você vai estar escrevendo, no final das contas, a especificação do seu software. E é essa especificação do seu software que vai virar testes, é a própria documentação do seu software. Eu não estou dizendo, pelo amor de Deus, que você não precisa gerar docs do seu software pra outras pessoas olharem, pra trazer essa clareza toda e etc. Não, tá?

**[04:16]** Mas, e sim, toda vez que você olha um teste, se o teste tá com um nome decente, com uma clareza decente, aquele teste, ele tá documentando e garantindo o que aquele software faz. Então, esse é o ponto. A documentação de um software, quando você trabalha com o teste de development, ela é viva. Por quê? Porque para cada mudança de especificação do software, o teste tem que ser alterado antes para fazer o software parar de passar, para daí você fazer ele passar, para você refatorar. Então, não tem como você ter um software que teve mudança e que essa especificação da mudança não está explícita num teste. Mudou a especificação, mudou o teste, daí mudou o código.

**[05:03]** Fechou? Então, essa é a ideia, galera a listinha é a forma mais simples de você conseguir trabalhar com o TDD todo mundo que eu vejo que trabalha com o TDD e quer começar e fica perdido é porque ele abre um arquivo novo por onde que eu começo a testar e daí ferrou mesmo então, cria um teste todos os testes que você quer, o que eles vão fazer e daí começa a implementar. Fechou? Então é isso aí, galera.

---

← [Principais dificuldades do TDD](../m02-introducao/f410-m02-a07-principais-dificuldades-do-tdd.md) · [Leis e Padrões](../m02-introducao/f410-m02-a09-leis-e-padroes.md) →
