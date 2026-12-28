---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Sistema de migração com Sequelize"
aula: 6
titulo: "Desafio - Endpoints de Categoria e Cast Member"
duracao: ""
status: material
conteudo_id: 12440
video_id: ""
temas: []
---

# Desafio - Endpoints de Categoria e Cast Member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Sistema de migração com Sequelize](f344-m13-sistema-de-migracao-com-sequelize.md)

← [Sobre testes e sincronização do banco de dados com migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a05-sobre-testes-e-sincronizacao-do-banco-de-dados.md) · [Criando marcação de AggregateRoot](../m14-cast-member-entidade/f344-m14-a01-criando-marcacao-de-aggregateroot.md) →

## Conteúdo do material

Neste desafio, você deve avançar no desenvolvimento da API implementando os endpoints (CRUD) completos para as entidades **Categoria** e **Cast Member** (Membros do Elenco). Utilize a implementação de Categoria vista em aula como referência arquitetural para replicar os padrões em Cast Member.

**Tecnologias Obrigatórias**

- **Linguagem:** TypeScript
- **Testes:** Jest
- **Validação:** Class Validator

 

**Requisitos e Comportamento**

1. **Entidade Cast Member** Você deve criar a entidade CastMember representando os atores e diretores do catálogo. Ela deve possuir os seguintes campos e regras:

   - **name:** Tipo string, obrigatório, com tamanho máximo de **255 caracteres**.
   - **type:** Deve ser implementado como um **Value Object** ou **Enum**.

      - Valor 1: Representa **Diretor**.
      - Valor 2: Representa **Ator**.
   - **created_at:** Data de criação do registro.
   - **Validações:** Aplique todas as validações de domínio necessárias (campos obrigatórios, tipos, tamanhos) conforme demonstrado no módulo de Categoria.
2. **Funcionalidades da API (CRUD)** Implemente os endpoints para criar, atualizar, buscar e remover Cast Members. Para o endpoint de **Listagem**, deve ser possível:

   - **Ordenar** os resultados por name ou created_at.
   - **Filtrar** os resultados por name ou type.
3. **Qualidade e Testes (QA)**

   - Aplicar a **Pirâmide de Testes** completa (Unitários, Integração e E2E, conforme estrutura do curso).
   - Manter a cobertura de testes (Code Coverage) em no mínimo **80%**.
   - Garantir que não existam erros de tipagem no projeto.

 

**Critérios de Aceite**

Para a aprovação, os seguintes comandos devem ser executados com sucesso no terminal:

- npm run test:cov (Cobertura mínima de 80% atingida).
- npm run tsc:check (Sem erros de compilação/tipagem).

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter todo o código-fonte e configurações.
- **Todo o código deve estar na branch main.**

---

← [Sobre testes e sincronização do banco de dados com migrações](../m13-sistema-de-migracao-com-sequelize/f344-m13-a05-sobre-testes-e-sincronizacao-do-banco-de-dados.md) · [Criando marcação de AggregateRoot](../m14-cast-member-entidade/f344-m14-a01-criando-marcacao-de-aggregateroot.md) →
