---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Final"
aula: 6
titulo: "Testes e2e e criar novo registro na API"
duracao: "06:07"
status: transcrita
conteudo_id: 13646
video_id: "992dae87-52da-42a0-a343-fe72203b8489"
temas: []
---

# Testes e2e e criar novo registro na API

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Final](f340-m14-final.md)

← [Fazendo mais testes e2e](../m14-final/f340-m14-a05-fazendo-mais-testes-e2e.md) · [Testes e2e de validação](../m14-final/f340-m14-a07-testes-e2e-de-validacao.md) →

## Transcrição

**[00:00]** Então vamos continuar com a nossa camada de infra finalizando aqui a nossa API agora a gente vai fazer o nosso post pro cadastro ou pro show, tanto faz então aqui no vamos usar o cadastro além de retar aqui o request, depois a gente vai avaliar isso também eu preciso retar aqui o nosso create, se não me engano esse é o nome plan, use case beleza aqui tem um plano que retorna pra mim eu faço use case, execute, create plan.jo deixa eu apertar aqui o nosso create plan.jo, que é o input que ele precisa e aqui a gente passa as informações do nosso create plan.jo então o que eu preciso de nome e a description name e eu passo a description se eu quiser usar esse input, eu prefiro simplesmente usar name praticamente eu gosto assim mais enxuto, menos código certo? então passo na name e description eu preciso validar isso aqui pra ver se informou o name e description e já criamos a nossa classe de validação p, artisan, make, 2 pontos, request store, plan e se você quiser separar aqui por modos, deixa aqui plans eu coloco store, plan, request aqui o índice do nosso store plan, request, dele aqui alt, var, espaço, patrol, nunca esqueça disso e a gente passa nossas validações, show, name e description, perfeito

**[01:44]** nenhum deles é único, tá ok eu só preciso dessa validação pra garantir que esses dados serão informados porque se eu não coloco ela, vai quebrar por mais que o meu domínio tenha essa informação, ou seja, tenha a validação é importante ter aqui na nossa infra também então aqui a gente tem o nosso plano o que eu vou fazer então? a gente tem o nosso resource, então return e o plan resource, e eu passo o nosso plano se eu quiser converter ele aqui pra um collection pode acho que nem precisa a gente avalida aqui no teste, ver se vai quebrar ou não e vamos usar ele no nosso cadastro esse aqui é o nosso teste pra passar teste faço assim, show, wait e o plan só brincadeira vou usar um post JSON, já que o verbo HTTP é JSON route, o nome da nossa rota é plans.store vou colocar aqui esse route posso trabalhar com parâmetros nomeados por isso o PHP que é muito bom o ri, que é o primeiro parâmetro, é este o data, já pensa neles e aqui a gente podia passar alguns headers eu vou passar um header aqui só pra mostrar que é possível a gente customizar eles beleza?

**[03:11]** aqui no data, eu vou passar um name e uma description só vou passar, a ideia é que ele realmente cadastre e agora eu valido o que ele retornou então faço um assert um assert created retornar um 201 faço aqui um assert JSON estrutura que eu espero é retorna um data e dentro do data tem um id, name e description identificar tudo isso aqui vamos rodar quebrou aqui, retornou um 200 e aqui pra retornar um status code a gente tem que envelopar isso aqui na versão 8.4 PHP eu não preciso mais envelopar dentro de parênteses aqui a gente consegue passar o status eu passo um response status com 201 eu posso até pegar aqui a de response status HTTP Client HTTP created ou 201 qual das contas?

**[04:47]** aqui, está vindo falo o teste aqui de novo está falhando ainda, vamos ver porque falhou um teste que tinha passado antes vamos para a page ali era 20 e retornou 15 fiz errado nele ou foi um eventual nesse teste aqui teste vou rodar aqui de novo interessante, ele começou a falhar mas o nosso create plan já está funcionando parece que o per page aqui doou deixa vou deixar aqui ah tá eu acabei combinando aqui um mais em que?

**[05:53]** porque a tecla de atalho é o que eu faço para pausar a gravação do OBS falha minha aqui ele tinha passado antes, não fazia sentido ele parar de passar enfim, funcionou e é isso aí que a gente precisa bora continuar

---

← [Fazendo mais testes e2e](../m14-final/f340-m14-a05-fazendo-mais-testes-e2e.md) · [Testes e2e de validação](../m14-final/f340-m14-a07-testes-e2e-de-validacao.md) →
