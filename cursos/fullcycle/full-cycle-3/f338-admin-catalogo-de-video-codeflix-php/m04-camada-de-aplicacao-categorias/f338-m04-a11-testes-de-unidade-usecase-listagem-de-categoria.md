---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 11
titulo: "Testes de unidade usecase listagem de categoria spies"
duracao: "02:47"
status: transcrita
conteudo_id: 7524
video_id: "9a03ce5d-380b-4e06-8943-520f7a5f4467"
temas: []
---

# Testes de unidade usecase listagem de categoria spies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Implementar usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a10-implementar-usecase-listagem-de-categoria.md) · [Criar interface definir listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a12-criar-interface-definir-listagem-de-categorias.md) →

## Transcrição

**[00:00]** Pra fechar o nosso teste aqui da listagem da categoria, do nosso useCase de categoria, o que que a gente vai fazer? Vou fazer justamente aquele Spy, pra garantir que nosso método execute aqui do nosso list categoria useCase, ele vai chamar exatamente o método findById do repositório, desse aqui. Então tem que garantir isso. Então vamos criar aqui o nosso Spy abaixo. Um ponto importante também, eu fiz aqui o nosso mocker, eu tenho que fazer um mockerclose, posso até criar o set, esse aqui ó, fazer aqui o override do método clearDown, ele é chamado sempre que a nossa class não está sendo mais utilizada, porque é o próximo Aqui a gente faz um mockerclose, esse mockerclose aqui é interessante você trabalhar dessa forma aqui, quando você tiver vários métodos e testes aqui no seu teste de unidade.

**[01:04]** Vamos criar aqui o nosso Spy. Primeira coisa, eu tenho que criar o nosso mock do repositório, repositor. Mas não é um mock, eu vou simplesmente deixar aqui alinhado, um Spy, eu vou espiar pra verificar se realmente está pegando a chamada desse nosso método que a gente implementou aqui. Agora aqui eu pego o nosso useCase, normal, mas eu não vou injetar o nosso mock do repositório, vou injetar aqui o nosso Spy.

**[01:55]** Perfeito. E agora eu simplesmente vou validar se realmente chamou o nosso addById, e não outro método do repositório. Perfeito, então estou garantindo agora que ele realmente está chamando esse método daqui. Ctrl-J. Modos testes, perfeito, então veja que realmente está chamando o método correto. E no nosso teste de unidade agora eu amarrei e garanti que realmente vai chamar o nosso método addById do repositor.

**[02:45]** Perfeito. Bora.

---

← [Implementar usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a10-implementar-usecase-listagem-de-categoria.md) · [Criar interface definir listagem de categorias](../m04-camada-de-aplicacao-categorias/f338-m04-a12-criar-interface-definir-listagem-de-categorias.md) →
