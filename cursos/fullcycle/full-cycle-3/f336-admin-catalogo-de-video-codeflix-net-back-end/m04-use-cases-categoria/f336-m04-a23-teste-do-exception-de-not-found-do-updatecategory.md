---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases - Categoria"
aula: 23
titulo: "Teste do exception de not found do UpdateCategory"
duracao: "09:00"
status: transcrita
conteudo_id: 7770
video_id: "9435d13c-4947-43a4-89c8-d8131ab3f46a"
temas: []
---

# Teste do exception de not found do UpdateCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases - Categoria](f336-m04-use-cases-categoria.md)

← [DataGenerator do teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a22-datagenerator-do-teste-do-updatecategory.md) · [Campos opcionais Updatecategory](../m04-use-cases-categoria/f336-m04-a24-campos-opcionais-updatecategory.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E bom, na última aula a gente fez o Data Generator, né, pra gerar uma série de dados randômicos aí pra gente testar legal o nosso update da categoria. Nessa aula aqui, a gente vai verificar se a exception de Not Found está chegando pra quem chamou o use case, ok? Então, a cabeça que a gente vai poder utilizar vai ser bem parecida com esses aqui, mas vamos criar a parte aqui pra não vamos copiar aqueles caras de cima, né, que está com Theory, etc. Então vai ser um Fact, né, e já já a gente coloca o nome dele, display name, já já a gente coloca o nome pra ele, o Trait, a gente pode copiar o Trait aqui, ok? Na verdade eu vou copiar esse cara todo aqui, já. Beleza.

**[00:50]** Já colocamos o Trait aqui também. Ok, Member Data, não vai ter Member Data porque é um Fact esse cara. Também não vamos receber parâmetros mais com esse carinha. Perfeito. Aqui eu posso gerar um example build, né? var example build id vai ser igual a build new id, ok. Esse example eu coloco aqui no Get, e agora ao invés do Get me retornar a categoria de exemplo, ele vai me jogar um Exception, né? true spaces, e aqui dentro eu dou um new not found exception, exception, eu vou usar o using dele, beleza, using.

**[01:43]** E aí vai seguir igual a gente fez da outra vez, né? categoria, aqui o id da categoria, aqui é o exemplo build id, not found, not found, perfeito. Nosso use case, beleza, continua com os mocks, vai executar aqui, né? Mas aí a gente vai precisar transformar isso aqui em uma test novamente, var test igual a, opa, esse carinha, esse carinha tem que ser async, beleza, essa aqui é a nossa test, e a nossa test tem que dar o exception, então eu vou fazer aqui, task.should, true, true async, e de fato not found exception, tem que dar o not found exception, ele está reclamando aqui porque eu não deu await, agora sim, await, vai esperar.

**[02:48]** Aqui eu não preciso desse carinha, vou verificar apenas se ele realmente chamou o nosso, o nosso get do repositório, o restante ele não vai chamar porque se der o exception ele vai cair fora aqui. Ok, então vamos ver se está chamando esse exception aqui, ah, na verdade o nosso input aqui também, a gente vai precisar criar o input, né? Eu vou voltar aqui, na verdade, e até um refactor que a gente pode estar fazendo também, porque esse input aqui que a gente criou no Data Generator, a gente acabou criando ele aqui, né? Mas depois eu fui pensar bem, esse input, ele pode acabar sendo gerado lá na fixer mesmo, a gente pode gerar um input na própria fixer, então eu vou fazer isso, eu vou gerar lá na fixer um método para criar esses inputs, né?

**[03:39]** Então vamos lá na nossa fixer, update, categoria, data fixer, e a gente vai ter um outro carinha aqui, vai ser um public updateCategoryInput, updateCategoryInput, que é o retorno que eu vou ter, vou dar o using aqui, getValidInput, e esse getValidInput, ele vai acabar me retornando um input, né? Onde esse carinha? A gente vai fazer aqui, new, é, na verdade o que a gente tem ali, né? Esse cara aqui, só que esse input aqui eu posso tirar, e esse cara aqui também.

**[04:26]** E aqui, na verdade, o input de fixer vai vir daqui, vai vir daqui, vai vir daqui. Ok, deixa eu só fechar o parênteses. Beleza, já vai gerar um novo. E eu posso receber aqui um read, né, que vai ser o id, read, id, e esse cara ele pode ser, pode ser nu, vamos deixar ele ser nu esse também. Pode ser um cara que venha nu, e o depo de fato vai ser nu. Então aqui o que eu vou fazer vai ser, esse carinha vai ser o id que veio, e caso não vier id nenhum, vai gerar um novo. Então perfeito, aqui a gente tem um update para pegar o input sendo gerado, no getValidInput.

**[05:21]** Então até lá no nosso generator, a gente vai atualizar esse carinha aqui. Em vez de eu gerar aqui, eu vou colocar para pegar o nosso fixer. Vai ser então fixer.getValidInput. E aqui é um caso que eu quero realmente que ele já me retorne um id, me retorne como um id específico. Então é o caso que eu passo o id aqui. Bom, perfeito então, o refactor já está feito. Bom, vamos voltar lá no teste que a gente estava fazendo, esse é o nosso novo teste. E isso tudo a gente fez por causa desse input aqui. Então vamos criar o input antes do useCase, na verdade pode ser depois também. Ah, na verdade vai ter que ser antes mesmo, porque esse input vai até eliminar a necessidade desse carinha aqui.

**[06:08]** var input igual a fixer.getValidInput. Ok. E ele vai me retornar um input aqui. Então eu não preciso desse cara, no sentido de que o meu input já tem um id gerado. Vai ser um input.id. Já tem um id gerado nesse cara, então não precisa. E aqui também, input.id. E nesse carinha eu tenho que verificar se ele realmente chamou com input.id aqui também. Perfeito. Ok. Ele está verificando se o get foi chamado. Beleza, eu posso realmente verificar. O que ele está escolhendo aqui mesmo? The method on test has another method declared on class.

**[06:55]** Ah, é verdade, eu apelei de categoria o antigo. Então aqui vai ser o true. True. When category not found. Certo. E aqui também a gente fala com o mesmo carinha. Name of. Coloca aqui o nome para ele gerar. Então em test, esse carinha aqui a gente vai fazer ele gerar um exception. Essa test vai dar um random, porém não vai achar a categoria. Então tem que dar o exception aqui. E vai pegar o not found exception aqui. E novamente, eu não valido a mensagem, porque a mensagem eu coloquei aqui. Acabei de colocar, então não faz sentido eu testar. Porque eu coloquei pelo próprio teste.

**[07:40]** Então não seria redundante um teste aqui, não faria muito sentido. Então perfeito. Vamos ver se está tudo passando bonitinho. Bom, passou o nosso update categoria aqui. Se a gente ver, o update categoria rodou as 10 vezes. E o nosso not found realmente deu o exception que a gente esperaria que ele desse. Então tudo certinho, pelo menos até aqui. E acho que a gente encerrou pelo menos essa parte aqui do exception. Na próxima aula a gente vai verificar aquela questão dos campos opcionais. Porque eu tenho alguns campos aqui que serão opcionais.

**[08:25]** Conforme eu havia falado, eu estou passando todos os campinhos. O name, também estou passando a nova description. E se está ativo ou não. Tanto o se está ativo ou não quanto a description são campos opcionais. Porque eu não precisaria estar passando eles para estar dando o update. Eu posso dar o update só com o name, porque eu só quero alterar o nome. Esses outros dois são opcionais, se eu não passar não altera. Então a gente vai fazer esses testes para fazer essas implementações nas próximas aulas. Beleza? Então brigadão, até a próxima aula e te vejo lá. Abração.

---

← [DataGenerator do teste do UpdateCategory](../m04-use-cases-categoria/f336-m04-a22-datagenerator-do-teste-do-updatecategory.md) · [Campos opcionais Updatecategory](../m04-use-cases-categoria/f336-m04-a24-campos-opcionais-updatecategory.md) →
