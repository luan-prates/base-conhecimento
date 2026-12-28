---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 4
titulo: "Testes e2e de get de castmember por id"
duracao: "09:46"
status: transcrita
conteudo_id: 9288
video_id: "9af0db84-db36-4fd5-9563-fbc90e28e2ec"
temas: []
---

# Testes e2e de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e da listagem de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a03-testes-e2e-da-listagem-de-castmember.md) · [Testes e2e de atualização de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a05-testes-e2e-de-atualizacao-de-castmember-por-id.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o teste end-to-end de recuperar um Cast Member por ID. Então, bora lá! A gente já tem vários testezinhos aqui, né, então eu vou copiar esse de cima, porque ele vai ser próximo, de certa forma. Mas a gente tem um teste novo pra criar lá no MockDSL. Então, as a catalog.admin I should be able to get a Cast Member by its identifier. Bacana! Então, a gente vai precisar do given a Cast Member, só que a gente vai usar o nosso querido final var expectedName aqui.

**[00:47]** Então, fixture.name, expectedType, fixture.castmember.type. Legal! E aí a gente vai usar esse cara aqui. Então, expectedName, expectedType. Excelente! A gente até pode criar um outro a mais aqui. fixture.name, fixture.castmember.type. Só pra deixar no banco mesmo, pra garantir que a gente tá pegando de fato esse primeiro aqui, que é o get por ID tá vindo corretamente. E a gente vai precisar desse cara, né, actualId igual a esse cara aqui. Então, castmemberId aqui. Beleza!

**[01:33]** Agora, esse list a gente não vai precisar, eu vou remover. O que a gente vai precisar é do querido retrieveAcastMember. Então, retrieveAcategory, só que a gente vai precisar de um para Cast Member. Então, vamos vir aqui, copiar o retrieve e passar lá pra cima. retrieveAcastMember. E aí, castmembers aqui. A resposta é castmemberResponse. E ele retorna um castmemberResponse. E aqui, eu reparei que a gente deixou genérico, mas esse cara não deveria ser genérico.

**[02:18]** Esse cara deveria receber um castmemberId mesmo. O genérico tem que ser dentro aqui do retrieve. Esse cara recebe o identifier genérico. E esse cara recebe o castmemberId, porque é o id dele. Vamos aproveitar e já corrigir para os outros também. Retrieve, de categoria é categoryId. Update, categoriaId. Delete, opa, tem o delete também? Cadê o delete? Delete lá em cima, categoriaId. Agora, pro gênero, é gêneroId. Retrieve, gêneroId. E o update vai ser gêneroId também. Beleza, já temos o nosso retrieve aqui. RetrieveCastMember, recebendo um castmemberId.

**[03:08]** FinalVar, actualMember aqui. E agora a gente vai trazer os assertions pra cá. Vamos fazer as verificações. Eu vou até subir pra copiar esse carinha aqui pra facilitar. Vamos trazer ele lá pra baixo. Então, expectedName, actualName. Type, createdAt, updatedAt. E esse aqui, esse aqui na real vai ser igual também, porque a gente não fez nenhum put. Então ele tem que ser igual também. ExpectedType, ah tá. Como a gente tá retornando uma string aqui, a gente precisa usar o name pra comparar.

**[03:54]** Beleza, então esse é o cenário feliz. Agora vamos fazer também um cenarinho infeliz. Onde a gente tá criando aqui três castmembers. I should be able to... Essa é a catáloga de mim. I should be able to get a castmember... Tá, vai ser diferente. I should be able to see a treated error by getting a not found castmember. Beleza, então a gente... Esse expected aqui não precisa. Vamos deixar só dois aqui, vai ser diferente. E aqui a gente vai usar o castmemberId.from123.

**[04:40]** Beleza, então ele vai ter aqui o nosso retrieve. Só que ao invés de usar o retrieve, a gente vai fazer igual fizemos aqui pro de cima. Que é given a castmember result. Retrieve a castmember result. E aí aqui vai ser um result actions. Aqui o retrieve vai ser retrieve result. E aí ele vai retornar direto isso aqui. Então vamos mudar, a gente não precisa mais de classe. A gente não precisa mais disso aqui.

**[05:25]** Ele vai retornar um result actions. E é esse cara que a gente vai usar lá em cima. Então aqui. E aí também não precisamos mais desse cara aqui. Beleza, então vamos usar ele. A gente também nem precisa mais disso aqui. A gente vai usar ele direto e colocar os unexpected aqui. E vamos esperar que ele seja um not found. Excelente. E vamos esperar também que ele tenha um JSONPath. Com uma mensagem, um message. Equal to castmember with id 123 was not found.

**[06:17]** Aí, show de bola. Então vamos rodar aqui todos os testes novamente para garantir que todos eles estão passando. Principalmente esses agora recém criados de get. Então vamos revisar aqui. As IKs logo admin should be able to get a castmember by its identifier. Verificou que o conteúdo está rodando, não tem ninguém cadastrado. Criamos aqui três carinhas diferentes. Por último a gente vai usar o ID dele para recuperar. E fazer uma verificação dos valores recuperados aqui. Legal. As IKs logo admin should be able to see a treated error. Todos os testes menos esse passou. E ele não passou, vamos ver. Ah tá, não passou porque faltou uma coisinha aqui.

**[07:06]** Vamos dar uma olhadinha como é que está os outros. Só para a gente ver o quão importante é isso e acabou passando despercebido. Então nos outros, vamos lá de categoria por exemplo. Nos responses da vida a gente usou o JSON property. No genre, nos modelos de response também utilizamos. Por que a gente está tendo que colocar esse cara aqui? Porque a gente está usando no teste end-to-end essas entidades para fazer a serialização. Não só a deserialização.

**[07:51]** Então por isso que a gente precisa colocar o JSON property aqui. Por conta de um probleminha que ainda está acontecendo com as record classes. E o nosso Jackson que é o FasterXML ou a implementação de Jackson. Que é a lib que faz serialização e deserialização. Ela só consegue usar um record class para fazer a deserialização. Que é converter do JSON para objeto. Quando tem esses JSON properties falando aqui. Principalmente esses caras que a gente declara como CamelCase. Mas ele no JSON vira SnakeCase. Então esses caras aqui precisam.

**[08:38]** UpdatedAt e CreatedAt aqui. Deixa eu ir lá na listagem e vamos fazer a mesma coisa. Deixa eu trazer esse cara aqui. Trazer esse, trazer esse, trazer esse. ID, Name, Type, CreatedAt, CreatedAt, CreatedAt. Beleza. Vamos rodar os testes novamente. E agora vai passar. Inclusive até já fizeram uma pergunta sobre isso na nossa plataforma. Eu respondi também. E eu eventualmente sempre acabo me esquecendo. Porque passa mesmo de esquecer o JSON property.

**[09:26]** Mas quando a gente pega esse erro de não foi possível setar um valor para uma propriedade final. É justamente por conta disso. Perfeito. Agora foi. Aprendemos um erro novo. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes e2e da listagem de castmember](../m21-testes-e2e-de-cast-member/f330-m21-a03-testes-e2e-da-listagem-de-castmember.md) · [Testes e2e de atualização de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a05-testes-e2e-de-atualizacao-de-castmember-por-id.md) →
