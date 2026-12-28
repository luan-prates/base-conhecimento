---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes integração usecases categorias"
aula: 3
titulo: "Testes integrados do caso de uso de get de categoria por id"
duracao: "05:03"
status: transcrita
conteudo_id: 8474
video_id: "87ee6b43-f13d-4dff-bc5b-b54520216ea9"
temas: []
---

# Testes integrados do caso de uso de get de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes integração usecases categorias](f330-m07-testes-integracao-usecases-categorias.md)

← [Testes integrados do caso de uso de criação de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a02-testes-integrados-do-caso-de-uso-de-criacao-de.md) · [Testes integrados do caso de uso de delete de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a04-testes-integrados-do-caso-de-uso-de-delete-de.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. Então, dando continuidade aqui, na aula de hoje a gente vai fazer o teste integrado para o caso de uso de getById. Fechou. Então, vindo aqui na nossa estrutura de project, a gente tem o nosso teste que a gente fez na aula passada. A gente vai fazer agora do retrieve getById. Então, assim como a gente fez anterior, eu vou vir aqui getCategoryByIdUseCaseTest. Vou copiar este cara aqui e vou criar uma nova classe chamada IT, de Integration Test. Refletinha de bolo, então vamos colocar a anotação que a gente criou na Integration Test.

**[00:45]** Vamos injetar o getCategoryByIdUseCase, vamos injetar o categoryRepository e deixa eu ver se aqui tem algum tipo de verify importante. Tem o troll. Bacana, então a gente vai precisar também do nosso categoryGateway. Legal, então esse cara aqui como a gente viu é o SpyBin, esse cara aqui é AutoWired e esse cara aqui é AutoWired. Beleza, vamos lá, vamos fazer da mesma forma como a gente fez o anterior. Vamos copiar o primeiro teste. Passar pra cá, deixa eu colar só o menu pra vocês focarem no centro da tela aqui.

**[01:35]** Beleza, given a value de id, when calls getCategory should return category. Criamos a categoria, aí aqui a gente já tinha o primeiro detalhe que é o seguinte. Esse cara a gente precisa persistir, então categoryRepository.saveAndFlush, categoryJPAEntity.fromACategory. E aí a gente pode extrair esse cara pro método save. A gente vai criar um método save aqui embaixo só pra facilitar. E inclusive esse cara aqui pra ficar mais legal ainda e mais útil. No caso a gente não vai usar agora, mas nas próximas aulas vocês podem fazer da mesma maneira.

**[02:23]** A gente pode usar aqui uma lista, a gente recebe uma lista e salva tudo. Então basicamente a gente vai fazer assim, list.offCategory, então a gente vai criar uma lista a partir daquele cara. Ou a gente pode usar arrays.string, também funciona. Daí a gente vai mapear pra categoryJPAEntity.from e depois disso a gente vai chamar o list. E a gente vai passar esse cara aqui para o método saveAllAndFlush. Agora aqui a gente vai deixar void porque a gente não vai retornar mais nada.

**[03:15]** A gente simplesmente vai persistir todas as categorias que for passado aqui. Então, ok, cadê, cadê, cadê, save. Salvamos do banco esse cara. Aqui a gente não precisa mais verificar. A gente vai execute passando o id e fazer os asserts normal. Então tá tudo ok o resto. A gente tirou mock do findById porque agora o findBy vai ir até o banco pra verificar. E adicionamos o save pra persistir a informação antes. Então é um mock direto lá no banco. Se a gente olhar aqui, então vamos colapsar. Subiu toda a aplicação. Fez o insert e depois fez o select. Então, bacana.

**[04:01]** Vamos agora para os outros testezinhos aqui. Vamos passar logo os últimos dois. Cola aqui embaixo. Beleza, então o findById a gente também não vai mockar mais. Ele vai de fato não encontrar esse id porque ele não vai existir no banco. E agora esse cara a gente vai sim fazer, mas fazer da outra maneira. Então doTroll, tem que fazer invertido porque ele é um spybin. doTroll, when, categoryGated, findById. Show de bola. Vamos rodar aqui todos os testes da classe. InstantiatingTests e show de bola, todos os testes passaram.

**[04:52]** E agora o nosso getCategoryById useCase também está testado e integrado com o repository. Fechou? Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do caso de uso de criação de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a02-testes-integrados-do-caso-de-uso-de-criacao-de.md) · [Testes integrados do caso de uso de delete de categoria](../m07-testes-integracao-usecases-categorias/f330-m07-a04-testes-integrados-do-caso-de-uso-de-delete-de.md) →
