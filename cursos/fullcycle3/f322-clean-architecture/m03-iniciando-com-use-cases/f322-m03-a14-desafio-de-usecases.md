---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 14
titulo: "Desafio de usecases"
duracao: ""
status: material
conteudo_id: 8090
video_id: ""
temas: []
---

# Desafio de usecases

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Implementando listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a13-implementando-listagem-de-customer.md) · [Trabalhando com APIs](../m04-camada-de-api/f322-m04-a01-trabalhando-com-apis.md) →

## Conteúdo do material

**Título:** Clean Architecture: Use Cases para a Entidade Product

**Objetivo** Seguindo o padrão apresentado nas aulas sobre a entidade Customer, sua missão agora é replicar a arquitetura para a entidade Product. Você deve implementar os casos de uso para as operações básicas (CRUD) e garantir a confiabilidade através de uma estratégia de testes completa.

**Tecnologias e Padrões**

- 

  **Linguagem:** TypeScript
- 

  **Arquitetura:** Clean Architecture (Use Cases)
- 

  **Testes:** Unidade e Integração
- 

  **Base do Projeto:** Repositório Template (Obrigatório)

**Estrutura Base (Obrigatória)** Para realizar este desafio, é **obrigatório** utilizar o código base disponibilizado pelo curso.

- 

  https://github.com/devfullcycle/fc-clean-architecture.git

**Requisitos Técnicos** Você deve criar os 4 Use Cases abaixo para a entidade Product:

1. 

  **Create:** Criação de um produto.
2. 

  **Find:** Busca de um produto por ID.
3. 

  **List:** Listagem de todos os produtos.
4. 

  **Update:** Atualização dos dados de um produto.

*Dica: Utilize os DTOs (Input/Output) para isolar seus Use Cases.*

**Requisitos de Testes (Atenção Máxima)** Para este desafio ser aceito, a cobertura de testes deve ser total. **Para CADA UM dos 4 Use Cases acima, você deve implementar obrigatoriamente:**

1. 

  **Testes de Unidade:** Validando a lógica de negócio isolada (com mocks).
2. 

  **Testes de Integração:** Validando o fluxo completo com o banco de dados.

*Exemplo: O UseCase **UpdateProduct** deve ter seu arquivo de teste de unidade **E** seu arquivo de teste de integração.*

**Entregável**

1. 

  **Link do Repositório:** O link para o seu repositório no GitHub contendo a implementação.
2. 

  **README:** Instruções de como rodar os testes.

**Regras de Entrega**

1. 

  **Repositório Único:** É obrigatória a entrega de apenas um projeto por repositório.
2. 

  **Branch Principal:** Todo o código deve estar na branch main.
3. 

  **Base Obrigatória:** Projetos que não seguirem a estrutura base não serão aceitos.

---

← [Implementando listagem de Customer](../m03-iniciando-com-use-cases/f322-m03-a13-implementando-listagem-de-customer.md) · [Trabalhando com APIs](../m04-camada-de-api/f322-m04-a01-trabalhando-com-apis.md) →
