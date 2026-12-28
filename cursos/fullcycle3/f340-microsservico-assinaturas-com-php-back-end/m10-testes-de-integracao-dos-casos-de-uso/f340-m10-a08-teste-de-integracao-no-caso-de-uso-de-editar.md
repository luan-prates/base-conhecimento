---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 8
titulo: "Teste de integração no caso de uso de editar plano validar exception not found"
duracao: "02:54"
status: transcrita
conteudo_id: 13265
video_id: "5bf95112-9956-48ad-814a-e384560e0da7"
temas: []
---

# Teste de integração no caso de uso de editar plano validar exception not found

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de editar plano corrigir os testes](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a07-teste-de-integracao-no-caso-de-uso-de-editar.md) · [Teste de integração no caso de uso de retornar todos os planos](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a09-teste-de-integracao-no-caso-de-uso-de-retornar.md) →

## Transcrição

**[00:00]** Mas um teste importante que a gente pode fazer aqui, é justamente verificar se ele está retornando um exception quando não encontra um plano. A gente já sabe que sim, porque como a gente está utilizando o nosso find aqui, ele vai fazer isso. Mas de qualquer forma a gente pode cercar esse carinha. Vamos criar aqui um novo teste, vou até pegar aqui daquilo anterior que a gente fez, do dia do delete, que é a mesma ideia. Vou dar um CTRL-C aqui, CTRL-V, aqui a gente só muda o nosso edit, nosso editor na realidade. O user que é esse que a gente tem que injetar ele, conforme a gente fez aqui. Vou utilizar o nosso hook, vou utilizar o meu edit.

**[00:51]** Quando eu for duplicar a nossa linha, eventualmente vou ter que fazer mais testes, é mais fácil. Em vez de ser useCase, é useCase, isso fica perfeito, ele provavelmente continua passando certinho. UseCase, importar com o nosso .foundException, importar do lugar certo, certo? Aqui a gente passa um edit, onde eu passo o ID, tem que passar os valores aqui. Qual foi que a gente fez aqui? Eu vou passar um ID fake. Fake ID, beleza.

**[01:58]** E vamos ver se esse cara aqui funciona. Vou dar ele aqui, e veja o que está passando. Então ele realmente testou o .foundException quando eu passo o valor de um plano que não existe. Então se eu tentar editar um plano que não existe, vai testar o .foundException. Então com isso eu tenho essa amarração. Amarração também no useCase, porque se eventualmente o meu repositório, eu vou lá, mudo o repositório, mudo os testes dele, e eventualmente ele retorna uma exceção que não seja essa nossa .foundException, então não seria pegável. Agora dessa forma que a gente está passando um teste também no useCase, independente pra mim quem estourou esse nosso .foundException, eu vou conseguir interceptar isso, e validar que realmente está estourando .exception. Não quero saber de onde estourou, se foi na minha camada de infra, se foi no useCase, não importa.

**[02:48]** O importante é que tem que estourar essa .exception. E isso está feito e implementado com sucesso. É isso aí, e bora lá.

---

← [Teste de integração no caso de uso de editar plano corrigir os testes](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a07-teste-de-integracao-no-caso-de-uso-de-editar.md) · [Teste de integração no caso de uso de retornar todos os planos](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a09-teste-de-integracao-no-caso-de-uso-de-retornar.md) →
