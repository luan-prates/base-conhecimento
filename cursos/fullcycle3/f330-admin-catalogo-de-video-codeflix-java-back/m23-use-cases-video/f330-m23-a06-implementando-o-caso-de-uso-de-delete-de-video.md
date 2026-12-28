---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Use cases Video"
aula: 6
titulo: "Implementando o caso de uso de delete de vídeo por id"
duracao: "01:56"
status: transcrita
conteudo_id: 9469
video_id: "7f7efc1c-a8c1-4b89-8846-3a213cf741ed"
temas: []
---

# Implementando o caso de uso de delete de vídeo por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Use cases Video](f330-m23-use-cases-video.md)

← [Testes unitários do caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a05-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a07-testes-unitarios-do-caso-de-uso-de-get-de-video.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula e na aula de hoje a gente vai implementar de fato o DeleteVideoUseCase. Então, bora lá, vamos até copiar esse cara aqui, vamos lá pra cima no Video, Delete, vamos criar uma classe aqui DeleteVideoUseCase. Ela vai ser uma classe abstrata que extende de UnitUseCase, ou seja, um caso de uso que não tem retorno. Beleza, a gente vai então aqui trazer o DefaultDeleteVideoUseCase, ele extende o DeleteVideoUseCase, implementa os métodos, a gente sabe que a gente precisa do nosso VideoGateway, então o VideoGateway, vamos utilizar da IDE pra injetar aqui pra gente, vamos garantir que não vai ser nulo, e aí aqui a gente tem o ID, e a gente vai simplesmente diz VideoGate.DeleteByID VideoID.FromUnID. Perfeito, vamos rodar aqui então todos os nossos testes e ver o que está passando, e excelente, os três vídeos passaram, os três vídeos não, os três testes passaram, vamos revisitar aqui então, a gente criou o DeleteVideoUseCase que extende UnitUseCase, então ele recebe uma string e não retorna nada, a implementação basicamente simples, bastante simples, então injetando o

**[01:45]** VideoGateway e fazendo um proxy pro DeleteByID. É isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de delete de vídeo por id](../m23-use-cases-video/f330-m23-a05-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de vídeo por id](../m23-use-cases-video/f330-m23-a07-testes-unitarios-do-caso-de-uso-de-get-de-video.md) →
