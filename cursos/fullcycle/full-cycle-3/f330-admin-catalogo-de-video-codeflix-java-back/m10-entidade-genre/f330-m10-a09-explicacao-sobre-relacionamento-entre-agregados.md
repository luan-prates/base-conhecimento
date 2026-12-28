---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Entidade Genre"
aula: 9
titulo: "Explicação sobre relacionamento entre agregados de categoria e gênero"
duracao: "03:08"
status: transcrita
conteudo_id: 8645
video_id: "d9077c6d-ed3c-4946-841f-1a848cd7bf92"
temas: []
---

# Explicação sobre relacionamento entre agregados de categoria e gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Entidade Genre](f330-m10-entidade-genre.md)

← [Implementando o comportamento de update do genre](../m10-entidade-genre/f330-m10-a08-implementando-o-comportamento-de-update-do-genre.md) · [Testes do comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a10-testes-do-comportamento-de-adicionar-e-remover.md) →

## Transcrição

**[00:00]** Olá, sejam bem-vindos a mais uma aula. E nessa aula eu vou explicar o porquê que a gente mapeou o relacionamento de Genre, nosso agregado de gênero, com o de categoria, apenas mapeando o Category ID no nosso agregado. Por que que a gente faz isso? Porque quando a gente trabalha com relacionamento, existem algumas abordagens. Uma maneira muito clássica é você mapear a entidade inteira, então Genre tem uma propriedade que é Category, então a gente mapeia ela, a propriedade inteira, e existe essa abordagem onde a gente mapeia apenas o ID. Por que que a gente está usando a propriedade inteira? Primeiro porque eles são dois agregados diferentes.

**[00:50]** Então o conceito do agregado é que cada um pode viver sozinho, independente dentre si, e cada um tem o seu repositório de acesso à informação. Esse é o ponto 1. O ponto 2 de fazer um relacionamento completo, Genre ter um Category, significa que pra gente atualizar o gênero, eu preciso sempre ter a informação do Category para atualizar o Category da Main, afinal eu estou alterando um gênero com toda a sua propriedade, com todo o seu agregado, então eu precisaria fazer um update no Category também. Todavia, o Category é um agregado à parte, é um agregado sozinho que ele pode alterar constantemente, independente do agregado de gênero.

**[01:38]** Então, se eu estou alterando o agregado de gênero, e junto do gênero eu altero a categoria, e outra pessoa por debaixo dos planos, paralelamente, vem concorrentemente e altera essa mesma categoria, mas na tela de categoria, eu tenho um conflito aqui. Porque eu alterei o gênero que fez um update do valor da categoria que ele tinha, e esse cara atualizou a categoria para um valor mais novo, mas o meu update foi depois e sobrescreveu o valor que o cara tinha. Então, pra evitar esse tipo de concorrência ao escrever as informações no banco, a gente faz o mapeamento apenas por IG.

**[02:23]** Então, eu não altero mais a categoria inteira a partir do momento em que eu edito um gênero. Eu altero apenas a referência para o seu ID, que é o seu objeto de valor CategoryID. Então, é por isso que a gente mapeia uma lista de CategoryID dentro do gênero, e não uma lista de categorias. Então, esse é um conceito bastante importante. O Van Vernon explica bastante sobre isso no seu livro de Implementing Domain Driven Design, na parte de Aggregate. E é um conceito que a gente precisa ter. É isso, espero que vocês tenham gostado, espero que tenha ficado claro. Qualquer dúvida pode mandar lá no fórum. Vejo vocês na próxima aula.

---

← [Implementando o comportamento de update do genre](../m10-entidade-genre/f330-m10-a08-implementando-o-comportamento-de-update-do-genre.md) · [Testes do comportamento de adicionar e remover uma categoria](../m10-entidade-genre/f330-m10-a10-testes-do-comportamento-de-adicionar-e-remover.md) →
