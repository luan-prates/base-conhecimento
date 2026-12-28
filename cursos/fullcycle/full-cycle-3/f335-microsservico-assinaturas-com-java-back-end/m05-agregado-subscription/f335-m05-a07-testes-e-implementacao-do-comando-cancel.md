---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Agregado Subscription"
aula: 7
titulo: "Testes e implementação do comando cancel"
duracao: "03:35"
status: transcrita
conteudo_id: 12890
video_id: "c29c730e-f5ad-4fcd-916a-81e961447b22"
temas: []
---

# Testes e implementação do comando cancel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Agregado Subscription](f335-m05-agregado-subscription.md)

← [Testes e implementação do comando renew](../m05-agregado-subscription/f335-m05-a06-testes-e-implementacao-do-comando-renew.md) · [Testes e implementação dos eventos de domínio](../m05-agregado-subscription/f335-m05-a08-testes-e-implementacao-dos-eventos-de-dominio.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, já fizemos os dois comandos, o renew e o incomplete. Agora a gente vai fazer o cancel, que é bem basicão. Então, eu vou copiar esse cara aqui, vou colocar aqui embaixo. Então, para o cancel, na verdade, a gente não precisa de plano aqui, a gente não precisa de nada disso. Ele vai ser o plano padrão, new plan id, 123, qualquer coisa.

**[00:46]** O expected status é canceled, isso não muda, isso não muda. O due date não muda, então se eu passar o due date aqui, ele vai continuar o mesmo. Last transaction id, last renew date, instanceutils.now. Ele também não deve mudar, ele estava no trailing, beleza. A diferença mesmo é que ele deve ir para o status de canceled, e o update.id é de mudar, só isso.

**[01:31]** E aqui tem um evento também de subscription canceled. E aí aqui é cancel subscription, e ele não passa nada, não passa nada. Então, vamos lá, duplicar esse cara aqui, colocar ele aqui, vou tirar os parâmetros e simplesmente não vai ter nada aqui. Beleza, vamos somar aqui o cancel subscription import, vamos criar um apply para ele.

**[02:16]** Então, cancel subscription, e é basicamente chamar o subscription set status com o cancel. Não, mentira, na verdade é chamar o this status, this cancel. Beleza, basicamente isso, show de bola. E aí a gente registrar o evento aqui, tudo emit subscription canceled event.

**[03:03]** Vamos dar o nosso teste novamente, o objetivo dele é não passar ainda por conta do evento apenas, então é isso onde ele falhou. E boa, fizemos aqui as implementações de status, de mudanças de status. A gente vai agora implementar basicamente os eventos, e é isso.

---

← [Testes e implementação do comando renew](../m05-agregado-subscription/f335-m05-a06-testes-e-implementacao-do-comando-renew.md) · [Testes e implementação dos eventos de domínio](../m05-agregado-subscription/f335-m05-a08-testes-e-implementacao-dos-eventos-de-dominio.md) →
