---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado user idp"
aula: 1
titulo: "Criando a entidade user"
duracao: "11:56"
status: transcrita
conteudo_id: 13212
video_id: "36e9d6b9-33b7-41f3-97e5-b05e84865e08"
temas: []
---

# Criando a entidade user

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado user idp](f335-m07-agregado-user-idp.md)

← [Criando o gateway de payment](../m06-agregado-payment/f335-m06-a02-criando-o-gateway-de-payment.md) · [Criando o gateway de identityprovider](../m07-agregado-user-idp/f335-m07-a02-criando-o-gateway-de-identityprovider.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, fizemos quase todos os agregados, já estamos terminando. Mas falta um, que é finalizar a parte de account, que na verdade não é nem o account em si, mas o IAM. Que inclusive vamos renomear para IDP. O IDP pode ser ambíguo em alguns casos, mas ele também é conhecido como Identity Provider. E vamos verificar o IDP justamente pela abstração de Identity Provider que pode ser fornecido, que a gente pode ter. Então vamos lá, como é que a gente vai fazer? Eu vou começar criando um user dentro de IDP.

**[00:51]** O nosso user vai ter basicamente alguns atributos aqui. Então, por exemplo, vamos ter o privateFinal, userId. Depois a gente vai ter privateFinal, string, firstName, privateFinal. Na verdade, esses caras aqui não são final, porque a gente poderia modificá-los. O userId não pode modificar jamais. LastName, private, string, email, private, boolean, enabled, private, email, verified, boolean, email, verified.

**[01:51]** E por fim, a gente vai ter aqui, private, string, password. E esse password, para o nosso exercício aqui, ele não vai existir sempre. Ele vai ter no momento de criação de um usuário, mas depois disso ele basicamente não vai existir mais. E aí o que a gente vai fazer aqui? Esse nosso user, ele não vai seguir a implementação padrão, igual a gente tem pra count, que eles tem de aggregate root, etc. Não vai ter, ele vai ser um cara diferente mesmo. E, inclusive, a gente pode trabalhar aqui também com o conceito de objetos de valor.

**[02:41]** Então, por exemplo, aqui no person a gente já tem o email. Aqui a gente pode mapear o email. FirstName e LastName, a gente tem o nosso name, então a gente pode modificar para name, que sai fora. E o email verified e enabled não tem nada, e o password não tem nada. Não vai fazer diferença aqui pra gente. E então, dito isso, a gente pode começar construindo o nosso construtor. Então, eu vou até, Alt, Insert, Constructor, com todos os nossos integrantes aqui. Vou colocar getters e agora vou colocar os setters.

**[03:29]** Porque, como vocês já sabem bem, os nossos setters, por não ser anêmicos, por a nossa entidade não ser anêmica, a gente quer encapsular o comportamento e as propriedades, a gente vai colocar isso como privado e colocar validações em cima. Então, aqui, por exemplo, diz... Opa, vamos trazer aqui o nosso user implementa de AssessionConcerns. Então, aqui, diz.notNull, name, userName should not be null. Email também, final, email, userEmail should not be null.

**[04:23]** O enabled, boolean, diferente de nulo. Então, enabled, dois pontos, que vai ser o padrão. EmailVerified, diferente de nulo. EmailVerified, dois pontos, false. E aqui ele, opa, diferente de nulo. EmailVerified, e aqui em segundo dá para boolean, beleza.

**[05:14]** Password, o password, aqui que tem um segredinho. O password vai ser validado na hora de criar, mas depois ele pode ser nulo. Então, por isso, eu não vou colocar a validação aqui nele. Beleza, o nosso construtor, ele vai ser privado, a gente vai criar um hookzinho, né, para facilitar o acesso, facilitar a construção dele. Aqui a gente vai basicamente chamar, diz.set, opa, userID, cadê? Ah tá, não temos um set userID.

**[06:02]** Diz.set, beleza, userID, diz.setname, diz.setemail, diz.setenabled, diz.setemailverified, diz.setpassword, password, e aqui a gente vai mudar para boolean também. O userID é o seguinte, a gente não vai ter o userID na criação, porque esse userID vai ser derivado do identityProvider, né, então aqui a gente pode construir aqui a implementação igual fizemos para qual deles, para o plano, agora não lembro qual, mas chamada de empty.

**[07:13]** Empty, new userID, beleza, e aí a gente vai expor dois factors, métodos aqui, que é basicamente user, new user, então return new user passando userID.empty, a gente vai passar aqui basicamente o name, email, if, name, email e password, password, password, string, password, isso aqui é o básico que a gente precisa para criar um usuário, nome, email e senha, então vamos passar aqui, name, email, enabled, true, emailverified, false, password.

**[08:20]** Beleza, e aqui a gente pode colocar a validação, então por exemplo, not empty, tudo bem que a gente não vai conseguir fazer a validação aqui, porque justamente a gente não está dentro do objeto ainda, mas a gente pode utilizar, por exemplo, de construtores mais avançados, então vamos fazer o seguinte, userID, name, email, boolean, verified, password, esse cara recebe tudo, e aí a gente vai construir um intermediário que não recebe password, esse que não recebe password, consequentemente não valida password, ou seja, vamos tirar esse cara daqui, ele não seta password, porque ele não trabalha com password, e esse que trabalha com password, na verdade, ele vai chamar this, passando user, name, email, enabled, emailverified, e vai chamar o setPassword, mas aqui sim, this, not empty, if, have, password, ou seja, user, password, cannot be empty, for new users, por exemplo.

**[10:03]** Agora sim, estamos validando, e aí poderia ter o if, e o if não vai ter o password, mas em contrapartida vai ter o boolean enabled e o final boolean emailverified, enabled, emailverified, e vai ter também o userID, vai receber o finalID, ID, só não recebe o password, ou seja, o password a gente está validando quando cria, e na hora de restaurar, de um usuário já existente, a gente não recebe o password mais, porque o password fica lá no identity provider, a gente não fica transitando a senha do usuário para lá e para cá.

**[10:58]** Bacana? Então, é isso, esse é o básico do básico do user, e aí a gente vai criar aqui também uns outros helpers, que a gente vai acabar usando lá na frente, e um deles é basicamente o groupID, tá bom? Então, o groupID, ele é uma string, porque ele vai ser um identificador, não deveria ser vazio, e esse cara nunca pode ser vazio. O groupID vai ser para a gente utilizar na próxima aula, quando a gente for criar o gateway de user, vai ficar um pouco mais claro para que ele é usado, mas ele é basicamente um value object para encapsular, um identificador de um grupo, apenas isso, não tem muito segredo.

**[11:50]** Bacana? Então, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando o gateway de payment](../m06-agregado-payment/f335-m06-a02-criando-o-gateway-de-payment.md) · [Criando o gateway de identityprovider](../m07-agregado-user-idp/f335-m07-a02-criando-o-gateway-de-identityprovider.md) →
