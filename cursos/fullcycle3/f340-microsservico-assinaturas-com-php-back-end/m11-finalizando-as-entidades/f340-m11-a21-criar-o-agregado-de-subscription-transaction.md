---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 21
titulo: "Criar o agregado de subscription transaction"
duracao: "05:23"
status: parcial
conteudo_id: 13471
video_id: "cdda1096-5d45-41b4-8661-fdaa4876ced8"
temas: []
---

# Criar o agregado de subscription transaction

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Testar comportamentos de atualizar a entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a20-testar-comportamentos-de-atualizar-a-entidade-de.md) · [Testar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a22-testar-o-agregado-de-subscription-transaction.md) →

## Transcrição

> A legenda da plataforma termina em 04:11 de 05:23. O restante está pendente.

**[00:00]** então agora nós vamos criar o nosso último entidade que é justamente essa de cyberscription transaction, que vai registrar justamente a transação de cada assinatura então vamos criar esse carinha, ela é mais simples do que a última que a gente fez mas veja que ela é bem semelhante porque ela tem um agregado de user o preço do plano, tá aqui, então vamos criar aqui, veja que tem alguns agregados não tão complexo quanto o último, mas tem seus agregados em si vamos ver aqui no client source, eu vou criar um novo módulo só pra isso, poderia criar essas entidades tudo dentro de user? Poderia, poderia porque são relacionadas, é um agregado todo relacionado, não seria o problema esse user subscription transaction, entidades, eu estou chamando de entidades, mas poderia chamar de aggregates beleza, então vou pegar aqui, como base, esse último que a gente fez que é esse cara aqui, este daqui, user subscription ctrl c, ctrl v aqui, vamos lá, vamos ver se aqui é o, vou pegar aqui a mão pra gente ir fazendo certinho conforme manda a documentação o namespace aqui, é este beleza, então o que que a gente tem de recurso aqui, então vamos ter o user

**[01:45]** certo, então nós temos o user, vamos ter o PlainCost, vou chamar essa propriedade plano o que que é o PlainCost, eu removo esse plano daqui beleza, o que mais que a gente tem, status de pagamento, que é do tipo dateTime dateTime, datePayment, e a gente tem o Amount esse é do tipo float, floatAmount ela tem um ID, coisa que toda entidade tem que ter, beleza, então o usuário, qual foi o preço já tem o nosso preço aqui, a partir do nosso PlainCost, já está implementado e é isso, então o que que eu posso atualizar nesse cara aqui, eu posso atualizar a data de pagamento eu vou ter apenas isso, updateDatePayment, porque eu não vou atualizar o preço do plano não faz tanto sentido, se você achar que faz sentido, toca o terror eu vou receber aqui um dateTime pronto, o restante que eu posso remover eu removo todos esses outros aqui, e é isso

**[03:30]** poderia atualizar o Amount também? Posso, então eu vou criar aqui um pro Amount updateAmount, talvez você tenha cadastrado o valor errado, então Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Amount, Am

---

← [Testar comportamentos de atualizar a entidade de assinatura do usuário](../m11-finalizando-as-entidades/f340-m11-a20-testar-comportamentos-de-atualizar-a-entidade-de.md) · [Testar o agregado de subscription transaction](../m11-finalizando-as-entidades/f340-m11-a22-testar-o-agregado-de-subscription-transaction.md) →
