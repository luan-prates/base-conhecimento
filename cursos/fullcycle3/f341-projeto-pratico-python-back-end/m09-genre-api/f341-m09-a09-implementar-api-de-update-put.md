---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Genre API"
aula: 9
titulo: "Implementar API de Update (PUT)"
duracao: ""
status: material
conteudo_id: 12459
video_id: ""
temas: []
---

# Implementar API de Update (PUT)

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Genre API](f341-m09-genre-api.md)

← [Delete API](../m09-genre-api/f341-m09-a08-delete-api.md) · [Implementar - API CastMember](../m10-api-castmember-desafio/f341-m10-a01-implementar-api-castmember.md) →

## Conteúdo do material

Neste desafio, você deve implementar o endpoint de atualização de Gêneros utilizando o verbo HTTP **PUT**. A implementação deve garantir que todos os dados do recurso sejam substituídos pelos valores enviados no payload da requisição.

 

**Preparação do Ambiente**

Para iniciar este desafio com a estrutura de testes correta, execute o comando abaixo para realizar o checkout no commit específico:

 

```
git checkout 7253cf059f1509215f730e196e2e825e5087a791
```

 

**Requisitos e Testes**

Os testes automatizados para validar sua implementação já estão disponíveis no arquivo genre_app/tests/test_views.py. Sua tarefa é implementar a lógica necessária para que os seguintes cenários de teste sejam aprovados:

1. test_when_request_data_is_valid_then_update_genre
2. test_when_request_data_is_invalid_then_return_400
3. test_when_related_categories_do_not_exist_then_return_400
4. test_when_genre_does_not_exist_then_return_404

 

**Observações Importantes**

- **Comportamento do PUT:** Lembre-se que o método PUT pressupõe que todos os valores do payload serão passados para substituir o registro existente.
- **Testes:** Embora os testes já estejam implementados, você tem total liberdade para escrever seus próprios testes, desde que os cenários listados acima sejam cobertos.

 

**Material de Apoio**

- [https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/roteiro/modulo-8-genre-api.md#desafio-update-api](https://github.com/gcrsaldanha/codeflix-catalog-admin/blob/main/roteiro/modulo-8-genre-api.md#desafio-update-api)

 

**Dependências**

Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo requirements.txt listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o pip instale as bibliotecas necessárias.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte, os testes e o arquivo requirements.txt.
- **Todo o código deve estar na branch main.**

---

← [Delete API](../m09-genre-api/f341-m09-a08-delete-api.md) · [Implementar - API CastMember](../m10-api-castmember-desafio/f341-m10-a01-implementar-api-castmember.md) →
