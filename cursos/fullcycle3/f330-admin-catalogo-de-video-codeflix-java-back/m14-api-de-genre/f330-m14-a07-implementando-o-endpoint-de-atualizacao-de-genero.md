---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 7
titulo: "Implementando o endpoint de atualização de gênero"
duracao: "03:54"
status: transcrita
conteudo_id: 8871
video_id: "63beaf6c-2101-4864-ad18-2730329fd59f"
temas: []
---

# Implementando o endpoint de atualização de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes integrados do endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a08-testes-integrados-do-endpoint-de-delete-de-genero.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do método de atualizar um gênero por ID. Então vamos lá, vamos até o General Controller. A gente precisa ir lá para o topo e trazer o nosso caso de uso. Update General Use Case. Legal, vamos usar a IDE para adicionar o parâmetro novo. Então aqui, quebrar uma linha, show de bola. Agora a gente vai até, beleza, esse nosso Update. Então ele vai ser muito parecido aqui com o do Create. Então eu vou até copiar e trazer para cá. Agora a diferença que a gente vai modificar aqui é o Update General Command.

**[00:52]** Ok, então eu acho que o Categories vem antes, é isso. Ah tá, beleza, na verdade deixa eu só ver qual que vem antes. ID, Name, IsActive e o Categories. Então vamos passar ID, Name, IsActive e o Categories. Agora a diferença que a gente tem que fazer as tratativas aqui igual fizemos para o Criação. Então, Public List String Categories Returned. Diz .categories diferente de NULL. Diz .categories. Diz .categories diferente de NULL. Diz .categories diferente de NULL. Diz .categories diferente de NULL.

**[01:50]** Bacana, então agora está funcionando. Aqui a gente vai chamar o Update. Ele não vai retornar mais Created, ele vai retornar Ok direto. E é simples assim, está implementado. Vamos executar todos os nossos testes do General API. Opa, um falhou aqui. Vamos ver. Update, Perform Unprocessable Entity. Vamos só ver como é que está aqui. Mockbin, Ok. O que ele está reclamando? Ele lançou a exception, deixa eu ver.

**[02:41]** UAM, Update General, Verify. Vamos ver se é aqui que ele está. Porque como ele está com o Mockbin, ele não deveria. Ah, perfeito. O que acontece? Como a gente já estava lidando, ele já está retornando a exception aqui. Obviamente, porque ao chamar o General, a gente já... então vamos criar um aqui com o nome correto. Beleza. Ao chamar o New General, lembra que a gente estava lidando aqui agora? Então ele não deixa criar um General inválido, diferente de quando era com a categoria.

**[03:33]** A categoria podia fazer isso. Beleza, então agora sim, vamos executar todos os nossos testes. O que foi basicamente é colocar o nome correto aqui e depois simular um nome errado. Perfeito, agora sim passou. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) · [Testes integrados do endpoint de delete de gênero por id](../m14-api-de-genre/f330-m14-a08-testes-integrados-do-endpoint-de-delete-de-genero.md) →
