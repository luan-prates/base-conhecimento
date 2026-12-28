---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Código-fonte"
aula: 1
titulo: "Código-Fonte"
duracao: ""
status: material
conteudo_id: 13770
video_id: ""
temas: []
---

# Código-Fonte

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Código-fonte](f345-m03-codigo-fonte.md)

← [Jest vs Node Test Runner](../m02-preparacao-do-ambiente-de/f345-m02-a05-jest-vs-node-test-runner.md) · [Criando a pasta shared do core](../m04-entidade-e-repositorio-de-categoria/f345-m04-a01-criando-a-pasta-shared-do-core.md) →

Material: <https://github.com/devfullcycle/FC3-api-catalogo-de-videos-typescript>

## Conteúdo do material

#### API do Catálago de Vídeos

##### Projeto Nest.js 10.3
##### Modelar as entidades/agregados Categoria, Cast Member, Genre e Vídeo usando DDD
##### Pirâmide de testes
##### Criar repositório integrados com Elastic Search
##### Testcontainers (Adquirido pelo Docker)
##### Criar os casos de uso de sincronização e de consulta
##### Integrar com Kafka Connect/ Debezium MySQL
##### Usar o Kafka Streams (Java) para tratar dados mais complexo
##### Criar os consumidores do Kafka
##### Criar API Rest e GraphQL
##### Criar autenticação com Keycloak
##### Criar CI/CD (Test containers)

index compartilhado (tabelas)

//Documento de Categoria
{
    "id": "id-da-categoria",
    "nome": "nome-categoria"
}

//Documento de Genero
{
    "id": "id-do-genero",
    "nome": "nome-do-genro",
    "categorias_ids": [{is_delete} , {}]
}

//Documento de pivot
{
    "categoria_id": 1,
    "genre_id": 2,
}

1 - colocando os ids no próprio documento
 - update do nome da categoria
 - excluir uma categoria (operação consistente categoria quanto os relacionados)
    //2 operações
    //acid (transação)
 - consulta - 2 chamadas http

2 - documento separado
 - update do nome da categoria
 - excluir uma categoria (operação consistente categoria quanto os relacionados)
    //no mínimo 2 operações
    //acid (transação)
 - consulta - no mínimo 3 chamadas http

3 - Desnormalização total
    - update - 2 http - update na categoria | update nos subdocumentos
    - exclusão - 2 http - exclui a categoria | update nos relacionados is_deleted=true

---

← [Jest vs Node Test Runner](../m02-preparacao-do-ambiente-de/f345-m02-a05-jest-vs-node-test-runner.md) · [Criando a pasta shared do core](../m04-entidade-e-repositorio-de-categoria/f345-m04-a01-criando-a-pasta-shared-do-core.md) →
