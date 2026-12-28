---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases de Genre"
aula: 10
titulo: "Implementando o caso de uso de delete de genre por id"
duracao: "02:00"
status: transcrita
conteudo_id: 8709
video_id: "66cc6af3-6e46-4842-8772-c3f671dcccbc"
temas: []
---

# Implementando o caso de uso de delete de genre por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases de Genre](f330-m11-usecases-de-genre.md)

← [Testes unitários do caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a09-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a11-testes-unitarios-do-caso-de-uso-de-get-de-genre.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E na aula de hoje a gente vai implementar de fato o nosso Gateway, né, de DeleteGeneraUseCase. Gateway não, né, é o nosso UseCase. Então vamos lá, para SearchMain, né, vamos aqui no nosso pacote principal, Genera. A gente vai criar um novo pacote aqui chamado Delete. E daqui a gente vai criar uma nova classe chamada DeleteUseCase. Isso aqui é DeleteGenera. Legal. Deixa eu colar isso aqui para a gente focar no centro da tela. Então vai ser uma classe abstrata que estende de UnityUseCase e que recebe uma String, né. Até pode ficar tudo junto aqui em cima.

**[00:47]** Legal. Dessa classe abstrata a gente vai ter o DefaultDeleteGeneraUseCase. Que estende DeleteGeneraUseCase. Implementa o método, então recebe um NID. Final. A gente já sabe que a gente precisa injetar o GeneraGateway. A gente sabe que precisa inicializar. Sabemos também que tem o Object.RequiresNull aqui. Tô de bola. E aí aqui sim, né, vai vir a nossa implementaçãozinha. Que na verdade é super simples, né.

**[01:33]** Então é GeneraGateway.DeleteById.GenerateFromNid. Tô de bola. Vamos lá na nossa classe de teste. Vamos executar todos os testezinhos aqui. E todos os testes passaram como esperado. Então é isso. Espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de delete de genre por id](../m11-usecases-de-genre/f330-m11-a09-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de genre por id](../m11-usecases-de-genre/f330-m11-a11-testes-unitarios-do-caso-de-uso-de-get-de-genre.md) →
