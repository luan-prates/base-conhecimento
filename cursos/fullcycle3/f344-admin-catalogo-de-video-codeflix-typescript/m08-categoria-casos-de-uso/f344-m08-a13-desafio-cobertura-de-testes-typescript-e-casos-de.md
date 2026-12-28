---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Casos de uso"
aula: 13
titulo: "Desafio - Cobertura de testes Typescript e Casos de uso de categoria"
duracao: ""
status: material
conteudo_id: 12439
video_id: ""
temas: []
---

# Desafio - Cobertura de testes Typescript e Casos de uso de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Casos de uso](f344-m08-categoria-casos-de-uso.md)

← [Testes do caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a12-testes-do-caso-de-uso-de-listagem-de-categorias.md) · [Sobre validação de sintaxe vs validação de domínio](../m09-apronfundando-em-validacoes/f344-m09-a01-sobre-validacao-de-sintaxe-vs-validacao-de-dominio.md) →

## Conteúdo do material

Nesta fase, você deve avançar no desenvolvimento da aplicação implementando a camada de aplicação (Use Cases) para a entidade Categoria. Além disso, deverá configurar ferramentas de qualidade para garantir a integridade do código, assegurando cobertura de testes e tipagem correta.

**Tecnologias Obrigatórias**

- **Linguagem:** TypeScript
- **Testes:** Jest
- **Gerenciador de Pacotes:** NPM

 

**Requisitos e Comportamento**

1. **Implementação de Casos de Uso (Application Layer)** Você deve criar os seguintes Use Cases para a entidade Categoria:

   - **Create:** Criação de uma nova categoria.
   - **Update:** Atualização de uma categoria existente.
   - **Delete:** Remoção de uma categoria.
   - **Get:** Recuperação de uma categoria específica.
   - **Search/List:** Listagem e busca de categorias.
2. **Configuração de Qualidade (QA)**

   - **Cobertura de Testes:** Configure o Jest para que a execução falhe caso a cobertura de código (code coverage) seja **inferior a 80%**.
   - **Verificação de Tipagem:** Crie um script NPM chamado tsc:check que execute o compilador do TypeScript apenas para verificação (sem gerar build), garantindo que não existam erros de tipagem no projeto.
3. **Critérios de Aceite**

   - O comando npm run tsc:check não deve retornar nenhum erro.
   - Todos os testes automatizados devem passar com sucesso.
   - A cobertura de testes deve ser de, no mínimo, 80%.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte atualizado e as configurações do Jest/NPM solicitadas.
- **Todo o código deve estar na branch main.**

---

← [Testes do caso de uso de listagem de categorias](../m08-categoria-casos-de-uso/f344-m08-a12-testes-do-caso-de-uso-de-listagem-de-categorias.md) · [Sobre validação de sintaxe vs validação de domínio](../m09-apronfundando-em-validacoes/f344-m09-a01-sobre-validacao-de-sintaxe-vs-validacao-de-dominio.md) →
