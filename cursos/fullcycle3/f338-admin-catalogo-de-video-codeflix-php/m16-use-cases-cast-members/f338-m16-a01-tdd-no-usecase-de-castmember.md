---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases cast members"
aula: 1
titulo: "TDD no usecase de castmember"
duracao: "06:40"
status: transcrita
conteudo_id: 8063
video_id: "6e628548-fbc8-4f9f-8c80-69460d186fee"
temas: []
---

# TDD no usecase de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases cast members](f338-m16-use-cases-cast-members.md)

← [Criar a interface do repositório do agregado de castmember](../m15-entity-cast-members/f338-m15-a07-criar-a-interface-do-repositorio-do-agregado-de.md) · [TDD e usecase de criação do castmember](../m16-use-cases-cast-members/f338-m16-a02-tdd-e-usecase-de-criacao-do-castmember.md) →

## Transcrição

**[00:00]** Então vamos criar aqui a nossa camada de use case onde nós vamos agora fazer a implementação, onde teremos a lógica aqui da toda a nossa manipulação da entidade de CastMember. Então vamos começar primeiramente pelos nossos testes. Posso criar o teste manual, posso utilizar o próprio Arson para criar para mim, aí fica o seu critério. Então deixa eu dar um CTRL J aqui, abrir meu terminal, making bash, coloco o comando PHP, item, make, dois pontos. Teste, e o meu teste vai ficar dentro do namespace. Volto aos outros aqui, dentro de unit, que eu vou passar depois o sudo xunit, use case, então vai ficar dentro de use case, dentro de CastMember, e eu vou criar primeiramente o nosso de create. Então vou criar aqui o nosso create, CastMember, use case, unit e teste. Esse unit é opcional, mas é importante para a gente saber que esse é clássico de unit e teste, e passa para mais ou menos um unit, prefiro que o nosso teste como teste e unidade. Criou aqui certinho, maravilha.

**[01:13]** Ficou mais fácil a partir de agora, e vamos trabalhar neste cara. Vamos criar aqui o nosso teste create, beleza. Primeira coisa que a gente tem que determinar aqui, eu vou definir o nome da classe do nosso use case, é bem importante, use case, o nosso use case vai se chamar, create, CastMember, use case. Já vou definir o namespace deste cara, qual que é o namespace dele, use, core, vai ficar dentro de core, e use case, e use case de CastMember, vai ficar bem dividido aqui.

**[02:17]** Perfeito, lá dentro é obviamente que essa classe não existe, para fazer passar agora o nosso teste, lá dentro obviamente não vai passar porque essa classe não existe, vou criar essa classe então, exatamente neste namespace que a gente definiu o teste. Vem aqui dentro de source, dentro de core, use case, vou criar aqui um novo aleatório, vou chamar CastMember, e o nosso arquivo CastMember use case, create CastMember use case. Vou pegar o namespace do nosso teste, aqui vai se chamar use name, criada, beleza, hora de dar erro, então o que eu vou falar também, que este cara daqui, ele vai receber no construtor o repositor, que é justamente aquela interface, a gente não vai injetar a imprimeração, mas sim a abstração de interface.

**[03:26]** Então para a gente injetar essa interface aqui, eu tenho que criar um mock, bem importante isso, vou chamar aqui mock repositor, exatamente como a gente já fez antes, vou entrar aqui no mockery, vou utilizar um mockery que eu já tenho que usar um mock pose, e eu vou mocker então, um std class, ou seja, como a gente não tem a implementação do repositor, e não tem que ter mesmo por enquanto, a gente cria um std class que implementa aquela interface que é justamente a nossa CastMember Repositor Interface, este cara, como em inglês diz o nome, CastMember Repositor Interface, mas é isso.

**[04:23]** Eu vou passá-lo no construtor do nosso CastMember. Então agora aqui eu tenho que vir e criar esse nosso construtor, porque obviamente, se você já estava usando o teste de ddq para seguir nesses passos certinhos, olha aqui, passou, deixa eu ver por que, porque no caso a gente está simplesmente jogando a dependência aqui, então o pegaPermit não permite, ou seja, não valida isso, mas se eu tivesse passado diretamente a implementação, aí ele teria recheado, mas de qualquer forma a gente já tem ali a pré-definição de como tem que ficar. Passo aqui no nosso construct, e aqui no construct eu vou receber exatamente aquilo que eu estou falando aqui, que é o nosso CastMember Repositor Interface, coloco ele para mim, agora nós vamos no variável, no atributo, repositor, e pronto.

**[05:31]** Modo teste aqui de novo, só para garantir que está tudo certo, tudo certo. Próximo passo agora, se a gente pensar aqui, o que é que a gente está fazendo, nós temos o nosso triple A, temos aqui a range, agora eu vou aqui na nossa action, e aqui embaixo a gente tem a acessão. Vamos colocar a action, agora eu pego o useCase, o noMethodExecute, esse método ainda não existe, então logo já vai dar erro, então eu vou mostrar aqui o método, mas já não dá erro mais, tá, deu erro, beleza.

**[06:20]** O que é que a gente vai ser sempre no execute? Um DTO de entrada, para ele dar os dados aqui para cadastrar um novo CastMember. Então vamos já, vou deixar esse DTO, tanto o DTO de entrada e o de saída, para a próxima aula, para esse não ficar tão longo. Mas veja, a gente está seguindo aqui certinho o nosso triple A, ou triple A, como você quiser dizer, e está bem caminhado.

---

← [Criar a interface do repositório do agregado de castmember](../m15-entity-cast-members/f338-m15-a07-criar-a-interface-do-repositorio-do-agregado-de.md) · [TDD e usecase de criação do castmember](../m16-use-cases-cast-members/f338-m16-a02-tdd-e-usecase-de-criacao-do-castmember.md) →
