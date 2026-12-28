---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 6
titulo: "Criando operação de exclusão de categoria"
duracao: "02:41"
status: transcrita
conteudo_id: 11728
video_id: "8e45f240-e027-4e40-b767-3754c51bcb54"
temas: []
---

# Criando operação de exclusão de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando a operação de atualizar uma categoria](../m11-api-rest-de-categoria/f344-m11-a05-criando-a-operacao-de-atualizar-uma-categoria.md) · [Criando operação de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a07-criando-operacao-de-pegar-uma-categoria.md) →

## Transcrição

**[00:00]** Salve, Daz, beleza? Continuando a nossa saga aqui no nosso CodeFlix, assistindo o catálogo, vamos implementar a operação ali de remover com REST. É a operação mais simples que a gente tem, porque não tem que retornar nenhum resultado. Tem o caso de uso já dentro do controller, então é só chamar com o ID e vamos lá para o VS Code. Então, nós temos o remove aqui, e nós vamos fazer um this delete case, que é espaçando o ID. Esse ID aqui precisa ser do tipo do input, então, assim já vai ser suficiente. A gente passa como objeto. E aqui eu poderia retornar esse cara.

**[00:48]** O execute desse caso de uso não vai ter nenhum retorno, no final das contas, nós temos um promise void. E é conveniente, nesse caso aqui, que eu não quero retornar, não tenho nada para retornar na exclusão, que o status code seja um 204, ou seja, um no-content HTTP. Então, posso usar o decorator do nest-http-code, passando 204. Ele foi importado aqui em cima certinho. Está ali do common, maravilha. Esses dois carinhas aqui eu já vou remover. E esse carinha aqui também. A gente aproveita para ir tirando os lixos da nossa aplicação. Então, aqui mesmo, um comportamento, um entendimento importante, se eu tivesse um retorno, um número ou qualquer coisa, o nest já iria descartar justamente pela própria natureza do 204.

**[01:43]** Então, não tem problema também se eu estivesse fazendo algum retorno, aqui ele já vai resolver a promessa, e isso é muito importante também. Você pode retornar uma promessa aqui para ele, até um observable do ReactiveX que ele consegue resolver. A gente não precisa necessariamente colocar um await aqui, ou algo do tipo. Então, nesse caso, não tem que ser realizar nada, já está pronto, pessoal. Então, eu não posso esquecer de um detalhe, que é validar... Deixa eu copiar essa partezinha para cá. Nós precisamos validar esse id. Então, aplicamos ali o param com o parseUidPipe, que é a validação do uid nele.

**[02:33]** Se o caso estiver inválido, vai retornar 1422. Prontinho. Então, vamos seguir a nossa saga. É isso aí, e até a próxima.

---

← [Criando a operação de atualizar uma categoria](../m11-api-rest-de-categoria/f344-m11-a05-criando-a-operacao-de-atualizar-uma-categoria.md) · [Criando operação de pegar uma categoria](../m11-api-rest-de-categoria/f344-m11-a07-criando-operacao-de-pegar-uma-categoria.md) →
