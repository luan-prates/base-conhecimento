---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Usecases categoria"
aula: 16
titulo: "Implementando o caso de uso de delete de categoria"
duracao: "01:52"
status: transcrita
conteudo_id: 8350
video_id: "e1862f0a-76b5-4de8-99c3-bae2b570ec52"
temas: []
---

# Implementando o caso de uso de delete de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Usecases categoria](f330-m04-usecases-categoria.md)

← [Testes unitários do caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a15-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a17-testes-unitarios-do-caso-de-uso-de-get-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo, muito bem-vinda a mais uma aula. E na aula de hoje a gente vai implementar de fato o nosso DeleteCategoryUseCase. Então, vamos abrir aqui, já vamos por a mão na massa. A gente tem o nosso teste não passando aqui porque está com dificuldade de compilação. Vamos criar um packagezinho aqui ó, Delete. E lembre-se sempre né, vamos trabalhar para uma abstração. Então, vamos criar a nossa abstração aqui, que estende de UnityUseCase, ele só recebe uma string, que em tese seria o id. E aqui a gente vai criar o default, a implementação padrão do DeleteUseCase, que estende esse cara, recebe o id e faz alguma coisa.

**[00:50]** Então, vamos já importar aqui o CategoryGateway, esse cara vai precisar de um construtor, então a gente já fez bastante vezes isso. ObjectsRequireNonNull, e aqui a gente vai chamar o CategoryGateway.DeleteById passando o CategoryId.FromNid passando a string. Combinado? Vamos ver agora se nossos testes passam. E todos eles passaram. Vamos ver se todos os testes da aplicação estão passando também. É interessante a gente executar todos os testes. Já passaram 26, e acho que já foram todos.

**[01:40]** Então, é isso né, é bastante simples, o Delete não tem muito segredo, é basicamente um proxy para o Gateway. E é isso então, vejo vocês na próxima aula.

---

← [Testes unitários do caso de uso de delete de categoria](../m04-usecases-categoria/f330-m04-a15-testes-unitarios-do-caso-de-uso-de-delete-de.md) · [Testes unitários do caso de uso de get de categoria por id](../m04-usecases-categoria/f330-m04-a17-testes-unitarios-do-caso-de-uso-de-get-de.md) →
