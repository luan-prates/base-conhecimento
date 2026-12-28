---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API - parte 2"
aula: 6
titulo: "Errata: Update Category"
duracao: ""
status: material
conteudo_id: 12398
video_id: ""
temas: []
---

# Errata: Update Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API - parte 2](f341-m07-implementando-nossa-api-parte-2.md)

← [API Update Category](../m07-implementando-nossa-api-parte-2/f341-m07-a05-api-update-category.md) · [API Delete Category](../m07-implementando-nossa-api-parte-2/f341-m07-a07-api-delete-category.md) →

## Conteúdo

Na aula de Update Category, eu disse que precisávamos converter o "request.data" para um dicionário:

 def update(self, request: Request, pk: UUID = None):
 serializer = UpdateCategoryRequestSerializer(data={
 **request.data.dict(),
 "id": pk,
 })

 Mas na verdade, isso vai causar um erro quando executarmos via Postman, porque o request.data já é um dicionário quando fazemos a requisição como JSON.

O correto é atualizarmos o nosso teste para fazer a requisição com format="json":

APIClient().put(url, data=data, format="json")

 Mas ao invés de fazermos isso em todas requisições com payload, podemos adicionar a seguinte configuração em settings.py:

 

REST_FRAMEWORK = {
 'TEST_REQUEST_DEFAULT_FORMAT': 'json',
 }

 Com isso, todas requisições de teste utilizando APIClient irão enviar o payload como JSON, e assim, request.data não precisa ser convertido para um dicionário.

---

← [API Update Category](../m07-implementando-nossa-api-parte-2/f341-m07-a05-api-update-category.md) · [API Delete Category](../m07-implementando-nossa-api-parte-2/f341-m07-a07-api-delete-category.md) →
