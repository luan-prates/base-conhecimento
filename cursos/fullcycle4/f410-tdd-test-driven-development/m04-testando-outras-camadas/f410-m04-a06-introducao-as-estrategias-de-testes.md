---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 6
titulo: "Introdução às estratégias de testes"
duracao: "05:31"
status: transcrita
conteudo_id: 15014
video_id: "b6e3f6b0-26b1-42c7-be9d-5be7575d1938"
temas: []
---

# Introdução às estratégias de testes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Realizando mesmas operações para property](../m04-testando-outras-camadas/f410-m04-a05-realizando-mesmas-operacoes-para-property.md) · [Preparando teste para criação de booking](../m04-testando-outras-camadas/f410-m04-a07-preparando-teste-para-criacao-de-booking.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai iniciar uma parte que realmente vai mudar um pouco a forma que a gente testar. Até agora a gente conseguiu fazer esses services, né, property service, user service, algo extremamente simples, mas a gente já implementou uma coisinha que são esses nossos repositórios em memória para ficar mais fácil o comportamento que a gente vai ter tanto de property para user para a gente conseguir testar. O grande ponto agora é que a gente vai iniciar os testes para o nosso booking service, para a gente fazer a reserva e também para a gente fazer o cancelamento. O grande ponto é que nesse caso a gente tem um comportamento ainda mais diferente.

**[00:46]** Por quê? Porque quando eu estou aqui, por exemplo, no user service, esse service, a única coisa que ele faz é consultar um repositório e trazer um resultado para a gente. Acabou. É basicamente isso que ele faz. Porém, contudo, todavia, entretanto o que acontece nessa situação? o user service depende exclusivamente do repositório e o repositório, nesse caso, para eu testar eu consigo controlar completamente a saída dele já no nosso caso de booking eu preciso ter um usuário eu preciso ter uma property e daí, baseado nisso, eu vou fazer o booking. Mas na hora que eu vou fazer o booking, o que acontece? Essa property tem propriedades que têm métodos que vão retornar informações diferentes.

**[01:37]** Ou seja, se eu colocar 10 pessoas fazendo um booking de uma property com 5, a gente vai exceder o limite. Então, o que que isso acontece na prática? Significa que pra eu testar apenas o meu processo de booking, sem ter a interferência da minha property ou do meu user, o que que vai acontecer? Acaba sendo muito difícil, porque eu quero, nesse caso aqui, ter realmente um teste de unidade para eu garantir que tudo que eu estou fazendo em booking seja testado para booking, independente se a gente tem algum bug ou não em property e user.

**[02:23]** Então, esses aí são os pontos que a gente mais se complica e acaba se tornando complexo fazer testes desse tipo. São testes de unidade com múltiplos acoplamentos, e esses acoplamentos acabam mudando o comportamento dos nossos testes. E quando eu estou falando em acoplamentos acabam mudando o comportamento dos nossos testes. E quando eu estou falando em acoplamento, galera, eu estou falando no seguinte acoplamento. Eu tenho que fazer com que o meu user e a minha property consultem o banco de dados. Aí quando eles consultarem, a gente vai rodar as regras de domínio para serem aplicadas. E aí vai gerando o encadeamento de eventos para a gente. E aí, nesse caso, os nossos testes acabam fugindo do nosso controle.

**[03:12]** Eles acabam deixando de ser testes de unidade, onde eu quero testar coisas específicas e virando, por padrão, um teste de integração. E nesse caso, eu quero primeiramente testar a unidade, depois a gente vai testar a parte de integração, a gente vai fazer end-to-end, mas eu quero mostrar aqui para vocês como que é possível a gente isolar realmente esse tipo de coisa. Um outro ponto também que eu quero falar para vocês daqui a pouco é sobre DTO ou Data Transfer Objects, porque como que as informações vão chegar para que o meu booking seja realizado ali no meio da história.

**[04:01]** Então, essas são outras questões que a gente tem que levar em consideração. Então, para a gente ir segu levar em consideração. Então, para a gente ir seguindo ali no nosso próximo vídeo, eu quero que você marque algumas palavras-chave, e essas palavras é o que a gente vai utilizar aqui durante todo esse capítulo. A primeira palavra-chave vai ser DTO, que é Data Transfer Object, que vai ser um tipo de objeto que ele vai transferir dados de uma camada para a outra. Segundo conceito que a gente vai falar, a gente vai falar sobre MOCs, que é como que eu consigo simular um comportamento de uma determinada classe para que ele não afete uma outra classe. E a gente vai falar sobre um outro conceito também chamando de SPICE, que vão ser necessários para a gente garantir que determinados métodos estão sendo chamados nas suas dependências.

**[04:56]** A gente vai ver tudo isso, fique tranquilo, mas é importante que você entenda o contexto que a gente está. Uma outra observação aqui no nosso código, se você perceber, dentro dessa nossa camada applications, o que eu fiz, eu criei uma pasta services e eu joguei tudo que a gente criou aqui dentro para a pasta services por hora, tá? Para que a gente não fique tudo jogado dentro da parte applications para a gente conseguir organizar as coisas um pouquinho mais. Beleza? Então, vamos nessa, galera, porque tem bastante coisa pra gente fazer. Vamos nessa.

---

← [Realizando mesmas operações para property](../m04-testando-outras-camadas/f410-m04-a05-realizando-mesmas-operacoes-para-property.md) · [Preparando teste para criação de booking](../m04-testando-outras-camadas/f410-m04-a07-preparando-teste-para-criacao-de-booking.md) →
