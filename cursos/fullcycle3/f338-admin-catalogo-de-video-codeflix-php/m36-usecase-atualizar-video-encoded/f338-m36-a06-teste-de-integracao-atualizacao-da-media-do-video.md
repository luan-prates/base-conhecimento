---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 6
titulo: "Teste de integração atualização da media do vídeo no banco"
duracao: "06:02"
status: transcrita
conteudo_id: 9447
video_id: "6f9cbeb4-612a-4e43-a9b4-43ec8d823a79"
temas: []
---

# Teste de integração atualização da media do vídeo no banco

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Mock exception no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a05-mock-exception-no-teste-unitario.md) · [Fazer cast nos enums do model de video](../m36-usecase-atualizar-video-encoded/f338-m36-a07-fazer-cast-nos-enums-do-model-de-video.md) →

## Transcrição

**[00:00]** Ok, no nosso teste unitário a gente já garantiu o comportamento do nosso Visual Zcase, tá certinho, ele tá passando os parâmetros, tá estourando a CEP, não tá travando nada, até ali tá tudo certinho, exatamente como tem que ser, e agora a gente avisou o teste de integração pra validar que os dados realmente estão corretos, por exemplo, eu passei os dados pro meu repositório, ele realmente atualizou no banco, se os dados realmente estão corretos, exatamente isso que a gente vai testar agora, o nosso teste de integração pra validar inclusive este processo. Então vamos lá. Primeira coisa, pegar aqui o nosso teste de integração, CTRL J, vamos criar um novo terminal, CEP, item, make, dois pontos, teste, nossos testes aqui só pra seguir a mesma linha, tá ficando aí de testes, feature, endcore, Visual Zcase, video, e jogado aqui dentro.

**[00:51]** Então, se eu pegar aqui o nome do arquivo pra não ter erro, que é o nosso Visual Zcase que a gente criou, um, gente, vou testar esse cara aqui. Não esqueça o súbdito do teste, teste criado, e vamos trabalhar nele então. Vamos testar aqui, update, ou seja, update media in database, a gente vai garantir que realmente atualizou o valor no database, então, primeira coisa aqui, vamos criar um objeto no nosso Visual Zcase, então, Visual Zcase, CEP, nil, colocar o nome do nosso Visual Zcase, indico o depth, nil aqui eu vou injetar, então, 10, happy, a gente passa a nossa interface, vídeo, e postar a interface, beleza, vamos criar o nosso DTO de entrada, que é o nosso input, nil, colocar o nome do DTO, deixa eu pegar aqui pra não ter erro, vende em cor de vídeo o DTO, ele aqui eu tenho que passar o ID, esse ID, se eu gerar aqui um novo ID,

**[02:36]** vou fazer meio rápido, que a gente já fez tantas vezes, em persistir um ID no banco, vídeo, que é o nosso model, nome aqui model para model, vector, rate, beleza, eu estou passando um valor válido, deixa, passando aqui um ID válido, e eu preciso passar o encodedPath, então, encodedPath, ou seja, seria o valor que o microserviço de encoder retornou pra gente, vou chamar aqui de pathId, barra, vídeo, encoder, ponto, extensão, beleza, o nosso DTO está criado, agora eu pego o nosso useCase, useCase, o nosso metaseq, no metaseq eu passo input, temos o nosso response, e agora eu quero validar que realmente existe no banco, então, o que eu faço, eu disse, data, database, has, então, na tabela, mídias, vídeo, precisa ter uma mídia cujo o vídeoId, vamos valorizar nessa coluna, seja igual a este vídeoId aqui, eu posso pegar todo o nosso DTO, e que a coluna encoder, vou só

**[04:26]** pegar a coluna diretamente da tabela pra não ter erro, então, mídias, vídeo, encoderPath, estou garantindo que no banco vai ter este valor lá, inclusive depois que a gente vai fazer um teste ele vai ficar no banco de dados mesmo, é importante fazer este teste bem manual também, eu pego o nosso encoderPath, beleza, olha a nossa seção já está aqui, não sei o que estou dando erro, eu sempre esqueço isso, perfeito, agora vamos verificar, nem peguei o meu response, ctrl-alt-r e funciona de primeira, caramba, é um sinal que deu tudo certo lá, ou seja, ele atualizou corretamente nossa tabela de mídias este valor também, aí eu poderia pegar este response, validar o response, verificar se está tornando certinho, aí fica a teu critério descer mais um nível aqui nesses testes, mas no geral é isso, então veja o nosso teste de integração, pra garantir que realmente atualizou o vídeo, ou seja, a intenção do nosso teste aqui está certa, ok, exatamente o que a gente precisa.

---

← [Mock exception no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a05-mock-exception-no-teste-unitario.md) · [Fazer cast nos enums do model de video](../m36-usecase-atualizar-video-encoded/f338-m36-a07-fazer-cast-nos-enums-do-model-de-video.md) →
