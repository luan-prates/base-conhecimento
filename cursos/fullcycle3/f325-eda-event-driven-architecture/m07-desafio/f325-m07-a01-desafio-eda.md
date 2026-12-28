---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Desafio"
aula: 1
titulo: "Desafio EDA"
duracao: ""
status: material
conteudo_id: 10648
video_id: ""
temas: []
---

# Desafio EDA

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Desafio](f325-m07-desafio.md)

← [Finalizando wallet](../m06-eventos-via-kafka/f325-m06-a08-finalizando-wallet.md)

## Conteúdo do material

**Título:** EDA: Microsserviço de Balances (Consumidor Kafka)

**Objetivo** Consolidar seu conhecimento sobre **Arquitetura Orientada a Eventos (EDA)**. Você deve desenvolver um novo microsserviço (em qualquer linguagem de programação) que atue como consumidor. Ele deve ler os eventos de transações gerados pelo microsserviço "Wallet Core" (via Kafka), atualizar o saldo das contas e disponibilizar uma consulta via API.

**Tecnologias e Ferramentas**

- 

  **Linguagem:** Livre (escolha a que preferir).
- 

  **Mensageria:** Apache Kafka.
- 

  **Infraestrutura:** Docker e Docker Compose.

**Requisitos Técnicos:**

**O Microsserviço "Balances":**

- Deve se conectar ao Kafka e escutar os tópicos onde o "Wallet Core" publica as transações.
- Deve persistir o saldo atualizado de cada conta em um banco de dados próprio.

**API de Consulta:**

- Crie um endpoint GET /balances/{account_id}.
- Este endpoint deve retornar o saldo atual da conta solicitada.
- A aplicação deve rodar na **porta 3003**.

**Requisitos de Dockerização (Automação Total)** Para a correção, precisamos que todo o ecossistema suba com um único comando. O seu arquivo docker-compose.yaml deve orquestrar:

1. 

  **O Ecossistema Completo:** Deve subir o Kafka, o microsserviço **Wallet Core** (produtor), o seu novo microsserviço **Balances** (consumidor) e os respectivos bancos de dados.
2. 

  **Inicialização Automática:** Ao rodar docker compose up -d:

- As tabelas devem ser criadas (migrations).
- Dados fictícios devem ser inseridos (seeds) em ambos os bancos para permitir testes imediatos.
- *Não deve ser necessário rodar scripts manuais após o container subir.*

**Arquivos Auxiliares**

- 

  **api.http:** Inclua um arquivo .http (ou coleção do Postman exportada) com as chamadas prontas para testar o microsserviço.

**Entregável**

1. 

  **Link do Repositório:** O link para o seu repositório no GitHub contendo todo o projeto (Wallet Core + Balances Service configurados no compose).
2. 

  **README:** Instruções de execução.

**Regras de Entrega**

1. 

  **Repositório Único:** O projeto completo deve estar em um único repositório.
2. 

  **Branch Principal:** Todo o código deve estar na branch main.
3. 

  **Foco do Desafio:** Como a linguagem é livre, nosso foco de correção será na **arquitetura** (fluxo de eventos funcionando) e na **automação** (Docke), e não necessariamente na qualidade do código interno (Clean Code, Patterns, etc).

---

← [Finalizando wallet](../m06-eventos-via-kafka/f325-m06-a08-finalizando-wallet.md)
