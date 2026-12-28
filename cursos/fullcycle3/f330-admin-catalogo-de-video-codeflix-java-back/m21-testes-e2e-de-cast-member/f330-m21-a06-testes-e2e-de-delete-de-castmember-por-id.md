---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Testes e2e de cast member"
aula: 6
titulo: "Testes e2e de delete de castmember por id"
duracao: "05:09"
status: transcrita
conteudo_id: 9290
video_id: "340b7794-eb1a-48f7-b04c-7b7a24393baa"
temas: []
---

# Testes e2e de delete de castmember por id

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Testes e2e de cast member](f330-m21-testes-e2e-de-cast-member.md)

← [Testes e2e de atualização de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a05-testes-e2e-de-atualizacao-de-castmember-por-id.md) · [Testes de regressão manual com postman](../m21-testes-e2e-de-cast-member/f330-m21-a07-testes-de-regressao-manual-com-postman.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai fazer o último método que está faltando para testar end-to-end, que é o do delete por AIG. Então, bora lá, vamos copiar aqui, esse aqui mesmo é ok, vamos trazer ele para baixo. Então, isso aqui não importa, isso aqui não importa, isso aqui não importa. Isso aqui a gente pode usar o próprio fixture.name e o fixture.castmember.type E aqui a gente vai precisar do delete, então a gente tem dois aqui, vamos até um deles, vamos copiar e vamos trazer aqui para cima.

**[00:58]** Então, delete a castmember, castmembers, castmemberid, e agora sim. Então, a gente vai chamar aqui o delete a castmember, actroid, e aí a gente vai fazer o assert aqui do status, que é isso, no content. Perfeito, e aí a gente vai fazer o seguinte, como é o delete, faz sentido a gente testar que antes o delete tinha dois caras, depois do delete ficou apenas um cara, e depois do delete, esse cara aqui, ele não existe mais.

**[01:43]** Existe.byid.getValueAssertFalse, aí, show de bola. Agora, o segundo teste de delete importante é o seguinte, I should be able to not see an error by deleting an invalid castmember. Beleza, então a gente vai basicamente passar um id qualquer e garantir que ele vai retornar um no content mesmo, porque é indiferente se ele de fato deletou ou não deletou.

**[02:30]** Então, a gente não precisa mais desse id aqui, a gente vai usar um id genérico, a gente não precisa mais garantir que ele foi deletado e que antes tinha dois e depois continua tendo dois. Perfeito, vamos executar aqui os nossos testes. As a catalog would mean I should be able to not see an error by deleting an invalid castmember. Eu acho que eu vou, vamos esperar passar, e aí a gente muda esse nome porque ele não está tão bom. As a catalog would mean I should be able to see no content after deleting a castmember with invalid identifier.

**[03:22]** Acho que fica um pouco mais adequado. I should update a castmember, vamos ver onde que ele deu essa divergência. Ah, tá, claro, esse cara aqui está inválido mesmo, ele não é, esse cara aqui is created, ah, o created at é, beleza, então assert not equals do created para o update, porque de fato a gente fez um update aqui, então esses caras não vão ser mais iguais. Beleza, e esse aqui, vamos mudar o nome então.

**[04:08]** As a catalog would mean I should be able to delete a castmember with invalid identifier. Agora vamos rodar todos de uma vez para garantir que está tudo passando bonitinho, e agora esse teste também ficou um pouco mais claro, o castmember não estava inválido, o id que eu passei que era inválido, e eu só não preciso ver um erro, então isso significa que eu posso deletar um castmember com um id inválido. Então, bora lá, rolando os últimos testezinhos para sair com a consciência limpa de que todos os testes, de que o nosso código está testado bonito, e excelente, então 11 testes em gitmend aqui passaram.

**[05:05]** Bom, é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Testes e2e de atualização de castmember por id](../m21-testes-e2e-de-cast-member/f330-m21-a05-testes-e2e-de-atualizacao-de-castmember-por-id.md) · [Testes de regressão manual com postman](../m21-testes-e2e-de-cast-member/f330-m21-a07-testes-de-regressao-manual-com-postman.md) →
