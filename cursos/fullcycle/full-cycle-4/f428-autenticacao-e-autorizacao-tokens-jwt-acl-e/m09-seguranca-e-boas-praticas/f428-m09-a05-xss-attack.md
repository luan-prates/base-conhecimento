---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 5
titulo: "XSS Attack"
duracao: "09:51"
status: transcrita
conteudo_id: 15809
video_id: "6e3dd622-b4b1-4270-9305-656f6d301bce"
temas: []
---

# XSS Attack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [None attack](../m09-seguranca-e-boas-praticas/f428-m09-a04-none-attack.md) · [Teoria do CSRF Attack](../m09-seguranca-e-boas-praticas/f428-m09-a06-teoria-do-csrf-attack.md) →

## Transcrição

**[00:00]** Vamos falar do ataque XSS ou Cross-Site Scripting. Eu considero que esse ataque é o pior de todos, porque uma vez que o atacante consegue injetar código na nossa aplicação Front-End, ele pode fazer qualquer coisa e não há o que você fazer para poder se proteger. Você consegue fazer algumas coisas para poder tentar estancar a sangria, mas ele tem acesso à aplicação do usuário e pode capturar as informações ou fazer transações como ele quiser. Então, esse ataque é restrito à front-end, ao browser. Nós podemos injetar código para poder ser executado aqui nessa aplicação de várias formas. Pode vir de um parâmetro que pode ser passado aqui.

**[00:49]** Pode às vezes vir do banco de dados que alguém cadastrou alguma coisa e você não faz o escape de tags maliciosos como a TagScript e ele acaba mostrando tem várias formas inclusive essa aqui do link com o parâmetro, as vezes você está pegando o parâmetro da rota e fazendo algo assim você tem o elemento ali, vamos supor que seja um parágrafo aí você faz um innerHTML passando diretamente o valor ali do parâmetro 1. Se você fizer dessa forma sem o escape, se alguém passar um script ali em cima com qualquer coisa aqui, ele vai ser executado.

**[01:40]** Não somente o script, tem como fazer de outras formas também. Eu teria que pelo menos sanitizar, limpar esse parâmetro para que ele não tenha tags maliciosas. Então isso pode ser aplicado tanto em aplicações convencionais ou ainda mais em single page applications, porque nós temos aqui uma malha de JavaScript imensa, independente seja com Vue, com React, com Svelte com Angular, com qualquer coisa, normalmente você tende a incorporar uma série de bibliotecas, às vezes são essas bibliotecas que estão permitindo que você tenha essa possibilidade de injetar, às vezes a biblioteca mais inofensiva, às vezes bibliotecas de imagem que você está incorporando aqui para poder fazer alguma coisa ela permite que você faça a execução desse script malicioso.

**[02:32]** Pegando só como exemplo do próprio Vue, a gente viu ali o innerHTML que seria manipulando o DOM diretamente mas quando eu tenho uma interpolação de uma variável, essa variável que pode estar, o valor dela pode estar vindo do banco de dados, se eu faço com esse par de chaves, então o Vue.js faz o escape das tags maliciosas, então ele aplica uma sanitização nisso. Mas às vezes nós estamos com uma necessidade mais específica, nós podemos até pegar o caso aqui do curso, faz-se ali o cadastro do curso, tem o nome, tem o código, mas na descrição, que é um campo text lá no banco de dados, que não tem limite ou com um range bem maior, se permitiu cadastrar um markdown ou até um html para permitir que na descrição ali acrescente-se coisas mais específicas.

**[03:27]** Então, veja só, eu vou ter que renderizar isso aqui em uma div ou em um parágrafo, permitindo um formato mais apurado. Se eu usar esse formato, se eu usar essa interpolação aqui do view dessa forma, eu não vou conseguir. Então, o que a gente tende a fazer? Tende a usar um vhtml aqui passando, por exemplo, um course.description. Então, ele iria permitir esse conteúdo completo. Isso aqui seria a mesma coisa de fazer um inner.html. esse conteúdo completo. Isso aqui seria a mesma coisa de fazer um inner HTML. Eu tinha escrito antes essa parte toda em minúscula, na verdade é assim que escreve. Então eu estou totalmente vulnerável. Se eu não aplicar algum escape, alguma coisa assim, às vezes ainda eu acabo utilizando aqui o alívio do HTML para poder mostrar alguma coisa mais bonita, poder mostrar alguma coisa mais bonita, ou a lib de um markdown, enfim.

