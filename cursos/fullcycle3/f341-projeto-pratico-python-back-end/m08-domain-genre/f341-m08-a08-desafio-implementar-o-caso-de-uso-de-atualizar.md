---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Domain Genre"
aula: 8
titulo: "Desafio: Implementar o caso de uso de atualizar gênero"
duracao: ""
status: material
conteudo_id: 12449
video_id: ""
temas: []
---

# Desafio: Implementar o caso de uso de atualizar gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Domain Genre](f341-m08-domain-genre.md)

← [Caso de uso Deletar Gênero](../m08-domain-genre/f341-m08-a07-caso-de-uso-deletar-genero.md) · [Código-Fonte](../m08-domain-genre/f341-m08-a09-codigo-fonte.md) →

## Conteúdo do material

**Descrição**

Neste desafio, você deve implementar o Caso de Uso para a atualização de Gêneros (UpdateGenre). **Importante:** A lógica de atualização deve seguir o comportamento de substituição **total** (similar ao verbo HTTP **PUT**, e não PATCH). Isso significa que os atributos passados na requisição devem substituir completamente os dados anteriores da entidade.

**Cenários de Testes Obrigatórios**

Você deve implementar os testes cobrindo os seguintes cenários (pode optar por cobrir as exceções com testes unitários e fazer apenas o "Happy Path" nos testes de integração):

 

1. **Gênero não encontrado:**

- Tentar atualizar um Genre que não existe deve retornar uma exceção GenreNotFound.

2. **Atributos inválidos:**

- Tentar atualizar um Genre passando dados inválidos (ex: nome vazio) deve retornar uma exceção InvalidGenre.​

3. **Categorias vinculadas inexistentes:**

- Tentar atualizar um Genre vinculando IDs de categorias que não existem no banco deve retornar uma exceção RelatedCategoriesNotFound.

**4. Atualização com sucesso (Happy Path):**

- Atualizar um Genre com dados válidos e categorias existentes deve persistir as alterações corretamente.
- **Atenção ao comportamento de substituição:** Se um Gênero possuía 3 categorias vinculadas e a atualização passar apenas 2, o Gênero deve ficar apenas com essas 2 categorias.
- Certifique-se de incluir a validação de atributos como name e is_active neste teste.

 

**Material de Apoio**

**[https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/roteiro/modulo-7-genre-domain.md#desafio---caso-de-uso-atualizar-g%C3%AAnero](https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/roteiro/modulo-7-genre-domain.md#desafio---caso-de-uso-atualizar-g%C3%AAnero)**

 

**Dependências**

Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo requirements.txt listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o pip instale as bibliotecas necessárias.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte, os testes e o arquivo requirements.txt.
- **Todo o código deve estar na branch main.**

---

← [Caso de uso Deletar Gênero](../m08-domain-genre/f341-m08-a07-caso-de-uso-deletar-genero.md) · [Código-Fonte](../m08-domain-genre/f341-m08-a09-codigo-fonte.md) →
