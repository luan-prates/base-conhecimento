---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 6
titulo: "Teste do evento de atualização de registro"
duracao: "04:25"
status: transcrita
conteudo_id: 11836
video_id: "544958fd-2eda-4fea-9941-b7bfb861b58a"
temas: []
---

# Teste do evento de atualização de registro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Teste do evento de criação de registro](../m08-cdc-agregado-de-categoria/f337-m08-a05-teste-do-evento-de-criacao-de-registro.md) · [Teste do evento de exclusão de registro](../m08-cdc-agregado-de-categoria/f337-m08-a07-teste-do-evento-de-exclusao-de-registro.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós iremos testar o cenário em que nós recebemos uma mensagem com a operação de atualização de um registro. E bom, nós poderíamos utilizar esse mesmo código aqui, mudando simplesmente a operação que tudo deveria funcionar, uma vez que nós temos simplesmente um use case, save category, que é utilizado tanto para a criação do registro quanto para a atualização. Caso seja um evento de atualização, quando nós chamarmos o save category, o registro será criado de qualquer forma, não dará nenhum problema, nenhum erro, caso o registro ainda não exista. Então vamos lá, mas para que a gente tenha alguma diferenciação aqui nos cenários, eu vou primeiro fazer um insert de 10 registros lá no Elasticsearch, eu vou pegar um desses registros e vou testar um cenário de atualização desse registro que já existe, só para que a gente tenha uma variação desse cenário e a gente verifique se de fato funcionou.

**[00:59]** Então eu vou copiar aqui todo esse método, porque ele vai servir de template para nós. Então a única coisa que eu vou mudar aqui é quando o evento for de update, eu vou deixar aqui como save category, porque no final das contas a operação é exatamente a mesma. Então eu vou alterar aqui, beleza, agora nós vamos ter aqui a nossa mensagem, porém será um pouquinho diferente essa parte aqui, tá. Primeiro eu vou criar aqui o example list, que nós vamos setar aqui fixture.getCategoryModelList, eu acho que o count aqui já é por default 10, mas nós vamos deixar aqui explícito com valor 10, ele até sugere aqui para nós removermos, então nós vamos remover, beleza, nós vamos adicionar agora toda essa lista aqui de exemplos no Elasticsearch, então nós vamos chamar aqui fixture ElasticClient.indexManyAsync, passando exampleList, beleza, deixa eu só colocar aqui no plural, para que a gente tenha um nome mais adequado, né, opa, se eu conseguir alterar, deixa eu ver aqui, examplesList, beleza, nós já temos agora a nossa lista de exemplos lá no Elasticsearch, agora nós vamos obter aqui um exemplo específico, tá, nós podemos obter qualquer cara de dentro dessa lista aqui, porém nós vamos obter

**[02:41]** o exemplo no índice 2, certo, e agora o nosso message, primeiro que a operação vai ser uma operação de update, e aqui nós vamos passar esse example aqui para ser utilizado como base para a criação dessa mensagem, tá, então essa mensagem vai ver com todos os campos de acordo com o que foi definido aqui em example, agora nós vamos obter aqui o catégore também a partir do after, tá, no caso de um evento de update nós temos o before também, sendo preenchido, porém não nos interessa, nós simplesmente vamos ignorar o before, o que nos interessa é o registro depois de atualizado, então beleza, o resto aqui permanece exatamente a mesma coisa, e os acertos também, os acertos permanecem a mesma coisa, tá, nós precisamos verificar se o que foi salvo lá no Elasticsearch é exatamente igual ao que está na categoria, tá, para que a gente tenha simplesmente alguma diferenciação aqui também, eu vou colocar esse catégore name com outro valor, tá, então eu vou colocar aqui data generator, get valid, get valid, categoria name, tá, então nós alteramos o nome da categoria depois que ela foi inserida lá no Elasticsearch, nós emitimos um evento dessa mesma categoria, porém com o nome alterado, e nós verificamos aqui se o nome, ele foi persistido de acordo com esse valor alterado, tá, e não com o valor antigo, e é isso, o evento de update, né, quando nós recebermos um evento em que o operation é update, eu acho que um teste bem legal para nós fazermos é exatamente esse daqui, tá, muito simples, bem semelhante ao de criação de registro, eu espero que

**[04:23]** você esteja gostando e nós nos vemos na nossa próxima aula.

---

← [Teste do evento de criação de registro](../m08-cdc-agregado-de-categoria/f337-m08-a05-teste-do-evento-de-criacao-de-registro.md) · [Teste do evento de exclusão de registro](../m08-cdc-agregado-de-categoria/f337-m08-a07-teste-do-evento-de-exclusao-de-registro.md) →
