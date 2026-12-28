---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 4
titulo: "Testes e2e cadastrar cast member"
duracao: "04:38"
status: transcrita
conteudo_id: 8157
video_id: "283f196e-8d1f-45fb-8967-2fdcc57d526a"
temas: []
---

# Testes e2e cadastrar cast member

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Testes e2e recuperar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a03-testes-e2e-recuperar-cast-member.md) · [Testes e2e atualizar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a05-testes-e2e-atualizar-cast-member.md) →

## Transcrição

**[00:00]** E agora nós vamos fazer o nosso teste de insert. Então, primeiramente, vamos testar onde eu passo um payload inválido, ou seja, com os dados do meu buddy inválidos, por exemplo, o nome ali é um preenchimento obrigatório. Então, se eu não passo o nome, o que que acontece? Nós temos que validar isso. Então, vamos testar esse primeiro cenário. Teste, inserção no app store, validei. Então, aqui nesse validation, o que que a gente pode fazer? Vamos fazer o nosso request, aqui, só para adiantar. Agora vai ser um post.json, e o segundo parâmetro aqui, veja que nesse post.json, o primeiro parâmetro é o rl e o segundo é o beira, ou seja, o buddy desse request, o terceiro array, que é os readers.

**[00:56]** Então, os dados aqui eu vou passar inválidos, ou seja, não vou passar nenhuma informação, de nome, de nada, porque eu não tenho retorno para informar que o nome é de preenchimento obrigatório, etc. Então, o status code, o status tem que ser agora de o space, http, some process. Entity, esse daqui, que é o 422, seu ordem. Beleza? Então, quando eu passo os dados inválidos, já está pegando, e a gente pode testar inclusive a estrutura.

**[01:45]** Eu vou dar um dump aqui, só para a gente ver o que nós temos. Response, dump. Então, veja que eu estou falando que o name é de preenchimento obrigatório e o type também, perfeito. Então, estou validando os dois tipos que eu não passei. Aí você também pode testar variações, por exemplo, lá no nosso type eu tenho a validação para inteiro, então você pode passar um string para ver o que acontece e testar todas as possibilidades. Vamos pegar o nosso response, asset, reason e estrutura. A estrutura que eu espero é justamente essa daqui, tem que ter um message, errors, name e type. Agora eu vou repetir isso daqui, só que agora eu vou passar dados válidos.

**[03:00]** Agora eu vou passar dados realmente válidos, então eu vou passar um name correto e um type 1. Agora o status code tem que ser de created, que é de 201, e a estrutura que ele vai me dar aqui é justamente a que lidera com todos os dados e checar se acabou de ser preenchido. E por último, o que eu posso testar também, além de tudo isso, é ver se realmente existe esse cara no banco.

**[03:56]** Embora a gente já tenha o teste de integração no nosso repositório que já garante isso, mas é que eu vou reforçar se der. Vou usar aqui um index, asset, database has, na tabela has members, eu vou verificar se existe um registro cujo name bate com este name que a gente passou aqui. Mando inserir, ou seja, mando testar e passou. É isso aí, e bora para os nossos próximos testes.

---

← [Testes e2e recuperar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a03-testes-e2e-recuperar-cast-member.md) · [Testes e2e atualizar cast member](../m19-tests-e2e-api-cast-members/f338-m19-a05-testes-e2e-atualizar-cast-member.md) →
