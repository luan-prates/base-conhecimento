---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API"
aula: 11
titulo: "Correção código aula (Criando o Django Repository)"
duracao: ""
status: material
conteudo_id: 12372
video_id: ""
temas: []
---

# Correção código aula (Criando o Django Repository)

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API](f341-m06-implementando-nossa-api.md)

← [Criando o Django Repository](../m06-implementando-nossa-api/f341-m06-a10-criando-o-django-repository.md) · [Implementando a API de Listagem](../m06-implementando-nossa-api/f341-m06-a12-implementando-a-api-de-listagem.md) →

## Conteúdo

Olá Pessoal.

Precisamos ajustar um ponto após a aula: Criando o Django Repository

Correção: o código utilizado durante a aula não estava atualizado com a interface do CategoryRepository, e ficou faltando o método update.

Por favor, fazer as seguintes alterações:

1 - Na interface CategoryRepository, adicionar:

` @abstractmethod
 def update(self, category: Category) -> None:
 raise NotImplementedError`

2 - Na classe DjangoORMCategoryRepository, adicionar:

` def update(self, category: Category) -> None:
 self.model.objects.filter(pk=category.id).update(
 name=category.name,
 description=category.description,
 is_active=category.is_active,
 )`

Obrigado e ótimos estudos.

---

← [Criando o Django Repository](../m06-implementando-nossa-api/f341-m06-a10-criando-o-django-repository.md) · [Implementando a API de Listagem](../m06-implementando-nossa-api/f341-m06-a12-implementando-a-api-de-listagem.md) →
