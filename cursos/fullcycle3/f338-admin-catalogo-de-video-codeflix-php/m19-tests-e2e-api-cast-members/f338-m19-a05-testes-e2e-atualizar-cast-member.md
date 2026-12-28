---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 5
titulo: "Testes e2e atualizar cast member"
duracao: "04:27"
status: transcrita
conteudo_id: 8158
video_id: "e4ea5693-abfa-41d0-b235-b7cd26b35daf"
temas: []
---

# Testes e2e atualizar cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Testes e2e cadastrar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a04-testes-e2e-cadastrar-cast-member.md) · [Testes e2e deletar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a06-testes-e2e-deletar-cast-member.md) →

## Transcrição

**[00:00]** Agora então nós vamos fazer o nosso teste end-to-end para update, e no update ele tem três cenários, o primeiro cenário onde a gente tenta atualizar um registro que não existe, passar um ID inválido, onde a gente tem validade também, temos o segundo cenário de validação, onde eu passo dados inválidos, e o terceiro cenário é onde eu realmente passo os dados válidos e vamos ver como se comporta. Vamos testar o primeiro cenário. Então teste a update not found, vou copiar aqui em cima, o update a gente faz agora uma request do tipo put JSON, veja que os parâmetros aqui são semelhantes, então a gente espera o primeiro parâmetro é o URL e o segundo é o data com os dados, vou passar meus dados válidos, mas eu vou passar um ID inválido, se eu passo dados inválidos aqui agora já cai na nossa validação, e aqui no ID, vou passar aqui um fake ID, então logo essa response aqui tem que ser do tipo 414, acerto o status, tem que ser um response, HTTP not found, se eu rodo aqui, beleza, próximo teste, agora vou validar com a validação, ou seja, onde eu vou passar um ID que realmente existe, então para isso eu tenho que criar uma nova,

**[01:44]** deixa eu copiar aqui onde eu criei, aqui, então eu crio um novo Cast Member, agora eu passo um ID válido aqui, então passo um ID válido, porém agora eu vou passar com os dados inválidos, por exemplo, eu vou passar o type, vou passar apenas o name, então logo aqui eu tenho um HTTP, um type of process, um processable entity, beleza, que é o nosso 422, e eu vou validar a estrutura também, exatamente como eu fiz aqui, neste aqui, vou entrar no message, errors, e aqui apenas um erro para o type, que eu não informei o type, maravilha, rodo este teste, opa, retornou um status de 200, olha só, nossa validação ali, alguma coisa não está certo, vou abrir meu Cast Member Controller, aqui o nosso Update, porque aqui na validação o type eu deixei ele como opcional, legal, legal, legal, legal, então eu vou trocar aqui, eu não vou passar o name, só o name que ele é obrigatório, não vou passar nada, logo o erro aqui vai retornar um name, rodo de novo, passou, maravilha, agora eu repito

**[03:30]** este teste aqui, onde eu realmente faço o nosso teste de Update, vou passar um novo name, e o name, agora o status code tem que ser de 200, de ok, e a estrutura que eu tenho daqui, retorna, posso fazer a estrutura exatamente como a gente fez aqui, no create, vou fazer isso aqui, estrutura no canal dele, com o id, o name, o type, o create at, e eu vou ver se existe no banco em Cast Members, este new name, com isso eu garanto que realmente atualizou o registro que tem aqui, rodo de novo, e passou, maravilha, nosso teste de Update também está pronto.

---

← [Testes e2e cadastrar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a04-testes-e2e-cadastrar-cast-member.md) · [Testes e2e deletar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a06-testes-e2e-deletar-cast-member.md) →
