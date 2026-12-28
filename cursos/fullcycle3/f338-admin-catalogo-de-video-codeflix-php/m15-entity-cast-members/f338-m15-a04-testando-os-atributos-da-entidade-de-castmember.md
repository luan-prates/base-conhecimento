---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entity cast members"
aula: 4
titulo: "Testando os atributos da entidade de castmember"
duracao: "04:37"
status: transcrita
conteudo_id: 8059
video_id: "cc51a352-7138-4e7f-9063-617be82a539d"
temas: []
---

# Testando os atributos da entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entity cast members](f338-m15-entity-cast-members.md)

← [Enum na entidade de castmember](../m15-entity-cast-members/f338-m15-a03-enum-na-entidade-de-castmember.md) · [Validação da entidade de castmember](../m15-entity-cast-members/f338-m15-a05-validacao-da-entidade-de-castmember.md) →

## Transcrição

**[00:00]** Vamos criar agora mais testes aqui para a nossa entidade CastMember, então a primeira coisa que a gente tem que fazer é verificar aqui os atributos, no caso a gente está testando um caso onde eu estou, por exemplo, pegando um CastMember que já poderia ter persistido no banco e estou recriando já com dados existentes, ou seja, eu estou passando aqui o ID, eu já estou passando aqui o ID, já estou passando aqui a data, já estou passando aqui qual que é o type, ou seja, o nosso CastMember type, enfim, então agora vamos testar esses valores aqui, neste cenário, agora eu faço assert equals, e no caso do assert equals aqui, primeiramente eu vou testar o ID, vou verificar se o ID que ele me retorna bate com esse valor aqui, o valor esperado é o nosso ID, eu poderia verificar também se eu quisesse verificar o próprio atributo ID, eu poderia verificar se está retornando um ID, mas está, não está em erro, porque a gente já tem a nossa entidade com tipos muito bem definidos, uma entidade bem rica, é assim que tem que ser, agora eu pego o nosso CastMember e utilizo o método ID, esse método ainda não existe, por quê?

**[01:11]** Porque não existe, porque a gente não utilizou no nosso CastMember aqui aquela Crate, a gente criou uma Crate que centraliza isso para a gente, então use, qual é o nome da Crate, deixa eu pegar o nosso gênero aqui, se eu pegar o nome aqui, MethodsMexicoCrate, agora sim, agora vai ter o nosso ID, está aqui o ID, se eu rodo agora, vamos ver, passou, vamos ver a nossa próxima seleção, o que é que mais eu posso verificar, vou verificar se o nome que está retornando exatamente esse nome que a gente tem aqui, eu pego o nosso Name, vou verificar se eu consigo acessar minhas propriedades e tudo mais, o próximo, o Type, então aqui o Type é esperado, é Ator, eu quero ver se por algum motivo, em algum momento ele não trocou, por exemplo, Ator para Diretor, então o tipo esperado é esse, e aqui a gente pega o CastMember, e eu pego o Type, coloca o próximo, vou verificar se está em NULL, não acerta, não está em NULL, não está em Empty, os testes, e passou todos, maravilha, é exatamente isso que a gente precisa, quando recomendo que usados certinhos, agora só para aumentar essa cobertura aqui, vou duplicar esse teste, poderia até fazer no mesmo, mas é interessante duplicar, e filmar esse cara

**[02:54]** aqui, teste Atributes, New Entity, porque no caso que a gente está testando, de certa forma eu estou atualizando, ou seja, tem uma entidade persistida, onde eu posso usar, agora eu não vou passar esse cara aqui, porque ele tem que gerar para mim, aqui também, ele tem que gerar, vou passar apenas o Name e o Type, que são as informações obrigatórias quando eu estou criando um novo CastMember, um ID agora, eu não sei qual é esse ID, eu só vou simplesmente fazer um Notempty, para que esse valor não possa ser vazio, porque eu tenho que devolver um ID, o Name eu estou verificando de novo, nem precisa verificar ele em 5, o Type eu estou verificando de novo, só vou passar um Director, e o nosso Created, ele tem que gerar uma data para mim, beleza, nesse caso aqui, a gente poderia ter comparado a data, ver se a data que ele está me retornando, bate com essa data que a gente criou aqui, e teria mais ou menos uma variável para a gente gerar uma nova data, um novo Timestamps, enfim, roda esse teste aqui, opa, falhou, falhou, vamos ver por que, Director, deixa eu ler de novo o erro, está importante ler, o parâmetro ID, ele é declarado ante um parâmetro opcional, questão de ordens aqui, sempre esqueço isso, como esse parâmetro aqui não é opcional, mostra o Name, o nosso teste, isso aqui, ele tem que vir, pode vir assim, tem que vir assim, a ordem aqui é, beleza, passou.

---

← [Enum na entidade de castmember](../m15-entity-cast-members/f338-m15-a03-enum-na-entidade-de-castmember.md) · [Validação da entidade de castmember](../m15-entity-cast-members/f338-m15-a05-validacao-da-entidade-de-castmember.md) →
