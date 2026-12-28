---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Implementando nossa API - parte 2"
aula: 9
titulo: "Desafio - Implementar API para PATCH"
duracao: ""
status: material
conteudo_id: 12399
video_id: ""
temas: []
---

# Desafio - Implementar API para PATCH

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Implementando nossa API - parte 2](f341-m07-implementando-nossa-api-parte-2.md)

← [Teste end to end e pirâmide de testes](../m07-implementando-nossa-api-parte-2/f341-m07-a08-teste-end-to-end-e-piramide-de-testes.md) · [Código-Fonte](../m07-implementando-nossa-api-parte-2/f341-m07-a10-codigo-fonte.md) →

## Conteúdo do material

Atualmente, nossa API permite apenas a atualização completa via método **PUT**, onde todos os campos da entidade são substituídos pelas informações do payload.

Agora, precisamos implementar o método **PATCH**, permitindo que apenas alguns campos sejam alterados, mantendo os demais inalterados.

 

**Instruções de Implementação**

1. **Atualização da View** Adicione o método partial_update no arquivo views.py com a seguinte assinatura:
 Python
 def partial_update(self, request, pk: UUID = None) -> Response:

 ...

 

1. **Estratégia do Serializer** Para lidar com a atualização parcial no Serializer, você tem duas opções:

- **Opção A:** Criar um serializer específico para essa requisição, definindo todos os campos (name, description, is_active) como opcionais (required=False).
- **Opção B:** Reutilizar o UpdateCategoryRequestSerializer passando o argumento partial=True. Exemplo de implementação:

Python
 serializer = UpdateCategoryRequestSerializer(data={

 **request.data,

 "id": pk,

}, partial=True)

 

1. **Regra de Negócio** A entidade deve ser atualizada apenas com os valores passados no payload.

- **Exemplo:** Caso o payload contenha apenas o campo "description", somente a descrição deve ser alterada na entidade. O name e is_active devem permanecer com seus valores originais.
- **Observação:** O pk (ID) será sempre passado, de forma similar ao que já é feito no método update.

**Requisitos de Testes** Escreva testes automatizados garantindo que a atualização parcial funcione isoladamente para cada campo. Crie cenários onde o payload contenha apenas:

- name
- description
- is_active

**Importante:** Nos testes, verifique explicitamente se os campos que **não** foram enviados no payload permaneceram inalterados.

 

**Dependências** Não se esqueça de adicionar (ou atualizar) no seu projeto o arquivo requirements.txt listando todas as dependências do seu projeto Python. Esse arquivo é essencial para que o pip instale as bibliotecas necessárias.

 

**Entregável**

- Link para o repositório público no GitHub (ou GitLab/Bitbucket).
- O repositório deve conter o código-fonte, os testes e o arquivo requirements.txt.
- **Todo o código deve estar na branch main.**

---

← [Teste end to end e pirâmide de testes](../m07-implementando-nossa-api-parte-2/f341-m07-a08-teste-end-to-end-e-piramide-de-testes.md) · [Código-Fonte](../m07-implementando-nossa-api-parte-2/f341-m07-a10-codigo-fonte.md) →
