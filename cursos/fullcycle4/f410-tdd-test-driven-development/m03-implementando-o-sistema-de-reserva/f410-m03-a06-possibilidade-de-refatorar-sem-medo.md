---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Implementando o sistema de reserva"
aula: 6
titulo: "Possibilidade de refatorar sem medo"
duracao: "03:13"
status: transcrita
conteudo_id: 14890
video_id: "a74e978d-99c3-4c6c-b6c1-203f709cf52b"
temas: []
---

# Possibilidade de refatorar sem medo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Implementando o sistema de reserva](f410-m03-implementando-o-sistema-de-reserva.md)

← [Edges case](../m03-implementando-o-sistema-de-reserva/f410-m03-a05-edges-case.md) · [Cobrindo entidade User](../m03-implementando-o-sistema-de-reserva/f410-m03-a07-cobrindo-entidade-user.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre Edge Cases e também eu falei pra vocês que a grande sacada de quando você trabalha com TDD é você poder ter tranquilidade pra você refatorar e mexer nos seus códigos tá? Nesse nosso caso aqui né? Eu poderia refatorar isso que a gente acabou de fazer ou qualquer coisa desse tipo, né? Talvez sim, né? Mas a grande sacada aqui é, eu tenho medo de refatorar e quebrar minha aplicação, agora que eu tenho o teste, eu não tenho esse medo. Por exemplo, eu posso, se eu quiser aqui, criar um método, tá? Então vamos fazer isso aqui, ó. Private validate date, onde eu passo um start date, que é uma data, um end start date que é uma data um end date que é uma data, aqui pra mim e eu vou retornar void mesmo porque eu não preciso retornar nada porque o meu ponto aqui é fazer um throw e agora eu simplesmente posso fazer assim, ó if start date, ah, o meu copilot tá até me ajudando aqui, né?

**[01:06]** Deixa eu dar um atualizar aqui. Ele coloca, se o meu startDate for igual ao meu endDate, a data de início e término não podem ser iguais. E aqui ele coloca, se o meu endDate for menor que o startDate, a data de término deve ser posterior. Beleza? Ótimo. O que eu posso fazer simplesmente agora aqui no meu construtor? Eu posso chegar e colocar dis.validateDates, passo o start e o end date aqui para mim. Nossa, Wesley, que refatoração. Galera, é uma refatoração. Eu não deixei mais o meu construtor poluído. Eu criei um método específico pra fazer esse tipo de desse tipo de validação. A minha questão aqui é vamos ver se o meu teste passa. Passou meu teste? Galera, eu tô feliz aqui com a minha refatoração.

**[01:58]** Você consegue perceber que isso que eu fiz agora poderia ter dado errado, eu poderia ter esquecido, poderia ter digitado maior ou qualquer coisa desse tipo e talvez eu poderia encontrar qualquer tipo de problema. Mas como os meus testes já estavam passando, eu não tive mais medo de refatorar. Esse tipo de coisa, por mais que seja um exemplo muito pequeno, muito simples de refatoração, ele diz muita coisa. Quantas vezes você já não fez aquele algoritmo monstruoso e você não tem mais coragem de mexer porque você não sabe se ele vai quebrar ou não. Aqui, eu tinha certeza que se eu refatorasse, rodasse os testes, passassem, ele ia estar funcionando. E se eu fizesse, que se eu refatorasse, rodasse os testes, passassem, ele ia estar funcionando.

**[02:45]** E se eu fizesse, que nem eu fiz agora com o exemplo, tivesse errado na refatoração maior, eu já sabia que o meu teste não ia passar e eu fiz besteira. Então, está aqui uma ideia básica de como que esse fluxo que nos ajuda a refatorar a nossa aplicação, ele faz parte ali do Test Driven Development. Beleza? Então era isso que eu queria falar um pouquinho rapidamente pra vocês aí sobre refatoração. É isso aí.

---

← [Edges case](../m03-implementando-o-sistema-de-reserva/f410-m03-a05-edges-case.md) · [Cobrindo entidade User](../m03-implementando-o-sistema-de-reserva/f410-m03-a07-cobrindo-entidade-user.md) →
