---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Agregado de Categoria"
aula: 2
titulo: "Adicionando validações na categoria"
duracao: "04:01"
status: transcrita
conteudo_id: 10889
video_id: "4d192229-14e9-434d-a760-82875eeb65fa"
temas: []
---

# Adicionando validações na categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Agregado de Categoria](f334-m04-agregado-de-categoria.md)

← [Criando a entidade categoria](../m04-agregado-de-categoria/f334-m04-a01-criando-a-entidade-categoria.md) · [Testes da entidade categoria](../m04-agregado-de-categoria/f334-m04-a03-testes-da-entidade-categoria.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. Nessa aula a gente vai trazer agora a parte das validações, antes de trazer a parte dos testes, porque na parte dos testes a gente precisa das validações, porque ele tem lá o Trolls Validation, etc. Então a gente vai trazer a parte dos testes e a gente vai também ajustar aqui pra comportar esse cara, a gente possivelmente vai precisar trazer as duas exceptions de Domain Validation também, então vamos preparar essa outra parte do terreno aqui antes da gente começar a trazer os testes. Então bora lá, estou aqui no nosso Admin, vamos abrir aqui a parte de Validation, vou copiar o package inteiro mesmo e vou colar aqui.

**[00:47]** Vamos ajustar, temos aqui o Error, temos aqui o Validator, aqui ele está importando esse javalingerror, mas vamos tirar, não é o javalingerror, é o error aqui do próprio pacote mesmo. Handler, aqui a mesma coisa, então implementa o Validation correto e importa o pacote de erro correto e tira os importes inválidos. Agora a gente precisa vir aqui para o pacote de exception, vamos trazer o Domain e o Notification, para aqui as exceptions, Domain, aqui beleza, Notification, beleza.

**[01:42]** Aqui o Notification a gente já trouxe, então vamos ajustar o import, e o Trouse Validation vamos ajustar o import aqui também, beleza, tem que trazer o import certo aqui, show de bola. Então trouxemos esses dois caras aqui da parte de Validation, agora a gente pode ir trabalhar aqui na parte do Validate, o Validate o que a gente vai fazer? A gente vai trazer isso aqui, ele vai ser public void Validate, a gente pode devolver a própria categoria, não tem problema.

**[02:35]** Ele recebe um ValidatorHandler e faz as validações, então aqui a gente traz o ValidatorHandler, beleza, vamos fazer o Djama um pouquinho mais enxuto mesmo, então vamos tirar o Return, e aí o Handler apende NameShouldNotBeEmpty, e aí isso aqui a gente tira. Da mesma forma que a gente validou o Name, a gente pode também, e deve na verdade, validar o ID, então ID, IDShouldNotBeEmpty, beleza, temos o básico aqui da validação que a gente está fazendo lá.

**[03:28]** Quantidade de caracteres não vamos trazer porque isso aqui pertence ao Domain do Admin, beleza, então trouxemos o Validate, trouxemos as Exceptions de validação de negócio e trouxemos a estrutura de Validation aqui, estamos reaproveitando bastante coisa do nosso pacote Domain, na próxima aula a gente traz os Tests para garantir que estão funcionando. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Criando a entidade categoria](../m04-agregado-de-categoria/f334-m04-a01-criando-a-entidade-categoria.md) · [Testes da entidade categoria](../m04-agregado-de-categoria/f334-m04-a03-testes-da-entidade-categoria.md) →
