---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 3
titulo: "Criando a implementação do gateway de categoria"
duracao: "02:56"
status: transcrita
conteudo_id: 11170
video_id: "06f7cab9-f563-4d90-8465-a2b02edb2a53"
temas: []
---

# Criando a implementação do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Criando o elasticsearch repository da categoria](../m07-gateway-de-categoria/f334-m07-a02-criando-o-elasticsearch-repository-da-categoria.md) · [Testes integrados do método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a04-testes-integrados-do-metodo-save-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá! Sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai criar, apenas criar, a implementação do nosso Elasticsearch Gateway. Então, bora lá. A gente está aqui em categoria. A gente já tem um gatewayzinho, que é o InMemory. O que eu vou fazer é o seguinte, eu vou renomeá-lo para Elasticsearch Gateway. E aí a gente vai tirar isso aqui, que é o nosso banco InMemory. E a gente vai trazer o CategoryRepository.

**[00:52]** E aqui também, CategoryRepository. Feito isso, a gente, na verdade, vai precisar de mais coisinhas, não só isso. Vamos injetar aqui o CategoryRepository. CategoryRepository é igual a CategoryRepository, sempre com o object requires non-null. Beleza! E, por hora, a gente vai trazer também, não é por hora não, no fim a gente vai precisar dele também, mas já vamos deixar aqui injetado o nosso querido index, ou melhor, search operations.

**[01:46]** A gente vai precisar do search operations para fazer algumas buscas customizadas, exatamente. Então, vamos até o final aqui. Aqui diz .searchOperations, object.requires non-null, searchOperations. E agora aqui a gente vai simplesmente throw new unsupported operation exception. A gente vai dar um throw em tudo aqui, porque a gente vai criar a implementação já já. Perfeito?

**[02:32]** E aí a gente também já pode criar aqui o safeCreateTestClass. Ah, já existe a classe de teste lá. Então, é isso. Nossa classe já está pronta para começar a vir os TDDs e a gente começar a fazer todos esses métodos aqui. Então, eu espero que vocês tenham gostado. Vejo vocês na próxima aula.

---

← [Criando o elasticsearch repository da categoria](../m07-gateway-de-categoria/f334-m07-a02-criando-o-elasticsearch-repository-da-categoria.md) · [Testes integrados do método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a04-testes-integrados-do-metodo-save-do-gateway-de.md) →
