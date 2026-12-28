---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de Categoria"
aula: 6
titulo: "Testes integrados do método delete do gateway de categoria"
duracao: "04:24"
status: transcrita
conteudo_id: 11173
video_id: "a92d29ed-cb2f-4947-82d2-5ce68d81c778"
temas: []
---

# Testes integrados do método delete do gateway de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de Categoria](f334-m07-gateway-de-categoria.md)

← [Implementando o método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a05-implementando-o-metodo-save-do-gateway-de.md) · [Implementando o método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a07-implementando-o-metodo-delete-do-gateway-de.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula, e na aula de hoje a gente vai fazer o TDD, os testes, do Delete by ID, certo? Então bora lá, eu já estou com o meu Category Elasticsearch Gateway Test aberto aqui, eu vou adicionar o this aqui só por conta do meu TOC, gosto de manter tudo padronizado, E o que a gente vai fazer é o seguinte, vamos criar um novo método, given by ID, when calls delete by ID should delete, beleza, e a gente também pode testar a deleção de um ID inválido, então, given a invalid ID, when calls deleted, should be ok, então, basicamente o que a gente vai fazer aqui é, given, when, then, então a gente vai ter aqui um fixture.categories.aulas vamos colocar esse cara aqui para um final var aulas, a gente vai dis.categoryRepository.save

**[01:40]** categoryDocument.fromAulas, deixa eu ver se tenho, é só save mesmo, beleza, aqui a gente já está persistido, aí agora o que a gente vai fazer é, dis.categoryGateway.deleteByID aulas.id, e uma coisa que a gente deve fazer aqui também, assertions.assertTrue, dis.categoryRepository.existsByID e vamos colocar aulas.id aqui para uma variável, actualExpectedID, beleza, final var, show de bola então a gente vai passar esse ID aqui e esse ID aqui também, então, com esses primeiros métodos aqui, a gente garante que a gente está persistindo, atrela o ID aqui, e aí eu verifico que esse cara está na base, a gente vai chamar o delete, e a gente vai chamar o mesmo cara aqui, garantindo que acerte false, beleza, e aí a gente vai fazer a mesma coisa aqui embaixo, só que aqui embaixo eu nem preciso instanciar, tampouco salvar, e o final ID aqui a gente pode passar aqui, qualquer, e a gente vai simplesmente chamar esse cara, e o dem

**[03:30]** basicamente o assertions, assertDoesNotTrue, é basicamente isso aqui, a gente não vai ter nenhum given when, show de bola, então, de praxe, a gente vai rodar nossos testezinhos, obviamente eles vão quebrar porque a gente não implementou, então vai retornar o unsupportedOperationException e aí na próxima aula agora a gente faz a implementação correta dos nossos testes, eu preciso lembrar que como a gente está fazendo teste integrado com teste container, ele é lento para ficar essas brincadeirinhas de rodar o teste sabendo que vai quebrar, mas ok, a gente vai acertando isso espero que vocês tenham gostado, vejo vocês na próxima aula

---

← [Implementando o método save do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a05-implementando-o-metodo-save-do-gateway-de.md) · [Implementando o método delete do gateway de categoria](../m07-gateway-de-categoria/f334-m07-a07-implementando-o-metodo-delete-do-gateway-de.md) →
