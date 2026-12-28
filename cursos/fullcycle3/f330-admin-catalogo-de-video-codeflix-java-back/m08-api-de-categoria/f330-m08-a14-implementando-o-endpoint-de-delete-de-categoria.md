---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Api de Categoria"
aula: 14
titulo: "Implementando o endpoint de delete de categoria por id"
duracao: "04:04"
status: transcrita
conteudo_id: 8564
video_id: "bd10ffd1-762c-45c5-8481-1c950dc35eef"
temas: []
---

# Implementando o endpoint de delete de categoria por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Api de Categoria](f330-m08-api-de-categoria.md)

← [Testes integrados do endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a13-testes-integrados-do-endpoint-de-delete-de.md) · [Testes integrados do endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a15-testes-integrados-do-endpoint-de-listagem-de.md) →

## Transcrição

**[00:00]** Olá! Sejam bem-vindos a mais uma aula e nessa aula a gente vai implementar o nosso endpoint delete por id. Então vamos lá. Category API, a nossa interface onde a gente declara as intenções de endpoint. Vamos, vou copiar e colar esse do update aqui e a gente vai adequando. Então ele é um delete mapping o tipo de resposta dele, vamos mudar aqui o response status, vai ser no content, esse cara que é o que muda, o que diz para o Spring qual o status do cara que retorne em caso de sucesso. Delete a category by its identifier, o valor 204 category deleted successfully, beleza. Ele vai ser void, o nome vai ser delete by id e ele não vai ter payload, não vai ter o body da execução aqui. Simples assim.

**[00:59]** Beleza, então vamos agora até o nosso category controller e vamos criar, antes de criar, vamos primeiro injetar ele aqui para facilitar. Então delete category use case, beleza. Vamos declarar como um parâmetro do nosso construtor aqui e aqui a gente vai colocar o object required não igual aos outros. Beleza, agora sim, com ele injetado a gente implementa lá embaixo. Final, e aí simplesmente diz .delete category use case .execute and id e show de bola.

**[01:44]** Vamos executar o nosso teste aqui, para garantir que ele está passando, mandaram um delete aqui para a nossa nova rota. E, opa, alguma coisa não deu certo, opa, esqueci de mudar isso aqui, is not found não, is no content. Vamos executar o teste de novo, opa, opa, calma aí, e acho que sem querer na aula passada eu acabei excluindo o teste de mais. Esse é o verdadeiro delete, beleza, agora sim estava rodando o teste errado, delete, acho que eu tinha rodado, ah não, no content, beleza, deixa eu rodar de novo o teste, vamos ver o que ele está reclamando aqui.

**[02:44]** Vamos lá para baixo, response header content type expected, mas foi nulo, ah tá, beleza, o que acontece é que, vamos lá, o nosso cara, como ele não tem resposta, ele não setou o content type aqui, delete mapping, não é exatamente, como ele é um no content, ele não setou esse header, então vamos executar de novo o nosso teste, beleza, agora passou, show de bola, então é isso né, vamos revisar aqui, já que deu essa pequena confusão, given a valid ID, when calls delete category should be OK, na verdade should be, no should, return no content. O should be OK também não tem problema tá, mas vamos colocar aqui um should return no content, faz um delete passando o ID, a gente mocou aqui para ele não fazer nada quando vier uma chamada, beleza, fizemos a requisição aqui, verificamos o retorno que é no content e verificamos que foi chamado com o ID que a gente enviou aqui.

**[03:57]** Beleza, então é isso, teste do delete também integrado, vejo vocês na próxima aula.

---

← [Testes integrados do endpoint de delete de categoria por id](../m08-api-de-categoria/f330-m08-a13-testes-integrados-do-endpoint-de-delete-de.md) · [Testes integrados do endpoint de listagem de categoria](../m08-api-de-categoria/f330-m08-a15-testes-integrados-do-endpoint-de-listagem-de.md) →
