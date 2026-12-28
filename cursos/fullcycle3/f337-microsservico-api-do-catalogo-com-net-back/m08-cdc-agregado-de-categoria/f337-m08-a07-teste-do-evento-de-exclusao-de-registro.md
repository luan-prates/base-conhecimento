---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 7
titulo: "Teste do evento de exclusão de registro"
duracao: "02:29"
status: transcrita
conteudo_id: 11837
video_id: "82a14af2-da4c-4b72-88a4-37466030e148"
temas: []
---

# Teste do evento de exclusão de registro

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Teste do evento de atualização de registro](../m08-cdc-agregado-de-categoria/f337-m08-a06-teste-do-evento-de-atualizacao-de-registro.md) · [Teste do evento de leitura de registro](../m08-cdc-agregado-de-categoria/f337-m08-a08-teste-do-evento-de-leitura-de-registro.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso e na aula de hoje nós vamos testar o evento de exclusão de um registro, então vamos lá, vamos utilizar como base o mesmo método que nós criamos na aula anterior. Eu vou duplicar ele aqui, vou alterar o nome agora, a operação é de exclusão, isDelete, e aqui nesse caso a gente vai alterar para deletesCategory, beleza? Nós vamos aqui ajustar o nosso displayName e agora nós vamos testar aqui a seguinte condição, primeiro que nós vamos criar uma lista de registros aleatória para que a gente faça a indexação desses registros, a gente vai escolher um exemplo, pode ser o exemplo aqui do índice 2 também, sem nenhum problema, e agora a nossa mensagem ela vai ser com a operação de, e nós vamos criar essa mensagem também a partir do exemplo, nós precisamos exatamente do mesmo ID, aqui Category, na verdade a gente não precisa ver esse cara aqui, eu vou até remover ele aqui, nós vamos publicar a mensagem, beleza?

**[01:01]** E aqui no Persisted nós vamos fazer a busca dessa categoria com esse ID, então na verdade eu até preciso daquela categoria, então deixa eu voltar aqui, beleza? Só que agora essa categoria aqui, ele não vai vir do After, ele vai vir do Before, porque quando nós excluímos vem somente o Before preenchido e o After vem como nulo, até porque o registro deixou de existir, beleza? Before, aqui nós vamos buscar esse cara, e aqui em Found, agora nós não queremos que seja True, nós queremos que seja Falso, o registro não pode ser encontrado lá no Elasticsearch depois da exclusão, e aqui não tem nada para nós verificarmos, nós não iremos receber nenhum documento no retorno, então nós não vamos fazer a search de nada, e o método de exclusão é esse, nós precisamos também pensar no cenário em que aquele ID não existe, em que nós recebemos o evento de uma categoria com ID que não está cadastrado lá no nosso banco de dados, é um evento que não deveria acontecer, se nós recebemos um evento de exclusão é porque essa categoria já deve existir no banco de dados, mas caso isso aconteça, basta nós ignorarmos o erro, lá no nosso consumidor nós vamos ter um TryCatch, que caso seja uma exceção de NotFound, nós vamos ignorar, porque se o registro já não existe, então beleza, recebemos o evento de Delete, ele já não existe, esse é o resultado final que nós queremos, eu espero que você esteja gostando, e nós nos vemos na nossa próxima aula.

---

← [Teste do evento de atualização de registro](../m08-cdc-agregado-de-categoria/f337-m08-a06-teste-do-evento-de-atualizacao-de-registro.md) · [Teste do evento de leitura de registro](../m08-cdc-agregado-de-categoria/f337-m08-a08-teste-do-evento-de-leitura-de-registro.md) →
