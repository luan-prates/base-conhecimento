---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Refatoração"
aula: 7
titulo: "Desafio: Paginação e Refatoração"
duracao: ""
status: material
conteudo_id: 12591
video_id: ""
temas: []
---

# Desafio: Paginação e Refatoração

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Refatoração](f341-m11-refatoracao.md)

← [Implementando Paginação](../m11-refatoracao/f341-m11-a06-implementando-paginacao.md) · [Entendendo o Domínio](../m12-domain-video/f341-m12-a01-entendendo-o-dominio.md) →

## Conteúdo do material

#### Descrição

No módulo 10, implementamos a paginação na API de Categorias. O objetivo deste desafio é estender essa funcionalidade para os demais domínios do sistema e melhorar a qualidade do código através da refatoração, aplicando princípios de abstração para reduzir a duplicação de lógica.

---

#### Tecnologias Obrigatórias

- **Linguagem:** Python
- **Framework:** Django Rest Framework (DRF)

---

#### Requisitos e Comportamento

##### Parte 1: Implementação da Paginação

- Implementar a lógica de paginação correta para os demais domínios da aplicação: Genre e Cast Member (além de Categoria, que já foi vista em aula).

##### Parte 2: Refatoração e Abstração

- A operação de listagem tende a ser muito similar entre os diferentes domínios. Você deve identificar esses padrões e refatorar o código para diminuir a duplicação.
- A abstração deve ser aplicada em duas camadas principais:

- **Camada de Aplicação (Application Layer)**
- **Camada de API (Views e Serializers)**

---

#### Especificações Detalhadas

Para acessar a descrição completa, exemplos e detalhes técnicos da refatoração esperada, acesse o link abaixo:

[https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio: Paginação e Refatoração.md](https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/referencias/Desafio%3A%20Pagina%C3%A7%C3%A3o%20e%20Refatora%C3%A7%C3%A3o.md)

---

#### Dependências

Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo `requirements.txt` listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o `pip` instale as bibliotecas necessárias para o funcionamento correto da aplicação.

---

#### Entregável

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte refatorado, os testes e o arquivo `requirements.txt`.
- Todo o código deve estar na branch `main`.

---

← [Implementando Paginação](../m11-refatoracao/f341-m11-a06-implementando-paginacao.md) · [Entendendo o Domínio](../m12-domain-video/f341-m12-a01-entendendo-o-dominio.md) →
