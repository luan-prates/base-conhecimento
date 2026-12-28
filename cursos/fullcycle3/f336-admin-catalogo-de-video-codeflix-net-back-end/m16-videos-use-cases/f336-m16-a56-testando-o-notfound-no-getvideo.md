---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 56
titulo: "Testando o NotFound no GetVideo"
duracao: "04:22"
status: transcrita
conteudo_id: 10086
video_id: "92f81a60-dcc5-4b06-926e-60f92c8e6f61"
temas: []
---

# Testando o NotFound no GetVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Refactoring criando o VideoModelOutput](../m16-videos-use-cases/f336-m16-a55-refactoring-criando-o-videomodeloutput.md) · [Testando o GetVideo com um video que possui todas as propriedades](../m16-videos-use-cases/f336-m16-a57-testando-o-getvideo-com-um-video-que-possui-todas.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais um auto. Na tal, o que a gente vai dar para o segmento, né, com os nossos testes ali do do use case de get video, vamos lá nos nossos testes unitários, application, video, create, delete, get video, ok? Aqui a gente testou, né, o caminho feliz, mandou, deu tudo certo, ok? Há outro teste que a gente pode fazer também, é quando ele vai retornar, né, com relacionamentos. Que é um outro teste legal de se fazer. E também, mais antes, a gente vai fazer o teste referente a quando ele não encontra. Ele vai dar um exception e a gente precisa pegar esse exception aqui. Então a gente vai fazer esse teste referente a quando ele não encontra aí. Para ver se o exception realmente está voltando aqui, né. Então...

**[00:47]** Close exception when found. Ok. E aí esse exception vai vir direto do repositório. Aqui eu nem preciso descar o example video aqui. O repositório mostra que eu vou precisar, sim, né. Aí o get, com qualquer git, na verdade, aqui eu posso dar um isany git. Qualquer id aqui, apesar de dar o exception. E ele vai retornar, na verdade ele não vai retornar, ele vai jogar um exception, né. Vai ser um true async. E aí o que ele vai jogar aqui vai ser um new not found exception.

**[01:38]** Vamos ver se aparece aqui o nós, não é o dll, não. Vou usar application, isso, not found exception, né. E aqui eu vou colocar uma metade de qualquer, que vai ser a video, video not found. E aqui, então, né, use case, a gente vai criar um use case aqui, com esse mod. Vou passar aqui um id qualquer. New video. Bom, e aí, aqui em vez do output, eu vou fazer um var action, igual a gente estava fazendo. Beleza, e aqui eu posso falar com o action, né.

**[02:25]** Action.should. Shows async. E aqui, né, eu falo que ele vai retornar o que? Vai retornar o nosso not found exception. Ponto, with message, e aí a mesma mensagem que a gente colocou ali. Video not found, video not found. Quero garantir também, né, que ele chamou o nosso repositório. Então, repository, verify all. E aqui vai ter que ter um await, né. Await. Belezinha.

**[03:11]** Só dar um rebuild. Aqui, na verdade, nem precisa, na hora que a gente rodar o teste já vai dar o rebuild. True exception not found, beleza. Vamos ver se já está acontecendo, já é o comportamento esperado. É pra já ser o comportamento que acontece, né. Vamos só rodar pra ver. Então, e novamente, né, isso é importante, claro, né. Poxa, a gente já sabe que vai chegar o exception aqui, porque a gente conhece a implementação. Mas a gente está fazendo esse teste pensando no longo prazo, né. Pensando no futuro, que se alguém alterar a gente tem que continuar com esse comportamento. E perfeito. Está rodando, o comportamento executado ali é o que a gente queria mesmo, é o que a gente esperava. Então, show. A gente já fecha aqui esse true exception not found. E bom, essa aqui vai ser uma aula curta mesmo, mas só esse cara.

**[03:57]** Na próxima aula a gente parte ali pra testar os relacionamentos. E se o meu carinha aqui, ele tivesse várias categorias, ele tivesse vários cache members, vários genres. Ele tivesse também todos os arquivos. A gente precisa confirmar se quando ele tem tudo, vai tudo mapear certinho. Que é o que a gente vai fazer na próxima aula, beleza? Bom, muito obrigado por estar comigo na próxima aula e até a próxima. Abração, valeu.

---

← [Refactoring criando o VideoModelOutput](../m16-videos-use-cases/f336-m16-a55-refactoring-criando-o-videomodeloutput.md) · [Testando o GetVideo com um video que possui todas as propriedades](../m16-videos-use-cases/f336-m16-a57-testando-o-getvideo-com-um-video-que-possui-todas.md) →
