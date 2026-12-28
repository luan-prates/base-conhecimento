---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 6
titulo: "Caso de uso de exclusão de categoria"
duracao: "02:26"
status: transcrita
conteudo_id: 11562
video_id: "89a753f1-dadd-4bea-a23b-82c226dd7874"
temas: []
---

# Caso de uso de exclusão de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Testes do caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a05-testes-do-caso-de-uso-de-edicao-de-categoria.md) · [Testes do caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a07-testes-do-caso-de-uso-de-exclusao-de-categoria.md) →

## Transcrição

**[00:00]** Salve deus, beleza? Continuamos a acessar aqui o nosso codeflip, salve de mim do catálogo. O próximo caso de uso que nós vamos olhar aqui é o de exclusão, que é o mais simples de todos, porque a gente só vai receber ali o ID, faz a exclusão e não tem nem retorno, não tem nem porque a gente retornar. Se você excluiu, pode ser que você queira retornar por algum motivo, mas nosso caso aqui, se acontecer qualquer problema, ou vai ser o not found que a gente não vai conseguir encontrar o registro, ou vai acontecer um erro lá com o SQLite. Então, vamos dar uma olhadinha aqui no nosso caso de uso. Inclusive, vamos até pegar o caso aqui do SQLite.

**[00:46]** A gente pode pegar o caso do repositório, aqui na parte da exclusão. Quando a gente faz aqui o destroy, ele vai retornar o número de registros excluídos. Tem uma coisa que a gente pode melhorar nessa implementação, é olhando aqui, se ele não excluir, porque eu tenho aqui, posso colocar assim, delete count, se o delete count for zero, eu poderia fazer o not found também, ou lançar algum tipo de erro. Mas se a gente já viu aqui que o registro existe, então isso aqui deveria funcionar por algum motivo.

**[01:38]** Mas aí, se não funcionar alguma coisa do banco de dados, isso aqui lançaria um erro. Então, para a gente poder prosear sobre essa parte aqui, a gente pode receber somente o id, zero e o id, e faça a exclusão. Não tem nenhum retorno. Então, o meu output, como eu falei lá no início dos casos de uso, ele pode ter um void, não retorna nada. O caso de uso não é obrigado a retornar alguma coisa, não. Às vezes a gente pode ficar com essa neura, mas não é. Então, está aqui, não tem nada a ser acrescentado. A gente está preservando toda a regra de exclusão, ficando fácil depois para poder utilizar. Então, vamos continuar nossa saga. É isso aí, e até a próxima.

---

← [Testes do caso de uso de edição de categoria](../m08-categoria-casos-de-uso/f344-m08-a05-testes-do-caso-de-uso-de-edicao-de-categoria.md) · [Testes do caso de uso de exclusão de categoria](../m08-categoria-casos-de-uso/f344-m08-a07-testes-do-caso-de-uso-de-exclusao-de-categoria.md) →
