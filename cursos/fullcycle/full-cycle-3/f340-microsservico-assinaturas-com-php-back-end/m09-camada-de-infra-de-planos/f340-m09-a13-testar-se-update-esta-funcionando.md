---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Infra de Planos"
aula: 13
titulo: "Testar se update esta funcionando"
duracao: "05:16"
status: transcrita
conteudo_id: 13198
video_id: "64024e39-5751-4aa3-ab03-d352c4cb27a2"
temas: []
---

# Testar se update esta funcionando

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Infra de Planos](f340-m09-camada-de-infra-de-planos.md)

← [Testar se update esta retornando null](../m09-camada-de-infra-de-planos/f340-m09-a12-testar-se-update-esta-retornando-null.md) · [Começando a testar a paginação](../m09-camada-de-infra-de-planos/f340-m09-a14-comecando-a-testar-a-paginacao.md) →

## Transcrição

**[00:00]** Continuando aqui, o que a gente vai fazer agora? A gente vai efetivamente atualizar o plano porque por enquanto eu estou pegando o próprio plano que eu recebi e retornando ele. Então o retorno em si vai estar ok. Beleza, então vamos usar o nosso teste para isso. Teste, chamar de teste, hit, show, update plano. Ok. Então, primeiramente a gente cria um novo plano, então eu crio um registro no banco. A partir desse cara eu vou criar agora aqui um novo plano, a partir dele. Vou fazer aqui aos poucos. Vou criar uma nova entity, chamar de plano, chamar de entity, chamar de entity nesse caso aqui, recebe new plano.

**[00:47]** No plano aqui eu vou passar os valores, então vou passar aqui o nomeado, o id eu passo o nosso id, o nome eu passo o newName, não precisa ser o newName, pode ser o nome que está no banco. Aliás, é o newName que eu já estou atualizando. E está bom que a gente verifica se realmente atualizou. Description, newDescription, perfeito. O meu id aqui está zoado. O id espera um id, esse id aqui é de que? Eu sei, porque não tinha importado o nosso objeto de valor, perfeito. Então eu vou passar essa entidade aqui. Então agora eu faço um disRepositor, recebe, agora a gente chama o nosso método update, e no update eu passo a nossa entity.

**[01:40]** Aqui de plano. Aí eu pego a entity retornada. Perfeito. Vou armazenar esse retorno na entity, depois a gente valida o retorno em si. E agora eu vou fazer um expect, se eu rodar isso aqui não tem nenhuma exceção, ele vai teoricamente passar, mas eu vou fazer um expect pra validar o que? Pra validar se esse cara realmente alterou no banco. Então eu faço assim, assertDatabaseAs, eu passo o nome da nossa tabela, plans, e eu vou verificar se atualizou esses valores. Então eu pego o id do model, o registro foi atualizado, o name tem que ser esse daqui, eu estou pegando aqui mesmo, pode passar o meu name, tanto faz, e vou verificar também se atualizou o nosso description, perfeito.

**[02:32]** Então agora eu estou validando se realmente alterou no banco, se eu rodar vai falhar, por que? Porque não alterou no banco de dados, olha só, está aqui o que foi encontrado, ou seja, está aqui o que foi encontrado e está aqui o que a gente espera. Então agora a gente faz a implementação, eu pego aqui o nosso model, faço um update, e aqui no nosso model, eu poderia converter nossa entity para array, mas eu posso passar os valores aqui manualmente, nome, e a description, perfeito. Apenas isso, lembrando que aqui, a gente está pegando o plano, ele tem o método update também, eu poderia criar um plano a partir desse cara, fazer o update e passar novos valores, para a nossa entidade plano, a gente tem aqui o método update, beleza, então eu poderia utilizar ele, se eventualmente eu quisesse, vou deixar esse papel lá para o nosso use case.

**[03:30]** Ok, agora que a gente já fez a implementação, vamos ver se realmente está alterando no banco de dados, alterou com sucesso, porém, a gente ainda tem um ponto aqui, que a gente não validou, embora estou usando o banco de dados, o retorno que ele me dá aqui, ele retorna o próprio plano, ele não retorna o plano atualizado, então a gente tem um ponto na mão. Então o que a gente pode fazer? Agora eu vou validar a entidade retornada, agora eu faço isso aqui também, expect, aí eu passo a entity, name, o valor tem que ser to be, tem que ser igual ao valor atualizado, então entity, name, embora ele retornar a própria entidade ali, já vai funcionar, porque eu já passei a entidade com os valores atualizados, então pensando bem, isso aqui já vai funcionar, certo?

**[04:24]** eu passo aqui a description, perfeito, isso aqui vai funcionar na realidade, porque por mais que eu estou retornando a própria entidade, não a entidade que foi atualizada, como eu tenho esse teste que garante que ele realmente foi atualizado no banco, então, sem erro conta isso, eu poderia até mesmo, para ficar certinho mesmo, em this, a gente tem que ele convert, model to entity, onde eu passo o nosso model, pronto, agora a implementação realmente está ok, isso aqui está passando de todo jeito, funcionando, vamos ver aqui, se não estiver passando a gente já vê porque, passou, beleza, então a gente garantiu que atualizou no banco e retornou os valores de forma correta, assim como tem que ser, e bora continuar.

---

← [Testar se update esta retornando null](../m09-camada-de-infra-de-planos/f340-m09-a12-testar-se-update-esta-retornando-null.md) · [Começando a testar a paginação](../m09-camada-de-infra-de-planos/f340-m09-a14-comecando-a-testar-a-paginacao.md) →
