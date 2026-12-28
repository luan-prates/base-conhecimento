---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 14
titulo: "Validar a entidade plan cost"
duracao: "01:44"
status: transcrita
conteudo_id: 13464
video_id: "8ecbdcb7-fa56-4fc5-bd72-8768268fe9cf"
temas: []
---

# Validar a entidade plan cost

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Modelar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a13-modelar-a-entidade-plan-cost.md) · [Testar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a15-testar-a-entidade-plan-cost.md) →

## Transcrição

**[00:00]** Então, antes de continuar aqui, o que a gente pode fazer? Eu posso ir lá naquele nosso Domain Validator e criar uma validação específica lá para validar a moeda também, poderia centralizar lá, ou se for algo muito restrito daqui, eu posso validar aqui, porque basicamente o que é que eu tenho que validar? O próprio Enum não precisa validar que a própria linguagem se valida, eu estaria testando a própria interpretação do próprio PHP em si, não faz sentido, isso já foi muito bem testado pela própria comunidade, então o que que a gente faz? Eu vou ter que validar apenas o nosso Price, então com o nosso Validate, eu tenho essa expressão regular, espero que isso esteja certo, posso fazer um Expression, faço este valor, beleza, e aqui eu faço um PregMatch, ok, faço a nossa expressão, verifico se o preço, então se o preço não estiver válido, aqui eu não vou instalar esse Domain Exception, a gente tem um Invalid, eu só vou abrir aqui o nosso Domain Validator, ele estoura esse Anti-Validation Exception, então aqui eu estouro o Anti-Validation Exception e passando aqui, por exemplo, Invalid Price, vou importar este cara, beleza, então se o nosso preço estiver inválido, ele vai simplesmente estourar ele, vou rodar aqui de novo, só para passar um pinch, verificar se está tudo certo, corrigiu ali, e agora a gente pode efetivamente testar isso, testar justamente para validar, se o valor está

**[01:40]** ok ou não, é isso aí, e bora continuar.

---

← [Modelar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a13-modelar-a-entidade-plan-cost.md) · [Testar a entidade plan cost](../m11-finalizando-as-entidades/f340-m11-a15-testar-a-entidade-plan-cost.md) →
