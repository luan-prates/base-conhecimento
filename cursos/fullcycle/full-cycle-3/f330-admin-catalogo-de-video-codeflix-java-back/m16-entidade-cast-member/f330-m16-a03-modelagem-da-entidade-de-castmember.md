---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Cast Member"
aula: 3
titulo: "Modelagem da entidade de castmember"
duracao: "10:17"
status: transcrita
conteudo_id: 8967
video_id: "0356a651-4b9e-4a86-a56e-bf0ccd5227a5"
temas: []
---

# Modelagem da entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Cast Member](f330-m16-entidade-cast-member.md)

← [TDD da nova entidade de castmember](../m16-entidade-cast-member/f330-m16-a02-tdd-da-nova-entidade-de-castmember.md) · [TDD das validacoes de castmember](../m16-entidade-cast-member/f330-m16-a04-tdd-das-validacoes-de-castmember.md) →

## Transcrição

**[00:00]** Olá sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai começar os Baby Steps da implementação de Cast Member. Na aula passada a gente fez esse primeiro TDD com o que a gente espera que a classe tenha, o básico do que a gente espera. Vamos fazer a primeira implementação para fazer esse teste passar, depois voltar aqui e cobrir com mais testes, testes dos comportamentos todos para aí então a gente ir avançando pouco a pouco. Perfeito? TDD é assim, a gente faz um pouquinho, faz a implementação, faz o teste passar, faz um pouquinho, implementação e assim por diante. Então vamos lá, eu vou abrir aqui o nosso main, main java, aqui a gente vai criar um package, um packagezinho, Cast Member, e aqui a gente já vai criar algumas entidades, então, Cast Member, a gente vai precisar Cast Member, Member ID, vamos já criar tudo, o pacote completo, Cast Member Validator, Cast Member Type, e a gente testa para criar o gate depois. Então beleza, vamos começar trabalhando primeiro aqui no ID, tornar ele um Valid Object do nosso querido TDD, e para isso a gente já faz igual o outro que é Extents de Identifier. Beleza, então ele vai ter aqui uma

**[01:45]** variável imutável, então private finalStringValue, a gente vai ter um construtor privado para esse cara, então, finalStringValue NID, objectRequiresNameNull, this.value igual a NID. Beleza, agora a gente vai ter os nossos queridos métodos helpers, né, então eu vou até copiar aqui do categoria ID, porque isso aqui não muda, trazer pra cá, só que eu vou referenciar aqui tudo que é categoria ID para um Cast Member ID. Beleza, e o Nick, from e o from, show de bola, então aqui no getValue, this.value, e agora a gente vai fazer o equals e o hashCode, então a gente também pode copiar daqui, não tem problema, a única coisa que a gente vai fazer é mudar esse cara aqui, show de bola.

**[03:07]** Beleza, o nosso ID está criado, agora a gente pode ir para o type, o type ele é um, ele não é uma classe, na verdade ele é um enum, ele é bem simples, então actor, director, beleza, super simples, já foi, agora a gente pode vir para o, fazer o básico do validator, né, então aqui, extendsValidator, vai ter o querido validate, ele vai ter um construtor que recebe, opa, que recebe o validationRender, e recebe também uma instância de Cast Member, deixa só eu ver a categoria, beleza, então finalCastMember, aMember, this.castMember igual a aMember, esse cara aqui ele é público, beleza, vamos ver, aí depois já tem os validate, as validações a gente vai fazer depois, a gente não precisa fazer agora, e vamos então por os finais do nosso querido Cast Member, a entidade de fato, então bora lá, deixa o palapisar para a gente focar aqui no começo dela, extendsAggregateRoot, passando o CastMemberId, ela vai ter aqui

**[04:49]** alguns atributos, então StringName, PrivateCastMemberType, e agora a parte de auditoria, né, createdAt, e updatedAt, beleza, vamos criar aqui o nosso construtor, e fazer o implement aqui do handler, bacana, protected, na verdade vamos deixar aqui, é tudo bem, protected mesmo, CastMemberId, aMember, na verdade esse construtor, ele não vai receber tudo, ele vai receber individualmente cada um dos nossos queridos atributos, né, então CastMemberId, finalString, aName, finalCastMemberType, finalInstant, createdACreationDate, e aUpdateDate, beleza, anId, this.name igual a name, this.type igual a aType, this.createdAt, this.updatedAt igual a updatedAt, e por último vamos chamar o nosso validate, ou melhor, vamos criar o selfValidate aqui, que ele vai ser igual fizemos para o nosso

**[06:42]** querido método de gênero, né, diferente da categoria que a gente fez uma validação desatrelada a criação, a gente estava permitindo a criação inválida do objeto depois, chamando a validação à parte, no gênero a gente fez uma validação direto no construtor, né, para garantir as invariantes, e aqui vamos colocar novamente direto no construtor também, né, então vamos criar aqui o nosso querido método private void selfValidate, finalVarNotification igual a notification.create, e a gente vai chamar o validate passando aqui o nosso querido Notification, e if Notification.hasErrors, throw new NotificationException, failed to create a aggregate cast member, passando o nosso querido Notification, bacana, então aqui a gente basicamente, new cast member validator, passando a handler, e ponto validate. Bacana, agora a gente precisa criar aqui os getters, então vamos criar os getters para tudo, beleza, e o update a gente vai fazer depois, então aqui por

**[08:30]** hora focamos na criação do nosso querido cast member, vamos voltar aqui para cá, falta a gente criar o nosso querido new member, então vamos criar aqui, public static cast member new member, esse vai ser o nosso factory método, string aName e finalCastMemberType aType, return finalVar aMember igual a newCastMember, aName, aType, vamos colocar os demais atributos aqui, então a gente vai precisar do id, finalVar aNid igual a CastMemberId.unique, e finalVarNow igual a InstantUtils.now, beleza, aNid, aName, aType, now e now, e aí esse cara na verdade a gente vai retornar ele direto, beleza, então criamos a implementação, vamos executar aqui o nosso teste para garantir que ele está passando e não deu outra, ele passou porque a gente fez tudo que era o esperado aqui para ele, todos os assertions bonitinho funcionando aqui para esse cenário feliz.

**[10:11]** Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [TDD da nova entidade de castmember](../m16-entidade-cast-member/f330-m16-a02-tdd-da-nova-entidade-de-castmember.md) · [TDD das validacoes de castmember](../m16-entidade-cast-member/f330-m16-a04-tdd-das-validacoes-de-castmember.md) →
