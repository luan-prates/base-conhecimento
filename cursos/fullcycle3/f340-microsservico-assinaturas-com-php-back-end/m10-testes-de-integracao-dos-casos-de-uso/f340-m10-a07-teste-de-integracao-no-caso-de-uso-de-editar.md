---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Testes de Integração dos Casos de Uso"
aula: 7
titulo: "Teste de integração no caso de uso de editar plano corrigir os testes"
duracao: "02:46"
status: transcrita
conteudo_id: 13264
video_id: "bcd0ce5d-7dc9-493d-87fd-074769d0c316"
temas: []
---

# Teste de integração no caso de uso de editar plano corrigir os testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Testes de Integração dos Casos de Uso](f340-m10-testes-de-integracao-dos-casos-de-uso.md)

← [Teste de integração no caso de uso de editar plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a06-teste-de-integracao-no-caso-de-uso-de-editar-plano.md) · [Teste de integração no caso de uso de editar plano validar exception not found](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a08-teste-de-integracao-no-caso-de-uso-de-editar.md) →

## Transcrição

**[00:00]** agora vamos validar aqui o nosso bug, encontrar onde está esse erro se o erro está aqui, porque se eu passo essa entidade para cá eu já viola o meu, ou seja, o meu erro, porque ela já vai estar atualizada com o valor certinho, pelo menos teoricamente sim então eu vou debugar aqui, obviamente eu podia utilizar o phpUnit para fazer esse debug vou validar aqui, teste, vejo que aqui está ok, ele atualizou o nome e a description perfeito, se eu vesse aqui simplesmente e faço isso, retorne aqui o nosso plano provavelmente isso aqui vai dar certo, só que está errado, alguma coisa está errada veja que já passou, mas não está ok, então o grande ponto provavelmente está aqui o repositório que pode estar retornando o valor errado vamos ver aqui, aqui está ok também, realmente está ok perceba que até aqui está ok, então o que a gente vai fazer volta aqui para o nosso teste, e aqui então, debugar esse response poderia utilizar um dump, enfim, gosto de colocar o dd mesmo olha, o valor está ok também sem erro, por que que aqui deu erro?

**[01:37]** então deixa eu debugar aqui o nosso response e o nosso factor na realidade eu que estou validando o valor errado, porque eu estou validando o que tinha antes ainda o teste ficou errado, a implementação está certinha então aqui, eu tenho que verificar não com o valor anterior, mas com o novo valor igual a gente fez aqui, veja que não tem bug teste aqui, vamos dentro do teste, aqui vamos dentro do teste, aqui perfeito, removo aqui o nosso debug volta aqui de novo, provavelmente vai passar, vou dar todos os testes agora pga test, embora aqui não tenha que abrir todos os testes enfim, então está passando e está tudo ok, é exatamente isso que a gente precisa então, bora com a exploração

---

← [Teste de integração no caso de uso de editar plano](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a06-teste-de-integracao-no-caso-de-uso-de-editar-plano.md) · [Teste de integração no caso de uso de editar plano validar exception not found](../m10-testes-de-integracao-dos-casos-de-uso/f340-m10-a08-teste-de-integracao-no-caso-de-uso-de-editar.md) →
