---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Account"
aula: 4
titulo: "Testando os objetos de valor"
duracao: "22:17"
status: transcrita
conteudo_id: 12835
video_id: "89d4182b-1ce7-4783-a918-639ed174be75"
temas: []
---

# Testando os objetos de valor

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Account](f335-m03-agregado-account.md)

← [Criando a entidade account e seus value objects](../m03-agregado-account/f335-m03-a03-criando-a-entidade-account-e-seus-value-objects.md) · [Modificando a entidade account através de comandos](../m03-agregado-account/f335-m03-a05-modificando-a-entidade-account-atraves-de-comandos.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, a gente fez o nosso agregado de account, fizemos os objetos de valor, fizemos os testes para account. E antes de prosseguir, é importante a gente fazer os testes para cada um dos objetos de valor que a gente criou. Afinal de contas, a gente criou bastante coisa aqui. Então, vamos dedicar um tempinho para a gente fazer esses testes. Então, eu dei alt enter aqui no name, vamos começar por ele, create test, name test. E ele já criou lá embaixo para a gente. public void givenValidNames() E aí a gente coloca o nosso teste aqui.

**[01:10]** givenValidNames() var expectedFirstName="john"; var expectedLastName="doe"; var actualName="newName"; var expectedFirstName="expectedLastName"; var expectedLastName="expectedLastName"; Por que isso é importante? Porque se a gente não fizer os testes específicos de ValetObjects, a gente vai acabar testando eles dentro dos agregados.

**[02:09]** E acaba que isso se torna um teste muito broad, muito amplo, porque se a gente quebrar alguma coisa em um objeto de valor, a gente só vai pegar nos testes dos agregados, o que pode dificultar o entendimento do que quebrou, já que a gente está indo para um teste de um agregado por conta de moderação em um ValetObject. Então, por isso que é importante a gente ter testes menores focados em algumas coisas, como por exemplo no ValetObject. Então, se a gente vier aqui, givenInvalidFirstName() firstName="moneySensee"; shouldReturn="error"; Então, se a gente vier aqui e colocar, por exemplo, stringNull, aqui vai ser um AssertedTruth.

**[03:04]** E aí, se eu não me engano, acho que a gente está usando o domem exception. E aí, actualError.message Deixa eu só ver aqui. FirstName should not be empty. Então, var expectedError, colocar isso aqui, e colocar aqui. Chegou de bola. E o lastName aqui. E aí, por fim, vamos copiar e fazer para o lastName. Então, lastName, e a diferença é que aqui a gente vai passar nulo, e aqui em cima a gente vai passar o John.

**[04:01]** Então, chegou de bola. Vamos rodar aqui os três testes, e já partir para o próximo. O próximo vai ser, o name a gente já verificou, vamos verificar o address. Oops! CreateTest. Então, vou até copiar o mesmo exemplo aqui. Test de falha. AddressTest. Given invalid zip code, when instantiated should return error. Expected zip code, e aqui zip code, new address.

**[04:52]** New address ele vai ser zip code, number, complement e count. Então, zip code, number, vou deixar só uma aqui, number, complement e count. Então, count.br, complement01, number, um número, e o zip code aqui, ele vai vir aqui que o erro é zip code should not be empty. Então, expected zip code, expected number, expected complement, expected country.

**[05:37]** Show de bola! Vamos fazer agora para os outros. Então, basicamente quatro, né? Given invalid number, quatro não, são três, porque um não é obrigatório. Given invalid number, então agora aqui, zip code, zero, um, dois, três, zero, um, dois, um, dois, três. Expected number, nulo, e aí agora é number should not be empty. Esse aqui então é o country, var, copiar esse zip code aqui, country vai estar nulo, e country, beleza.

**[06:25]** E por fim, given empty complement, que é justamente o complement não é validado, né? Should return vo. Então, var, colocar aqui o zip code e o complement nulo aqui. Beleza, e aí por fim vou fazer um teste, só que given that params should return vo, e esse aqui ele vai simplesmente ter tudo. var, show de bola!

**[07:11]** Tá, claro, assert does not throw. Opa! Aqui ficou no N. Beleza, e esse aqui, obviamente, né? Actual address. E aí agora a gente vai fazer as comparações. Acabei copiando em coluna ali e esqueci do que realmente importa. Zip code, expected zip code, number complement country.

**[07:57]** Então, number complement country. Number complement country. Boa! Entrando todos os testes, agora sim. Então, mais um cara testado. Vou até fechar aqui esses caras. Vamos testar agora. Podemos testar o e-mail já. Então, out in Opa! Vamos entrar no e-mail. Create test. Vou até trazer o mesmo do do name, por exemplo, porque são basicamente dois que a gente vai ter.

**[08:44]** Quer dizer, três. Given valid value ou então e-mail, né? E-mail when associated to return. Beleza, expected e-mail john arroba gmail ponto com E aqui é e-mail expected e-mail actual e-mail actual e-mail ponto valid expected e-mail aqui. Beleza! Agora, a gente vai basicamente passar nulo. Então, given invalid e-mail Na verdade, eu vou usar até outro termo. Given empty e-mail when associated to return error.

**[09:38]** Expected e-mail e-mail Beleza! Vamos fazer mais um. Given nulo Esse empty, na verdade, é uma string vazia. E, por fim, o e-mail inválido, né? Agora sim o e-mail inválido. Então, given invalid e-mail E a gente vai passar aqui uma string qualquer, por exemplo. e-mail is invalid Vamos fazer, vamos rodar os testes.

**[10:26]** Esse último teste, obviamente, ele vai quebrar porque a gente ainda não tem uma validação de e-mail, que a gente pode incluir aqui, inclusive. Então, por exemplo, private static final pattern validator igual a patterns.compile regex E eu deixei separadinho uma regex facinha aqui, pra gente utilizar. Recomendo que vocês copiem e encolhem, mas ela é bem tranquilinha. A gente pode, aqui, dis.assert a gente não tem, né? Mas podemos fazer dis.assert true validator.

**[11:22]** matcher cadê? valid.matches matches se não, e-mail is invalid e a gente vai criar esse cara aqui assert true boolean e aí if val igual a nul ou então, if val diferente de nulo e val e not val ou seja, se for igual a nulo ou se ou se não existir ou se for falso, né? Então, acho que é até mais fácil fazer o exemplo. Se for igual a nulo ou boolean equals false acho que não precisa disso beleza aí retorna isso, se não se não, não retorna nada, na verdade void beleza, assert vou até mudar a assert true, é meio ruim, né?

**[12:46]** assert condition true beleza beleza, vamos rodar os nossos testes então e ó, todos os testes passaram esse instanciou esse deu erro, esse deu erro e esse deu erro show de bola inclusive, eu vou até rodar todos os testes aqui porque como a gente agora tá validando e-mail pode ser que algum dos alguns dos outros testes tenha algum e-mail inválido no lugar mas eu acho que não, acho que eu coloquei tudo certinho mas beleza, todos os testes passaram show de bola, vamos agora pro document então create test document test vamos fazer a mesma coisa aqui pegar um exemplo do e-mail um com sucesso e um com erro, document a gente vai fazer um pouco diferente, então given value type when instantiated should return a value expected document value então deixa eu colocar qualquer coisa aqui ah não, tem validação cpf é 11 dígitos se não me engano, 1, 2, 3, 1, 2, 3, 1, 2, 3 1, 2 e o cnpj é 14 então expected expected class na verdade expected document type

**[14:28]** igual a cpf e ai quando a gente chamar aqui o document.create expected document type, expected document value, deixa eu ver se é essa ordem mesmo ah não, é number e type, então number type, actual document a gente valida que o valor dele é igual ao expected value e que expected type é igual a .type e podemos validar também que esse cara é a instancia de cpf.class instance of show de bola vou até copiar esse cara, given valid cpf e vou fazer pro cnpj igualzinho cnpj aqui eu vou passar cnpj e a diferença é que aqui a gente precisa de mais dois dígitos exemplo, não, mas precisa de mais três só cnpj beleza, então given invalid cpf given invalid cpf length instance case return, error vou até copiar aqui esse cara

**[16:08]** expected value vou passar, sei lá, poucos poucos caracteres e cpf agora eu nem lembro qual que é a validação que a gente está fazendo, peraí assert throws deixa eu colocar esse cara aqui e ver cpf should not be empty, cpf is invalid, beleza, então essa é a mensagem que vai aparecer cpf is invalid agora se a gente fizer o mesmo teste, mas com um empty cpf ele vai aparecer que should not be empty beleza principalmente se a gente colocar vazio aqui ou mais string vazia beleza e por fim null show de bola agora vamos fazer as mesmas validações mas para cnpj oxe não reclamou do nome?

**[17:42]** invalid cnpj beleza cnpj, vou fazer um replace aqui dos dois cnpj então vamos só dar os testes opa boa, agora vai vemos que alguns falhou, cnpj ah, faltou um beleza cpf a mesma coisa cpf e aqui também boa boa, então todos os testes passaram, agora faltou o só esse aqui, só o userid vou criar esse teste rapidinho, apesar que do userid

**[19:22]** não sei se gera tanto valor assim mas beleza vou colocar até o do email aqui aqui event.valid id userid expected userid actual userid expected userid empty userid beleza email should not opa claro userid aqui opa, apareceu userid assert not null not null not null, deveria ser not empty not empty importante por isso que é importante os testes e é isso show de bola no account

**[21:02]** id aqui, provavelmente está mesmo not null vou colocar aqui, not empty e já que a gente pegou um problema lá vamos fazer o teste pra esse aqui também copiar esses caras e a gente coloca aqui event.valid id should return account id aqui expected userid também account id account id e aqui a gente muda pra account id e aqui também opa, empty account id assert not empty account id should not be empty show de bola então é isso, estamos com todos os nossos value objects testados muito bem feitos, espero que vocês tenham gostado vejo vocês na próxima aula

---

← [Criando a entidade account e seus value objects](../m03-agregado-account/f335-m03-a03-criando-a-entidade-account-e-seus-value-objects.md) · [Modificando a entidade account através de comandos](../m03-agregado-account/f335-m03-a05-modificando-a-entidade-account-atraves-de-comandos.md) →