**[04:27]** Tem que tomar muito cuidado com isso. Podem ser coisas muito inocentes que vão permitir essa vulnerabilidade. Vamos fazer aqui um teste? Se eu pegar esse código aqui, que vai tentar carregar uma imagem inexistente, tem o evento de onError, que eu passo um código JavaScript para poder executar alguma coisa. Então, vamos supor que eu pegue um parâmetro de rota, que vai ser o param, jogue nesse conteúdo e jogue com um vHTML. Estou com as melhores das intenções. O que vai acontecer? Então, eu joguei o conteúdo ali em cima, coloco param igual, que é o meu carry param. Aí ele mostrou aqui o meu conteúdo. Então, eu joguei o conteúdo ali em cima, coloco o param igual, que é o meu carryParam. Aí ele mostrou aqui o meu conteúdo. Então, isso prova que eu posso executar qualquer tipo de código aqui. E aí que está o problema, porque se com esse código de imagem eu posso executar qualquer coisa, eu posso fazer essa execução aqui, que vai ser um fat que vai capturar os meus tokens, ou meu token de acesso.

**[05:29]** Então vamos jogar ele para cá. Eu quero fazer aqui um network para poder mostrar o que vai acontecer ao jogar esse código. Olha o que ele tentou fazer ali, só de eu ter jogado aquilo em cima. Ele fez uma chamada para ataque.com, obviamente esse endereço não existe, tem a questão do cores aqui do browser, mas ele poderia ter um endereço desse, habilitando o cores, e ele fez, na verdade nem precisava passar dessa forma, poderia passar no no BORROW da request, mas eu passei aqui uma authorization com o BORROW passando meu token. Poderia ter passado no Bory. A questão é que esse código, no onError da imagem, estou fazendo um fat que faz isso aqui. Se eu quisesse passar no Bory, colocava aqui o Bory, fazendo um JSONStringWifi. Então aqui eu consigo extrair o token de acesso, ou o Refresh Token se eles estiverem armazenados no Local Storage.

**[06:31]** Aí é por isso que muita gente fala assim, ah, mas então Local Storage é inseguro nesse caso, não vamos usar Local Storage para poder fazer esse armazenamento, vamos usar aquele cookie com HTTP only, nós aprendemos isso aqui, né? Mas isso aí vai mudar pouca coisa, porque se com o XSS eu não consigo acessar, por exemplo, o token, eu consigo simular uma chamada HTTP dentro aqui desse site, então passando por uma chamada verossímil, que eu posso fazer uma transferência, posso fazer qualquer operação em nome do usuário.

**[07:19]** Ainda mais se eu conhecer as rotas dessa aplicação, mesmo que eu não tenha acesso aos cookies, com certeza eu vou ter alguma operação de refresh token disponível que acaba retornando os dois tokens no BOR da resposta. Pronto, então, o meu script aqui também, ele pode, às vezes, fazer uma transferência e tal, e pegar ainda os tokens para que eu acesse a conta do usuário na minha máquina. Então, uma vez que eu tenho um XSS aqui, fica complicado de fazer a mitigação dele. Então, é um ataque muito catastrófico para a aplicação, tanto front-end quanto back-end. Então, nós temos que tomar muito cuidado.

**[08:07]** Eu vou deixar aqui como referência o HTML5 Sec.org, que mostra muitas falhas sobre isso. E também o site aqui da OASP, que é uma entidade que trabalha em fornecer segurança para o mercado. Nós temos ali o OASP Top 10. Esse OASP Top 10 são as 10 falhas que mais aconteceram no último ano, então todo ano é atualizado e XSS sempre está lá entre as falhas que mais aconteceram. A gente tem a web rodando sob o JavaScript, então não tem como. As aplicações todo dia estão sofrendo esse tipo de ataque, então a gente deve tomar muito cuidado. São muitas dicas. Aqui nós temos muitas coisas. Então, eu vou deixar esse material como referência pós-aula para que você olhe com carinho isso aqui.

**[08:53]** Se você tem aplicações, principalmente aplicações críticas, você deve implementar cada uma dessas dicas aqui para poder mitigar. A gente sempre fala em mitigar. Não temos 100% de certeza se a nossa aplicação tem algum tipo de vulnerabilidade. Então, a gente sempre tenta diminuir ao máximo, sempre diminuindo, diminuindo, diminuindo. Mas essa falha aqui, ela foi sendo mitigada também por browsers e outras ferramentas, então não é um cenário total catastrófico. Hoje nós temos várias formas também de verificar ferramentas que analisam o nosso SPA ou HTML, o JavaScript, para ver se não tem alguma falha nesse sentido, mas o ponto é que a gente não deve ser ingênuo, que o código que a gente está produzindo está seguro totalmente.

**[09:47]** Então, fique muito ligado nesse tipo de falha aqui.

---

← [None attack](../m09-seguranca-e-boas-praticas/f428-m09-a04-none-attack.md) · [Teoria do CSRF Attack](../m09-seguranca-e-boas-praticas/f428-m09-a06-teoria-do-csrf-attack.md) →
