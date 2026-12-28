---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "API de Genre"
aula: 5
titulo: "Implementando o endpoint de get de gênero por id"
duracao: "01:57"
status: transcrita
conteudo_id: 8869
video_id: "b1245244-bdbf-41c7-acbe-77fb0bf7c11a"
temas: []
---

# Implementando o endpoint de get de gênero por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [API de Genre](f330-m14-api-de-genre.md)

← [Testes integrados do endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a04-testes-integrados-do-endpoint-de-get-de-genero.md) · [Testes integrados do endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer a implementação do GetGeneraById. Então vamos lá até o nosso controller. A gente precisa injetar aqui o nosso querido use case, então GetGeneraById. Vamos aproveitar e usar a IDE pra adicionar, pra facilitar. E a gente já quebra uma linha aqui, põe aqui como final. Legal, agora a gente tem que ir até aqui. Então diz GetGeneraById execute passando o id que veio. Só que como ele retorna um output e a gente espera retornar o response, a gente precisa chamar o nosso querido GeneraAPIPresenter.present pra gente esse cara. Então vamos executar aqui os nossos testes pra ver.

**[00:57]** A gente deveria passar tudo. Passa tudo. Opa, os dois falharam. Então, isActive, expected um id, mas foi falso. Então vamos ver. Ah tá, expected isActive. E o outro, ele tá falando aqui, arguments, passou uma coisa e tava esperando. Ah tá, aqui o expected id é o GeneraID. Então nesse caso a gente tem que chamar o GetValue aqui também. E passar o value e não o objeto GeneraID. Vamos executar aqui agora os nossos testes.

**[01:48]** E excelente, todos passaram, GetById também finalizado. Espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de get de gênero por id](../m14-api-de-genre/f330-m14-a04-testes-integrados-do-endpoint-de-get-de-genero.md) · [Testes integrados do endpoint de atualização de gênero](../m14-api-de-genre/f330-m14-a06-testes-integrados-do-endpoint-de-atualizacao-de.md) →
