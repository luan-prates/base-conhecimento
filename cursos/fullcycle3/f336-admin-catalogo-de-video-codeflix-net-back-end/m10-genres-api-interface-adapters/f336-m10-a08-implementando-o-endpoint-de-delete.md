---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres API - Interface Adapters"
aula: 8
titulo: "Implementando o endpoint de delete"
duracao: "02:39"
status: transcrita
conteudo_id: 8691
video_id: "797d1f03-593b-4c02-bb14-3c6af251fda5"
temas: []
---

# Implementando o endpoint de delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres API - Interface Adapters](f336-m10-genres-api-interface-adapters.md)

← [Teste do endpoint de delete](../m10-genres-api-interface-adapters/f336-m10-a07-teste-do-endpoint-de-delete.md) · [Erro ao não encontrar item a ser deletado](../m10-genres-api-interface-adapters/f336-m10-a09-erro-ao-nao-encontrar-item-a-ser-deletado.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Nesta aula a gente vai dar prosseguimento aí e vai estar criando o... Implementando, de fato, o Delete, né? Que a gente fez o teste de Landpoint. Então, bora lá! Nosso Delete a gente pega aqui na API. Os Controllers. A gente já tem aqui o nosso Controller do Gems. A gente já tem o Get. Vou dar um Ctrl-C aqui, só pra facilitar algumas coisinhas, né? Já adiantar. Esse cara vai ser um Delete, então. Delete. Delete, ok. Vai receber um ID que vai ser um Delete. Ele pode responder com um 204 quando der certo. Vou apagar aqui e só colocar um 204, né? Quando der certo vai vir um 204. Ele não vai retornar nada quando der certo, então eu posso tirar esse cara e deixar só o status, né?

**[00:46]** Quando der algum problema, ele vai retornar um problema de Deus, aí um status code de 404 mesmo, ok? Aqui eu posso dar um Delete para o ID. Delete para o ID. Ok, vai pegar um ID from Route, isso mesmo. E aqui vai ser um MediatorStand new DeleteGemmaInput. Só pegar aqui. Ok, DeleteGemmaInput e um CancelationToken. Então, ele vai retornar um NoContent. NoContent. Deu tudo certo. Se ele chegar aqui é porque deu certo, então ele vai retornar um NoContent. Bom, em tese é isso aqui. Vamos ver, então, se vai rodar o nosso teste.

**[01:33]** Rodar o certo. Aqui deu errado, mas é da última, né? Vamos ver essa. Rodar. E tá lá, deu certinho. Então, bom, o teste foi bem mais complicado aí do que a própria implementação, mas é bom aí eu fazer o teste de end-to-end para ver se tá deletando bonitinho, certinho, né? Aqui ele voltou no Delete porque eu dei dois cliques, né? Mas então o nosso método de delete tá aí, tá implementado, ok? Na próxima aula a gente vai testar para ver se quando der ruim ele vai realmente retornar um 404 ali, belezinha. E aí acredito que... Ah, na verdade depois a gente pode testar também a questão de deletar todos os relacionamentos. Mas aí nas duas próximas aulas a gente implementa mais esses dois testes aí e já vai estar tudo certo. Beleza?

**[02:22]** Bom, espero que vocês tenham gostado. Essa aula foi bem curta. Na próxima aula a gente parte para verificar de fato o Not Found desse caso de teste que é o Delete, né? Quando não encontrar tem que retornar um Problem Detailed lá em um 404. Beleza? Muito obrigado e até a próxima aula, hein? Abração. Valeu!

---

← [Teste do endpoint de delete](../m10-genres-api-interface-adapters/f336-m10-a07-teste-do-endpoint-de-delete.md) · [Erro ao não encontrar item a ser deletado](../m10-genres-api-interface-adapters/f336-m10-a09-erro-ao-nao-encontrar-item-a-ser-deletado.md) →
