---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 4
titulo: "Triangulando teste salvando novo registro"
duracao: "05:02"
status: transcrita
conteudo_id: 15012
video_id: "10cec638-ceef-4ae0-9831-2bded6a5adb5"
temas: []
---

# Triangulando teste salvando novo registro

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Desacoplando repositórios com interface](../m04-testando-outras-camadas/f410-m04-a03-desacoplando-repositorios-com-interface.md) · [Realizando mesmas operações para property](../m04-testando-outras-camadas/f410-m04-a05-realizando-mesmas-operacoes-para-property.md) →

## Transcrição

**[00:00]** bom galera, então a gente sabe que o objetivo do nosso teste aqui no final das contas é essa linha, cara, pode parecer a coisa mais simples do mundo mas é essa linha que a gente quer testar essa linha, essa classe, ela poderia ter diversas diversos comportamentos aqui pra gente, tá, mas no nosso caso, especificamente esse de usuário é simplesmente isso então, vou fazer o seguinte vamos lá,? Mas no nosso caso, especificamente esse de usuário, é simplesmente isso. Então, vou fazer o seguinte, vamos lá mexer no nosso teste agora pra ver se a gente consegue também fazer uma outra coisa, que é conseguir salvar um novo usuário ali também. Por quê? Eu vou salvar um novo usuário e vou conseguir buscar esse usuário no nosso repositório fake.

**[00:45]** Então, isso aí é um ponto importante, porque eu estou querendo testar a nossa busca. Para isso, eu preciso salvar alguém, tá? Então, nesse caso aqui, o que eu vou fazer? Eu vou duplicar novamente aqui, tá? Mas aqui eu vou colocar o seguinte. seguinte, deve salvar um novo usuário com sucesso, tá? Usando repositório fake e buscando novamente. Porque no final das contas, o que eu quero testar realmente é se ele está conseguindo fazer essa nossa busca aqui do findUserById. Eu não estou querendo testar o meu repositório. Lembre-se, o meu teste aqui é o userService.

**[01:31]** A gente não pode confundir. A gente vai ter um momento que a gente vai poder testar até o nosso repositório. Então, o que eu vou fazer aqui, galera? Basicamente, eu vou criar um novo usuário, const newUser é igual a newUser aqui pra mim. 3, eu vou chamar aqui em vez de Alice, vou colocar aqui testUser aqui pra mim. Beleza? Agora, o que que eu vou fazer? Eu vou dar um await e vou fazer o seguinte, ó, fake repository.save new user. Quando eu fiz isso, eu sei que esse dado tá entrando aqui na memória, porque eu tô dando um push, então eu sei que esse novo usuário foi pra essa lista aqui pra mim agora, certo? E uma vez que esse cara tá ali, o que eu vou fazer? Eu vou dar um const user igual a await userService findUserById 3 e agora, não pode ser em branco o id tem que ser 3 e o nome do usuário tem que ser testUser legal? então é basicamente isso e eu vou dar um run aqui nesse cara e ver se ele salva beleza legal? então é basicamente isso e eu vou dar um run aqui nesse cara e ver se ele salva beleza salvou esse cara aqui agora eu tenho uma consideração que eu quero fazer aqui de um recurso bem bacana tá? qual que é esse recurso?

**[02:57]** o ponto é o seguinte galera às vezes a gente tá usando algum recurso por exemplo find user by id se eu for nesse find user by id a gente está usando algum recurso, por exemplo, findUserById. Se eu for nesse findUserById, a gente sabe que essa linha está sendo chamada. Mas, às vezes, quando nós temos um programa que é muito grande, imagina que eu tenho um monte de programa muito grande aqui. E na hora que eu estou executando o meu teste meu teste está passando mas além de passar, eu quero garantir que essa linha aqui realmente foi chamada se ela não foi chamada e estiver passando pode estar acontecendo algum problema então é uma forma de eu acentuar ainda mais o nosso teste ou seja, além de eu rodaruar ainda mais o nosso teste. Ou seja, além de eu rodar meu teste, eu quero espiar se o meu teste está executando determinada ação. Entende?

**[03:54]** Então, isso aí é interessante pra gente. Ou seja, como que eu consigo garantir que um determinado cara está sendo chamado? Entendeu? Então, isso aí é bem interessante. A gente vai falar disso aqui no futuro de uma forma geral ou não. Mas a gente vai falar disso. Ou seja, às vezes eu quero conseguir espiar se algo que eu estou trabalhando realmente está sendo chamado. Então, existem diversas formas de ver isso. Normalmente a gente chama isso de Spice, mas a gente vai fazer isso nos nossos próximos vídeos, conforme a gente for avançando. Mas aqui, eu já estou feliz, porque eu já consigo buscar meu usuário.

**[04:42]** Se eu busco meu usuário, eu estou mais perto de alcançar aquele meu objetivo aqui. Lembra? Né? Eu quero fazer uma reserva. Pra eu fazer uma reserva, eu preciso buscar um usuário. Já consigo. Tem que fazer agora aqui com a nossa propriedade exatamente a mesma coisa. Então, vamos nessa o nosso próximo vídeo.

---

← [Desacoplando repositórios com interface](../m04-testando-outras-camadas/f410-m04-a03-desacoplando-repositorios-com-interface.md) · [Realizando mesmas operações para property](../m04-testando-outras-camadas/f410-m04-a05-realizando-mesmas-operacoes-para-property.md) →
