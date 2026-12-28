---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Use Cases Genre"
aula: 19
titulo: "Implementação do DeleteCategory"
duracao: "10:10"
status: transcrita
conteudo_id: 8308
video_id: "4e1dc4b1-cc2a-4551-8a2e-26805c5d6fd8"
temas: []
---

# Implementação do DeleteCategory

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Use Cases Genre](f336-m08-use-cases-genre.md)

← [Teste do DeleteCategory](../m08-use-cases-genre/f336-m08-a18-teste-do-deletecategory.md) · [Primeiro teste do ListGenres](../m08-use-cases-genre/f336-m08-a20-primeiro-teste-do-listgenres.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar prosseguimento aí com o nosso Delete Genre, né? A deleção aí do gênero. E vamos partir para a implementação. A gente já fez os testes. Deixa eu até pegar aqui. Nosso teste aqui do Delete Genre. Bom, ainda tá azulzinho assim, né? Porque eu não consigo rodar. Ele não tá nem buildando pra gente rodar o teste. Vamos lá. Aí. Ele nem builda porque a gente criou ali alguns use cases que a gente nem criou ainda. Então vamos lá. Aqui na application, né? Vamos pegar aqui o use case. Genre. Aqui a gente já tem o Update, o Create, o Get e agora a gente vai ter também o Delete. Delete Genre. É um novo use case aí que a gente vai ter.

**[00:46]** Vamos então fazer a clássica de input dele. Que vai ser um Delete Genre Input. Esse carinha vai ser public, né? Public. A gente tira esses carinhas aqui. Ok. A gente vai ter uma propriedade aí que vai ser o ID. Vai ser Guide. ID. Ok. Esse carinha aqui a gente coloca que ele vai ser ItRequest. A gente não precisa nem colocar o retorno porque não vai ter retorno. O Delete não tem retorno, então a gente deixa ele só como um request mesmo. Vamos fazer só um constructor para esse ID que a gente vai receber. Constructor. E criar o construtor.

**[01:31]** Ok. Eu posso deixar o modelo de expressão aqui. Belezinha. A gente vai receber um ID. E aí é o ID que a gente vai usar para deletar. Tá tudo certo. Vamos criar então a interface, o nosso carinha do nosso use case. Interface. Aqui. Vai ser o I. Delete Genera. E Delete Genera. Ok. Esse cara vai ser public. Public. Vou deixar esses carinhas aqui. E esse carinha ele vai implementar a interface do I Request Ender que recebe um Delete Genera Input.

**[02:17]** Vamos criar o mediator. Eu não preciso dar o retorno aqui porque não tem retorno, então tá ok, tá até certinho. E beleza. Então vamos lá para implementar o nosso Delete Genera, o nosso use case de fato. Vai ser o Delete Genera. Delete Genera. Ok. Esse carinha vai ser public. Public. Tira esses carinhas daqui. E bom, ok. Vou falar que ele implementa o nosso I Delete Genera. Implementar a interface aqui. Ok. Porém já vamos colocar aqui o que a gente tem aí de dependência, né. Eu vou até pegar aqui uma boa base no nosso update. A gente já tem aqui esses carinhas.

**[03:06]** Vamos voltar aqui. Porém a gente não vai ter o nosso Category Repository, né. Eu não preciso dele. Category eu não preciso, não preciso e não preciso. Inclusive o construtor é Delete Genera. Então Delete Genera. Ok. Vou trazer esse carinha. Vou trazer o Unit of Work também. E belezinha. É isso aí que a gente vai precisar aí. Então aqui esse carinha eu já vou tirar. E vamos lá. Aqui olha, eu vou dar um return. Unit.value que é o retorno, digamos, o retorno vazio aí que o mediator pede. Ok. Bom, primeiramente eu vou pegar o Genera. var Genera igual a atualize aqui, pegar o nosso Genera Repository .get Aqui nesse Get ele vai receber primeiro o ID.

**[04:00]** Request.id Aqui esse Request a gente estava chamando, vou colocar Input. Depois eu vou mudar o restante para Input também. Input ficaria mais semântico aqui para o que a gente está fazendo, o Input do Use Case. Mas Request também, a gente fez alguns com Request também, tranquilo. Já vi ambos aí, no fim é praticamente a mesma coisa. Mas como a gente recebe um Input e solta um Output e é um DTO de Input do Use Case, talvez Input fique melhor, mas também tranquilo, qualquer uma das duas é verdade. Então, Genera Repository.get, aí eu pego o nosso ID, eu vou até quebrar aqui só para um pouquinho assim. E aqui eu passo o Cancellation Token.

**[04:46]** Ok, então. Peguei o Genera, o que eu faço? Eu vou excluir o Genera então. Então o próximo passo é Alveit o nosso Genera Repository .delete que é a mesma coisa. Passo o Genera dessa vez, e o Cancellation Token. Beleza. E o próximo passo, eu dou um Alveit no nosso Unit of Work e eu dou um Commit nele. E passo um Cancellation Token aqui. Ok, é isso aí que a gente espera que ocorra. Ele vai, primeiramente, vai buscar o Genera no nosso repositório ali, na nossa persistência, vai excluir, uma vez que ele achou, ele vai dar um Delete e depois dá um Commit aí para comitar essas alterações aí na nossa persistência de fato.

**[05:42]** Vamos ver se o teste vai passar, se o nosso Delete aqui agora já roda e já passa. Opa, ainda está com algum probleminha, vamos ver o que é. Delete Genera. Como que a gente chamou esse cara? Delete Genera. Use Cases, será? Ah, tá. Genera. Delete Genera. Boa, vamos tentar novamente. Vamos lá. E beleza. Está realmente dando o erro fazendo o Delete, chamando tudo que ele tem que chamar e passou.

**[06:29]** Tem um outro ponto também, que a gente tem um Get ali, então a gente pode acontecer igual a gente fez em outros casos, pode acontecer ele não encontrar e ele tem que dar aquele Exception aí que a gente já já conhece. Então eu vou até pegar aqui do Get que a gente fez agora há pouco, na verdade lá no teste, o nosso testezinho do Get, que a gente acabou de fazer um teste onde a gente verificava esse erro também. E aí a gente vai precisar verificar aqui no Delete também. Então eu vou pegar aqui o nosso Get, né? Get Test. Na verdade o... Opa, Get Category não, né? Get Genera. Vamos lá. Get Genera, Get Genera Test. O segundo teste que eu fiz era que ele tem que dar um Exception quando for NULL, né? Então eu vou pegar esse carinha e vou levar lá para o nosso Delete Genera Test.

**[07:19]** Primeiro teste, Delete Genera Test. Tá passando, né? Que era o Delete, tá trajetando, e quando não existe, é o que a gente vai fazer agora. Que é o Throw When Not Found. E aqui é um Delete, na verdade. Delete Genera. Ok. E a gente faz a mesma coisa, pega o... Genera Repositor Mock, exemplo ID, etc. Só que a diferença é que em vez de Get Genera a gente vai fazer com Delete Genera. E Delete Genera Input. Delete Genera Input. Inclusive eu já até encontrei aqui o Use Case, tá certo isso?

**[08:06]** É verdade, né? Use Case já está aqui. Use Case igual a New Use Case. Vamos ver. There is no argument given that corresponds... Ah, tá. É porque eu preciso agilitar aqui, então. Então, Use Case Delete Genera. Eu estou recebendo somente o Genera Repository, né? Quando na verdade eu preciso dos dois carinhas. Eu vou pegar essa parte aqui, Genera Unit of Work. Vamos colocar aqui também o Genera Unit of Work. E até o Use Case aqui também eu já vou copiar daqui. Na verdade eu vou copiar tudo, né? Use Case Input. Ok, e aqui eu já preciso que ele vai dar um Throw, né?

**[08:53]** Exemplo Genera. Na verdade eu posso passar o exemplo ID aqui. E aqui eu falo que ele tem que dar o Exception. E verifico se ele chamou o Get. Ok. Só deitar aqui. Beleza. Vamos ver então se ele vai realmente dar o Exception certinho, conforme ele tem que dar. Opa, os dois testes passaram. Só confirmar, né? Aqui então eu preciso Setup, que ele dá um Exception. Use Case é o Delete Genera. O Input é o Delete Genera Input. A gente passa o exemplo ID aqui, que vai gerar o Exception. E a gente verifica se ele realmente está trazendo o Exception exatamente como aconteceu ali dentro, né? Aconteceu ali dentro do Use Case que a gente espera, que o Exception chegue certinho aqui pra gente.

**[09:47]** Então, perfeito. Tudo passando aqui. O Delete também. Finalizamos aí. Delete também. Bem simples, né? E na próxima aula a gente inicia aí a parte ali da listagem, né? Dos testes unitários e da listagem. Beleza? Muito obrigado por estar comigo em mais uma aula e até a próxima, hein? Abração. Valeu!

---

← [Teste do DeleteCategory](../m08-use-cases-genre/f336-m08-a18-teste-do-deletecategory.md) · [Primeiro teste do ListGenres](../m08-use-cases-genre/f336-m08-a20-primeiro-teste-do-listgenres.md) →
