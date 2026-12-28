---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Teste de integração usecase CastMember"
aula: 2
titulo: "Testes integrados do caso de uso de get de castmember por id"
duracao: "04:24"
status: transcrita
conteudo_id: 9239
video_id: "c0592fd1-6691-4449-a77a-2f8dcd17e501"
temas: []
---

# Testes integrados do caso de uso de get de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Teste de integração usecase CastMember](f330-m19-teste-de-integracao-usecase-castmember.md)

← [Testes integrados do caso de uso de criação de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a01-testes-integrados-do-caso-de-uso-de-criacao-de.md) · [Testes integrados do caso de uso de delete de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a03-testes-integrados-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje vamos fazer o teste de uma outra classe, vamos seguir aqui, e vamos fazer o teste do nosso querido GetByIG. Assim como o do Create, eu vou fazer o seguinte, eu vou copiar essa classe de teste unitário, vou trazer aqui, vou criar o package, então a gente vai precisar do retrieve, dentro de retrieve são mais dois packages, o primeiro é o get e o segundo é o list, deixa eu só confirmar se é esse mesmo, dentro de get eu vou colar esse cara, e o sufixo não vai ser mais teste, vai ser IT, integration test.

**[00:55]** Ok, então vamos ajustar aqui os imports, ele é arroba integration test, não temos esse cara aqui mais, aqui vai ser auto-wired, e esse cara a gente vai trabalhar com a interface, esse cara a gente vai usar um spybin, e vamos injetar aqui também o CastMemberRepository, então auto-wired nele, vou mover ele pra cima aqui, beleza, então já tá pronto, vamos lá, agora, given a valid id, when calls get, CastMember should return it. Ok, vamos importar o fixture aqui, tem o CastMember, tem o IG dele, e é aqui que a gente tá mocando esse comportamento, na verdade, então a gente vai substituir, ao invés de mocar com o moquito, a gente vai inserir esse cara de fato no banco, então CastMemberEntity.from a member, a gente vai inserir esse cara no banco, save and flush, para garantir que a gente tem um cara persistido aqui, então vamos utilizar aqui o assertEquals, para verificar que no nosso banco de dados temos um repository.count, para garantir que a gente tem um cara aqui, ok, agora, depois disso a gente vai

**[02:35]** chamar o caso de uso, o caso de uso vai retornar um valor, já temos uma sequência de assertions aqui, ok, a gente tá verificando o findById, que ele foi chamado uma única vez com esse id, mas aqui a gente até pode colocar n, como a gente quer verificar que ele foi chamado apenas uma única vez, é do meu interesse saber se ele de repente não foi chamado com algum outro id que eu não tô sabendo, que é diferente do que eu passei, então vamos usar o n aqui para garantir que ele de fato só teve uma única caída até esse nosso gate, beleza, e por que não colocaram o eq também, é porque não precisa, porque com o eq a gente já tá meio que verificando aqui em cima, que ele tá sendo retornado, ok, ok, então aqui na verdade a gente não precisa mocar nada, por padrão, ao passar um id que não existe, a gente já vai receber, porque o próprio banco agora já vai retornar um notFound, bacana, então vamos rodar aqui a classe de testes, testes integrados, e excelente, então mais uma classe coberta, vamos dar uma olhada aqui como é que tá a do gênero, a do gênero tem bastante mocs, mas é isso aí, então mais uma classe coberta, espero que vocês tenham gostado,

**[04:21]** vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de criação de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a01-testes-integrados-do-caso-de-uso-de-criacao-de.md) · [Testes integrados do caso de uso de delete de castmember](../m19-teste-de-integracao-usecase-castmember/f330-m19-a03-testes-integrados-do-caso-de-uso-de-delete-de.md) →
