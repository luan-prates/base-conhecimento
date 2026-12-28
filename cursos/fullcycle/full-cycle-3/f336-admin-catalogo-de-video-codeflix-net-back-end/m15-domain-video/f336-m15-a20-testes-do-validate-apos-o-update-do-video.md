---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain video"
aula: 20
titulo: "Testes do Validate apos o Update do Video"
duracao: "06:18"
status: transcrita
conteudo_id: 9511
video_id: "3623c9f2-4c5d-47bd-9bed-eecc1c1ff2ec"
temas: []
---

# Testes do Validate apos o Update do Video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain video](f336-m15-domain-video.md)

← [Caso de teste do Validate em caso de estado inválido](../m15-domain-video/f336-m15-a19-caso-de-teste-do-validate-em-caso-de-estado.md) · [Criando o enum Rating](../m15-domain-video/f336-m15-a21-criando-o-enum-rating.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. Bom, vamos dar prosseguimento então. Nesta aula aqui, a gente vai validar, a gente vai fazer um teste para verificar se a validação continuou funcionando mesmo após o update, né? Bom, a gente, com o conhecimento que a gente tem de como a classe foi implementada internamente, a gente sabe falar que, pô, vai continuar funcionando ok, né? Porque o validate e o update, eles não têm relação, um não vai atrapalhar o outro. Claro, né? Se eu atualizei para um estado inválido, vai quebrar a validação, e se eu atualizei para um estado válido, não vai quebrar. Mas no teste, a gente não pode pensar em como está implementada, né? A gente tem que pensar apenas por fora da classe vídeo. E por fora da classe vídeo, eu só sei que eu dei update, não sei o que aconteceu, depois eu tenho que validar e validar, continuou funcionando ok a hora que eu for validar ali, né?

**[00:48]** Eu preciso pensar nisso, eu não posso ficar pensando em como eu implementei para saber que teste eu vou fazer, ok? Então, pensando ali, por fora, pensando quem está consumindo essa classe, quem sabe como ela foi implementada internamente, eu preciso de um mecanismo para garantir que, após eu atualizar, o validate continua validando certinho. Então, eu vou fazer um teste rápido aqui, apenas por essa questão, né? E aí, acho que não vai precisar nem da gente implementar nada, os testes já vão resolver para a gente. Eu vou pegar esse mesmo update que eu fiz aqui, vou pegar esse cara, ok. E aí, meu teste vai ser validate, still working, still validating, né?

**[01:36]** Still validating after update, ok? Quero garantir que continua validando depois do update, né? After update, still valid state, ok? Continua validando após alterar para um estado válido, ok? Deixa eu só garantir que realmente estou alterando correto aqui. Então, beleza, eu falei tudo isso aqui, atualizar para um estado válido, agora, então, esse cara aqui, ele faz parte, na verdade, do meu R range, porque o meu update aqui ainda faz parte do R range, e o que eu quero testar de fato é o validate. Eu vou só criar aqui um notification handle, igual a new notification validation handle, beleza.

**[02:24]** E aí, eu dou um vídeo.validate, ok? E aqui, na verdade, não precisa, não tem retorno desse cara, e aqui eu passo a notification handle, ok? E aqui, eu não preciso, eu já tenho um teste verificando que está tudo alterado, aqui eu só preciso verificar, no meu assert aqui, se esse cara não trouxe erro. Has errors, choose, be false, ok? Não pode trazer nenhum erro. E é isso que eu preciso validar aqui, né? Após eu atualizar, se eu atualizar para um estado válido, continua tudo funcionando, tudo válido. Beleza, vem aqui. Aqui, né, validate, still validating, after update still valid state, ok, passou.

**[03:12]** Só aqui que eu vi que esse cara está errado. Beleza, e a gente vai fazer um segundo teste também, que vai ser quando quebrar, né? Se eu atualizar para um estado inválido, tipo aqui, get too long title, e aqui get too long description. Too long description. Eu quero, então, agora que ele quer, né, vou atualizar, e aí o meu notification, ele tem que ter erro, sim. Be true. E aqui, notification handler, ponto, errors. Eu posso também, né, só porque have count, true, né, na verdade, true.

**[03:57]** Have count true, have count true. Porque, bom, eu não preciso validar, eu já validei as mensagens aqui, né, aqui para cima, aqui. Fora que, além disso também, eu já validei, eu já validei bastante as mensagens lá no nosso teste da própria exception, né. Mas, de qualquer forma também, eu posso validar, se eu quiser garantir ali, né, para garantir a mais, eu posso também vir e validar as mensagens. Eu posso vir aqui. Ok. Eu posso até fazer junto aqui, né, mas melhor não. Vamos lá, pegar esse cara de novo. Notification, ponto, errors. Should be equivalent to. Ah, na verdade, faltou should, né. Should be equivalent to, beleza.

**[04:42]** Aí eu consegui fazer a mesma coisa aqui também. Ok, está reclamando aqui porque, na verdade, Validates to validation. Na verdade, eu vou validate. Generate errors after updating to invalid state. Então, pode atualizar para um estado inválido, né, tem que dar erros. Ok. Validate, generate errors after updating to invalid state. Beleza, é o que a gente precisa. E é o que a gente fez aqui, né. Mudei aqui para um estado inválido, né, um título muito grande, né, uma description muito grande, e aí eu espero aqui que ele me retorne, né, dois, dois erros ao final. Vamos verificar se isso aqui está rodando conforme a gente espera que role.

**[05:36]** Belezinha, tudo passou, ok. Então, perfeito. Aqui, né, após o update, a validação continua, a gente testou a validação, testou a instantização, está tudo aqui rodando ok, né. A nossa validação também continua tudo ali, belezinha, rodando bonitinho. Ok. Então, bom, por hora que o update, eu insert, perdão, né, o update, a instantiação está ok, né, na próxima aula aí a gente parte para criar os novos pontos ali que falta a gente criar, né, tem o rating, tem o vídeo, tem as imagens, tem bastante coisinhas aí para a gente trabalhar aí nas próximas, nas próximas aulas, beleza. Bom, muito obrigado por estar comigo mais uma aula e até lá. Abração, hein. Valeu.

---

← [Caso de teste do Validate em caso de estado inválido](../m15-domain-video/f336-m15-a19-caso-de-teste-do-validate-em-caso-de-estado.md) · [Criando o enum Rating](../m15-domain-video/f336-m15-a21-criando-o-enum-rating.md) →
