---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 11
titulo: "Testar e implementar o update genre"
duracao: "06:01"
status: transcrita
conteudo_id: 8030
video_id: "4fc1fb66-bbe0-4839-954e-0a34e3e5f20a"
temas: []
---

# Testar e implementar o update genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testar e implementar o pagination genres](../m12-infrastructure-genres/f338-m12-a10-testar-e-implementar-o-pagination-genres.md) · [Testar exception notfound update genre](../m12-infrastructure-genres/f338-m12-a12-testar-exception-notfound-update-genre.md) →

## Transcrição

**[00:00]** Vamos agora então implementar o nosso update. Antes disso vamos fazer obviamente nossos testes. Vamos aqui para o nosso teste, o nosso Django Locally Repositor Test. Vamos para o nosso teste update. Então aqui é o nosso teste update. O que a gente tem que fazer? Tem que ter um gem, porque para atualizar algo tem que existir esse algo primeiro. Vou persistir algo no banco. Aí eu vou ter que criar uma entidade, ou seja, eu preciso passar uma entidade para o meu repositório, ou seja, para o método update do repositório.

**[00:48]** Aqui eu pego o nosso Entity, Entity Genre, vamos buscar o meu Entity Genre, mas eu vou criá-lo já com dados que existem de verdade, ou seja, dados que já foram persistidos. Preparando para o ID, a gente passa o meu UUID, presta bastante atenção na hora de importar esse UUID, que tem que ser justamente o nosso Validobrick. Aí a gente passa o ID que está no banco. Próximo, a gente tem que passar o Name, o Name que está persistido no banco. Tem que passar o Executive, eu pego o Executive, eu pego o Executive no banco, eu tenho que fazer o Cache aqui, e por último o nosso CreateApp.

**[01:54]** Aí eu pego a data que foi persistida no banco, o NewDateTime, onde eu passo a data que foi persistida no banco. Aqui é justamente o valor da coluna CreateApp. Perfeito, então nós já temos a entidade que eu vou atualizar aqui. Aqui eu pego a nossa entidade, chamo o meu Update, vou passar o novo nome que eu quero colocar, chamado, por exemplo, NewName. Beleza, agora eu já tenho a entidade com os valores atualizados, no caso o nome atualizado. Nesse Update eu atualizo apenas o Name, perfeito? E agora a gente pega o nosso Repositor, então diz Repositor, chamo o método Update, e passo a entidade com os valores atualizados.

**[02:52]** Temos aqui o nosso Response. O que a gente já pode verificar? Posso verificar se está retornando já com o valor do nome atualizado. Então eu passo o Inviso, acerto o Equals, e o que é esperado? Que o Name seja igual a esse nome que eu passei aqui. Esse é o valor esperado, e esse aqui é o que a gente tem. Lembrando que isso aqui é o retorno da entidade com os valores que foram persistidos no banco. Beleza, o que mais eu posso verificar? Posso verificar se no banco existe algo com esse nome aqui. Não vou chamar de New Name, vou chamar de Name Updated. Vou verificar se lá no banco, acerto o Database REST, na tabela Generals, existe algo cujo o Name é este Name aqui.

**[04:00]** Se você quiser utilizar esse cara aqui, embora seja desnecessário, verificar se antes tinha algo com o nome, com esse nome aqui, com o nome genérico, embora a gente saiba que existe, porque é a Factor Grain, você representaria esse cara aqui. Simplesmente colocando o nome que já tinha para verificar depois se atualizou. Esse aqui já está ok para a gente. Se eu rodar, obviamente não vai passar e não tem que passar mesmo. Não passou. Beleza. Vamos abrir aqui a nossa explosiva. E vamos implementar o nosso Update. O Update aqui, embora a gente vai receber uma entidade que realmente exista no banco, porque teoricamente o nosso Use Case vai ter a garantia que ele vai chamar o nosso Find Out, mas é interessante a gente estourar essa aqui para que um caso passe por acaso, por exemplo, um ID inválido. Então eu vou fazer essa mesma verificação aqui, embora ela se torne opcional.

**[04:48]** No caso ela vai testar um pouco mais o banco, vai fazer um consulta mais, mas... Enfim. É importante você saber que existem essas opções. Então aqui a gente pega o nosso General ID. Eu vou falar que não existe esse General ID. Beleza. Então se existe, eu vou atualizar no banco. General Update. E aqui eu passo as novas informações. Vou fazer até mais um Name. Aqui eu passo General Name. Beleza. Atualizei no banco. Eu vou fazer aqui um General Refresh.

**[05:35]** Isso aqui é simplesmente para reconsultar, ou seja, está praticamente fazendo isso aqui de novo, para trazer os valores atualizados, no caso o nome atualizado. E por último, a gente pega um Return. O General. Onde a gente pega o General que está persistido no banco. Só isso. Beleza. Volta aqui e roda de novo. Passou. De primeira. Então é isso aí.

---

← [Testar e implementar o pagination genres](../m12-infrastructure-genres/f338-m12-a10-testar-e-implementar-o-pagination-genres.md) · [Testar exception notfound update genre](../m12-infrastructure-genres/f338-m12-a12-testar-exception-notfound-update-genre.md) →
