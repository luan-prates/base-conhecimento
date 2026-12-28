---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 20
titulo: "Testar comportamentos de atualizar a entidade de assinatura do usuário"
duracao: "04:21"
status: transcrita
conteudo_id: 13470
video_id: "d133349a-a877-4e57-9c31-7bc82d1a6b5b"
temas: []
---

# Testar comportamentos de atualizar a entidade de assinatura do usuário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar comportamentos da entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a19-testar-comportamentos-da-entidade-de-assinatura.md) · [Criar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a21-criar-o-agregado-de-subscription-transaction.md) →

## Transcrição

**[00:00]** Então continuando aqui, o que a gente tem que fazer agora? A gente já validou a atualização do plano, a data do último pagamento, esse aqui também, eu pedei a atualização da data de quando encerra a assinatura, e agora a gente precisa de outros, esse que ativa, certo? Então vamos usar esse aqui, o que ativa e o que não ativa. Por default, o nosso plano está ativo, o ativo está true, então não precisa nem verificar isso, já vai estar true.

**[00:53]** Posso até verificar, então posso fazer a subscription, ativo, o be true ou be true. Beleza, esse aqui já está ok, ponto validando antes estava ok, já estava ativo e vai estar ativo. Agora eu vou chamar primeiramente o nosso inactive, não precisa passar nenhum parâmetro. Uma vez que eu chamei o inactivo, que é a nossa action, esse valor passa para falso, beleza? E agora eu vou ativar ele novamente, o que eu faço para ativar? Chamo o nosso inactivo, uma vez que eu chamei ativo, o valor de ativo passa para true novamente, então aqui é falso.

**[01:43]** O valor de full ativo, validei, ok. Uma vez que está ativo, eu inativei, o valor passa para ser falso. Ativo novamente, o valor passa para ser true, então a gente fez vários cheques aqui. Vamos ver, a gente já testou dois métodos em uma chamada só, um teste só, perfeito. E agora o nosso próximo, cancel, cancel, dismiss, beleza? Então agora que a gente pega o nosso cancelado.

**[02:44]** Então primeiramente, o cancelado por default está falso, certo? Aí aqui a gente vai cancelar, então a gente cancela, chamo o método cancel, aí o cancel passa para falso, passa para true, aí agora a gente vai voltar a descancelar, então o reactive, e o cancelado passa para falso. Olha, alguma coisa ficou errada ali, vamos ver por que. Porque o cancelado tinha que estar true, agora é verificar também se o erro não está aqui.

**[03:31]** Quando eu cancelo, o valor tem que ser true, e quando eu reativo, o valor de cancelado tem que ser falso. A implementação estava errada, por isso que é bom o teste, tá vendo? Sem teste a gente não teria pegado isso. Ou poderia ter pegado, mas talvez esteja em produção, enfim. Veja que a nossa opção também de cancelar com assinatura funcionou com sucesso. Eu acho que com isso, deixa eu conferir aqui, a gente testou todos os nossos métodos, testou este update, este, este, este, enfim. Então a gente testou todo o comportamento da nossa entidade, então com isso a gente encerrou com sucesso a nossa entidade.

**[04:19]** Então é isso aí, e bora continuar.

---

← [Testar comportamentos da entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a19-testar-comportamentos-da-entidade-de-assinatura.md) · [Criar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a21-criar-o-agregado-de-subscription-transaction.md) →
