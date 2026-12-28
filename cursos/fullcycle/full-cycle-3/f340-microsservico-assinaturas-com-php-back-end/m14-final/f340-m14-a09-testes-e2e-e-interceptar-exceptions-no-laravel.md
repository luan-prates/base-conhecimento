---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 9
titulo: "Testes e2e e interceptar exceptions no laravel"
duracao: "05:31"
status: parcial
conteudo_id: 13649
video_id: "9cc48d01-bc17-4668-9176-dadfe478df5f"
temas: []
---

# Testes e2e e interceptar exceptions no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Testes e2e e recuperar plano pelo id](../m14-final/f340-m14-a08-testes-e2e-e-recuperar-plano-pelo-id.md) · [Testes e2e e atualizar registro na API](../m14-final/f340-m14-a10-testes-e2e-e-atualizar-registro-na-api.md) →

## Transcrição

> A legenda da plataforma termina em 04:53 de 05:31. O restante está pendente.

**[00:00]** então agora nós vamos interceptar a nossa seção, que é essa daqui, para estourar um 404 em vez de ser um 500, quando não encontrar um plano, então só para mostrar aqui, por exemplo de curiosidade, vamos abrir aqui o nosso log, esperar aqui, botar esse teste aqui de novo, estudou? vai ver aqui que estourou justamente aquela seção que a gente colocou, planeado falno, tá aqui ó, bonitinho, a nossa seção de domínio, que é essa daqui, domínio, recepcion, recepcion aqui, por padrão o R500, então a gente tem que interceptar ela para retornar um erro 400, 404 na realidade, beleza, agora vamos só para conferir, main, recepcion, recepcion, a gente notifica o recepcion e a gente validate o recepcion, então a gente tem que interceptar as duas, no Laravel 11, tem aqui dentro de OOPS WRAP, dentro de WRAP, aqui a gente tem nossas recepcion, recepcion, agora eu faço aqui, recepcion, render, se não me engano eu meto render mesmo,

**[01:40]** agora aqui eu pego qualquer exceção, callback, function, aí a recepcion aqui, eu vou pegar a recepcion do tipo específico, qualquer exceção, no caso aqui, callback, recepcion, está lá no nosso domain, recepcion, vou só dar um dd aqui para cair aqui, para não ter certeza, eu vou pegar a mensagem, e vamos ver, vou rodar aqui, para ver se cai ali no nosso, não caiu, ainda é interceptá-la aqui, vou ver esse request, depois eu vou dar uma conferida na doc, interceptá-la para saber que está caindo ali, olha lá, bot found, perfeito, então aqui eu já estou chegando nela, beleza, aí o request já está aqui depois, então agora, como eu já estou aqui, eu faço simplesmente um return, response, JSON, e aqui eu customizo, então aqui, eu passo o nosso message, em vez de ser end.found, eu posso pegar o nosso getMessage, que é a mensagem que retornou lá, e o statusCode é um 404, muito bom, vou rodar aqui, testes,

**[03:22]** passou, muito bom, então a gente já interceptou a primeira, para interceptar as próximas, eu simplesmente faço isso aqui, e que eu vou passando quais receptos eu quero interceptar, a próxima é o nosso domain validation, não, não é esse, vou colocar o nome aqui, é a IntValidationReception, eu tenho que retornar um 422, IntValidationReception, pega a mensagem que me deu, e retorna um 422, muito bom, a gente já interceptou, então com isso, a gente garante que as nossas exceções que foram lançadas pelo domínio, serão interceptadas pela nossa camada de infra, e retornarão no formato que a gente espera, e bora continuar.

**[04:20]** Obrigado por assistir. Legendas pela comunidade Amara.org

---

← [Testes e2e e recuperar plano pelo id](../m14-final/f340-m14-a08-testes-e2e-e-recuperar-plano-pelo-id.md) · [Testes e2e e atualizar registro na API](../m14-final/f340-m14-a10-testes-e2e-e-atualizar-registro-na-api.md) →
