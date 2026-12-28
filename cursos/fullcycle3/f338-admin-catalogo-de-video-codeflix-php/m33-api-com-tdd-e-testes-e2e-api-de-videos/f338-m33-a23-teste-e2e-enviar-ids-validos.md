---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API com TDD e testes e2e api de videos"
aula: 23
titulo: "Teste e2e enviar ids válidos"
duracao: "02:16"
status: transcrita
conteudo_id: 9215
video_id: "60b198b5-9a2c-4b39-b763-b050e9c0a0db"
temas: []
---

# Teste e2e enviar ids válidos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API com TDD e testes e2e api de videos](f338-m33-api-com-tdd-e-testes-e2e-api-de-videos.md)

← [Implementar a validação de videos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a22-implementar-a-validacao-de-videos-no-laravel.md) · [Teste e2e validar response de ids](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a24-teste-e2e-validar-response-de-ids.md) →

## Transcrição

**[00:00]** O que a gente vai fazer agora, justamente, é enviar nesse nosso store aqui, tanto questões de categorias, ou seja, a gente tem que enviar categorias, mas categorias válidas, não adianta simplesmente passar qualquer UID aqui, não vai aceitar, por quê? Porque a nossa validação aqui já garante que esse valor realmente existe na tabela. Então veja, tem todas essas validações muito bem feitas aqui, então se esses valores não existirem, ou enviar valores inválidos, ele não vai aceitar, não vai simplesmente passar um array com qualquer valor. Então aqui agora, nesses velhos aqui, a gente vai passar valores reais, então vamos gerar aqui esses valores, vamos selecionar aqui nossas categorias, e aí disso, é sério, pega o nosso modelCategor, a gente importa o modelCategor, deixa eu só dar uma organizada aqui, ele importa de forma mais simples, então pega aqui o nosso modelCategor, lembra que é o model, não a entidade, vou gerar uma vector, aqui eu faço um count, eu vou gerar apenas 3, ou 2, vou gerar 3 registros, agora aqui eu mando um create, nesse create eu chamo aqui um método look, para pegar apenas o ID, e no final eu vou converter para array, então eu faço um true array, vou duplicar isso aqui para todos, então agora eu pego o Generous ID, estou gerando 3 gêneros, pego o modelGenerous, e por último o castMembers, castMembers, castMembers, pronto, e agora eu passo esses valores, então passo as categorias

**[01:46]** aqui, passo os gêneros aqui, e passo por último os castMembers, perfeito, então essa roda agora, teoricamente vai passar, então ctrl alt r, e passou, então com isso agora a gente enviou as categorias, não só categorias, mas categorias, gêneros e castMembers corretamente, que são valores reais, se eu tento passar aqui um ID que não existe, a nossa validação já vai garantir isso.

---

← [Implementar a validação de videos no laravel](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a22-implementar-a-validacao-de-videos-no-laravel.md) · [Teste e2e validar response de ids](../m33-api-com-tdd-e-testes-e2e-api-de-videos/f338-m33-a24-teste-e2e-validar-response-de-ids.md) →
