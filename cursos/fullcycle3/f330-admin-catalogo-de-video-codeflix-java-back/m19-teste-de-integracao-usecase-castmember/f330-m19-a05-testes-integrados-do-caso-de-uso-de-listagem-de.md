---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Teste de integração usecase CastMember"
aula: 5
titulo: "Testes integrados do caso de uso de listagem de castmember"
duracao: "08:43"
status: transcrita
conteudo_id: 9242
video_id: "db66e22b-114d-4918-8fd0-ea5262300995"
temas: []
---

# Testes integrados do caso de uso de listagem de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Teste de integração usecase CastMember](f330-m19-teste-de-integracao-usecase-castmember.md)

← [Testes integrados do caso de uso de atualização de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a04-testes-integrados-do-caso-de-uso-de-atualizacao.md) · [Criando controller de castmember](../m20-api-de-castmember/f330-m20-a01-criando-controller-de-castmember.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai fazer o teste integrado do último caso de uso que está faltando, que é o de listagem de Cast Members. Então, bora lá. Assim como os outros, a gente vai começar vindo até aqui nos testes unitários da camada de Application, e vamos copiar a classezinha que a gente quer fazer de maneira integrada. Vamos trazer pra cá, e vamos mudar o sufixo dela. Bacana. Vamos focar aqui no centro da tela, e vamos corrigir essa classe. Então, receitinha de bolo, que é IntegrationTest, e não tem esse cara aqui.

**[00:45]** Vamos injetar a interface que a gente quer testar, e esse aqui, o nosso Gateway, ele é um SpyBean. Agora a gente também vai precisar do repository para fazer o setup dos mocs no banco de dados. E esse cara aqui sai daqui. Beleza. Então, vamos importar o fixture aqui. Ele vai ser utilizado. Ok. Então, a gente já criou os Cast Members mocs. A gente tem que persistir esses caras. Cast Member Repository. Save all and flush.

**[01:33]** E aí vamos usar members.string.mapCastMemberJPA.from.toList Beleza. Então, a partir daqui, todos os caras estão no banco de dados. A gente pode fazer um assert. Vamos usar assert="2 == dis.CastMemberRepository.count". Então, beleza. Temos dois caras no banco de dados aqui. Expected Page 0 per Page 10. Terms. Esse Terms aqui, na verdade, é vazio. A gente não quer filtrar por nada. Created Yet, para o sort. Direction Ask. Total 2, que é o quanto tem aqui no banco.

**[02:25]** When. Esse moc do Moquito a gente não precisa mais. Tampouco vamos precisar disso, então. E aí a contagem. E aqui a gente vai fazer a verificação dos itens da maneira correta. Para que a gente não tenha nenhum problema com a ordenação. Então, expectedItems.size == actualItems.size E aí, ee.expectedItems.containsAll dos itens ali. Beleza. E aqui foi chamado uma única vez com qualquer query.

**[03:14]** Even if it is a query, when it calls, this means that it should return. Ok. Então, aqui basicamente. Deixa eu trazer ele aqui para baixo. Como a gente não persistiu nada no banco, a gente não vai precisar desse cara. Não vamos precisar desse cara. E eu vou trazer aqui que a contagem está zero. Então, realmente não tem nada no banco aqui. E aqui a gente vai usar um N. Beleza. Even if it is a query, when it calls and throws a random exception, it should return an exception. Tirar esse algo aqui. Ok. Aqui a gente tem que mudar. Como o CastMemberGate é um SpyBean, então ele é um objeto que existe de verdade no contexto do Spring, a gente não pode usar o M dessa forma, porque a gente está chamando de fato o método findAll passando um objeto dummy, que no caso vai passar um NULL.

**[04:14]** Então, para a gente mocar com o Spy, a gente precisa usar a maneira inversa, que é primeiro com o doThrow. DoThrow, doReturn, doAnswer. Esse o M logo de cara, é só para cenários onde a gente usa o Mock. Belezinha aqui. Então, invertemos esse cara e ele vai retornar. E aqui a gente verifica que só foi chamado uma única vez mesmo. Legal. Então, vamos rodar aqui todos os nossos testes na nossa classe. Para garantir que está tudo passando bonitinho. E perfeito.

**[05:08]** Então, nossa classe também está testada, bonita e bacana. Agora vamos fazer o seguinte. Eu já estou com o meu Docker de pé aqui. Eu vou rodar todos os testes que temos na aplicação. Desde Domain, até de Application, até de Infraestrutura. Então, pode demorar um pouco, mas já foi tanto os de Domain quanto os de Infraestrutura, eu acho. Ou ainda não. Vamos expandir aqui para ver os que já foram. Bom, já foram os de Domain e já foram os de Application. Então, agora a gente está começando os de Infraestrutura. Que são os mais demoradinhos. Beleza. Já foram 118 bonitos aqui de Infraestrutura.

**[06:01]** Agora a gente está rodando os testes integrados da parte de casos de uso dentro de Infraestrutura. Ok. Já foram 155. Agora vai começar os últimos, que são os end-to-end. São os mais demorados mesmo. Mas estamos quase lá. Então, quase que todos os testes já passaram. Só os end-to-end que são um pouquinho mais demorados.

**[06:48]** Subcontainer. Opa! End-to-end de categoria passou. Excelente. Agora vai ser o end-to-end de gênero, que a gente tem. E a última suite de testes aqui. Olha como o teste end-to-end é demorado.

**[07:49]** É por isso que não pode ter muito na aplicação, porque senão a pipeline de teste começa a demorar muito tempo. É por isso que é bom seguir sempre a pirâmide prática, né? Olha lá. Beleza, agora foram os end-to-end de gênero também. E agora a gente vai fazer o teste end-to-end. É por isso que é bom seguir sempre a pirâmide prática, né? Olha lá. Beleza, agora foram os end-to-end de gênero também. Ah, ainda tinha os testes de API, ainda tinha outros testes de infraestrutura. Mas todos passaram com sucesso. 267 na nossa aplicação. Muito bacana. Eu não sei por que está mostrando esse 15 segundos aqui. Talvez seja do último teste, porque demorou pacas. Demorou pacas.

**[08:36]** Bom, é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de atualização de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a04-testes-integrados-do-caso-de-uso-de-atualizacao.md) · [Criando controller de castmember](../m20-api-de-castmember/f330-m20-a01-criando-controller-de-castmember.md) →
