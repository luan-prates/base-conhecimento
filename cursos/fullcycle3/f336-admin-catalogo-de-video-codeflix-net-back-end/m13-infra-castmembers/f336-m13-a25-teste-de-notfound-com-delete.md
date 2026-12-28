---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Infra CastMembers"
aula: 25
titulo: "Teste de NotFound com Delete"
duracao: "02:46"
status: transcrita
conteudo_id: 8983
video_id: "bc433bc9-00d6-4653-92c8-d0b3f5fd6ed1"
temas: []
---

# Teste de NotFound com Delete

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Infra CastMembers](f336-m13-infra-castmembers.md)

← [Teste do DeleteCastMember](../m13-infra-castmembers/f336-m13-a24-teste-do-deletecastmember.md) · [Teste do Update](../m13-infra-castmembers/f336-m13-a26-teste-do-update.md) →

## Transcrição

**[00:00]** Fala pessoal, beleza? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nesta aula aqui a gente vai dar para o segmento, na última aula a gente fez o delete. E a gente vai fazer o not found também, o throw when not found do delete. Que vai ser bem parecido com o que a gente fez ali no get. Deixa eu tirar esse carinha aqui. Throw when not found. Coloca esse carinha aqui, throw when not found. Então bom, a gente não vai precisar desses caras todos aqui. Só daqui para baixo. Vamos precisar de um ID. var randomGid igual a Gid, meu Gid, ok. E aqui vai ser o randomGid.

**[00:46]** randomGid, ok. Aqui é só trazer o nosso Gid. Bom, então ok, eu vou dar um handle aqui. Só que esse handle ele não vai achar, ele vai jogar um exception. Então aqui eu vou chamar de action esse cara. E colocar esse cara aqui dentro. Async, ok. Então ok, eu preciso verificar se ele vai de fato jogar um exception aqui. Então vamos lá novamente. var, opa, var não né. action.shouldThrow throwAsync na verdade, shouldThrowAsync. Vai ser o not found. O que ele tinha que lançar?

**[01:33]** notFoundException. notFoundException, ok. Ok, action.shouldThrowAsync notFoundException. WithMessage, qual que é a mensagem que a gente quer? Vai ser CastMember o id do CastMember aqui. Vamos colocar ele aqui dentro né. E vai ser o nosso random. randomGid. Cadê? randomGid notFound. É isso que a gente espera, ok. Ele está reclamando aqui só porque eu preciso dar um await nesse cara. E está tudo certo. Vamos ver então aqui se ele roda bonitinho. showRandomFound. ShowRandomFound. Vamos lá, tchã tchã tchã.

**[02:23]** ShowRandomFound. E beleza, passou realmente né. Jogando o exception para fora quando não encontrado. É isso que a gente precisava testar aqui. E beleza, nos deletes, acho que a gente fechou né. Acho não, na verdade nos deletes a gente fechou. Na próxima aula a gente parte para os próximos use cases. E obrigado também pela presença. Obrigado por estar comigo mais uma aula. Até a próxima, abração, valeu.

---

← [Teste do DeleteCastMember](../m13-infra-castmembers/f336-m13-a24-teste-do-deletecastmember.md) · [Teste do Update](../m13-infra-castmembers/f336-m13-a26-teste-do-update.md) →
