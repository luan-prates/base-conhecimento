---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Repositório de vídeo"
aula: 6
titulo: "Validar consistência da entidade retornada do repositório item por item"
duracao: "03:25"
status: transcrita
conteudo_id: 8836
video_id: "37eea302-412a-4c3c-b687-7723e1210ea5"
temas: []
---

# Validar consistência da entidade retornada do repositório item por item

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Repositório de vídeo](f338-m28-repositorio-de-video.md)

← [Validar consistência da entidade retornada do repositório](../m28-repositorio-de-video/f338-m28-a05-validar-consistencia-da-entidade-retornada-do.md) · [Teste integração find by id not found](../m28-repositorio-de-video/f338-m28-a07-teste-integracao-find-by-id-not-found.md) →

## Transcrição

**[00:00]** Então agora eu quero trazer um problema e uma solução, que é o seguinte, a forma como a gente fez essa verificação aqui é ok, eu já consigo validar que realmente retorna uma quantidade de categorias ok, quantidade de genres ok, quantidade de castmembers ok, aí beleza. Então a gente está garantindo essa consistência na quantidade de danas retornas, mas, se eu vier aqui por erro de implementação, e vier aqui por exemplo nas categorias, ao invés de retornar uma id da categoria, retorna qualquer coisa. Isso aqui, então perceba, estou retornando um string, e não o próprio id em si. Os ars estão retornando de forma incoerente. E o nosso teste, ele não está pegando isso, então se eu olhar aqui, ele passou e não deveria, porque eu retornei ids inválidos, então eu tenho uma entidade com ids que não estão validados. No nosso use case ele pegaria isso, ele pega isso em algum ponto, mas aqui o repositório em si, ele não tem uma neovalidação que está retornando os ars realmente como tem que ser.

**[00:52]** Então eu só consegui pegar esse bugzinho, lá depois, lá no nosso use case, na regração esse daqui em si, ele está passando o bug. Então o que a gente pode fazer para resolver isso? Eu posso deixar esse teste aqui, está tudo ok, está tudo lindo, ele já resolve muita coisa para a gente. Mas, eu posso dizer que é um dis, assert equals, um equals, e o que eu vou validar? Eu vou pegar esses ids dentro das categorias do banco, então eu pego essa categoria aqui, então como que eu pego apenas os ids? Então eu faço categorias, click, vou pegar apenas a coluna id, vou converter isso aqui para array, então logo eu peguei todas as categorias que eu insisti no banco, converti elas para array, tenho apenas os ids delas, e eu vou verificar se bate com esse daqui.

**[01:50]** Apenas isso. Se eu rodo agora, já não pode passar, então eu rodo aqui, e veja que está esperando isso e nós temos isso, então não passou, e não tem que passar mesmo. Vou fazer isso aqui para todos, tanto para categorias, genres, e castmembers. Perfeito, agora eu fiz todas as verificações, rodo aqui de novo, teste, e veja que não está passando porque os dados realmente estão errados, ou seja, o meu repositório está errado, e agora eu estou garantindo a consistência dos dados aqui.

**[02:48]** Então aqui, agora eu sou obrigado a passar dados reais, se eu passar dados em válido, o nosso teste já pega essa inconsistência, rodo aqui, e passou, e o legal é que agora eu posso, como a gente está variando aqui a quantidade, a consistência e tudo mais, eu posso remover isso daqui. Quando eu verifico se realmente existe no banco, se realmente retornou os dados corretos, ou seja, a entidade com dados reais, ou seja, desse jeito eu estou garantindo que a minha entidade não contém dados inválidos também, rodo aqui de novo, continua tudo lindo, e está tudo ok. Então é isso aí, e bora para os nossos próximos testes.

---

← [Validar consistência da entidade retornada do repositório](../m28-repositorio-de-video/f338-m28-a05-validar-consistencia-da-entidade-retornada-do.md) · [Teste integração find by id not found](../m28-repositorio-de-video/f338-m28-a07-teste-integracao-find-by-id-not-found.md) →
