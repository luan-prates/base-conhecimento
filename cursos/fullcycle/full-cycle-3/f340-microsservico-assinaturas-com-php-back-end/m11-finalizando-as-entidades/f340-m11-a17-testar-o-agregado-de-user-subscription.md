---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 17
titulo: "Testar o agregado de user subscription"
duracao: "07:53"
status: transcrita
conteudo_id: 13467
video_id: "674ffc6a-7756-47d8-98bf-363886c22447"
temas: []
---

# Testar o agregado de user subscription

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Criar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a16-criar-o-agregado-de-user-subscription.md) · [Testes usar hooks do pest e validar tipo das propriedades](../m11-finalizando-as-entidades/f340-m11-a18-testes-usar-hooks-do-pest-e-validar-tipo-das.md) →

## Transcrição

**[00:00]** Então agora o que a gente tem que fazer? Validar essa entidade, então vamos criar um teste para ela, nosso UnitTest então aqui dentro de testes, dentro de Unity, Core, a gente cria um novo módulo UserSubscriptions, MainEntities, vamos esquecer o sufixo test, bora lá, esse caso aqui eu não vou copiar de nenhum outro porque ele é bem específico, só deixar a nossa entidade aqui aberta Sub, be able to create UserSubscriptions, beleza, muito bom, vamos com o agregado, então o que a gente precisa para criar um novo UserSubscriptions?

**[00:56]** vamos fazer aqui, Subscriptions, New UserSubscriptions, então o primeiro que a gente tem que passar aqui é o User é um agregado, como agregado a gente cria aqui um User, não tem problema, como está testando a camada de domínio, que de certa forma está ligada em si, eu não preciso criar um Mock efetivamente, eu poderia criar um Mock mas esse seria um trabalho, talvez até necessário, criar um New User, e no User que eu passo o Name, eu passo o User aqui, beleza, o que mais que eu preciso aqui?

**[01:51]** o próximo que a gente precisa é o Plano, o Plano também é um agregado, ou seja, um outro agregado, eu preciso passar a Age eu preciso passar o Endereço, tem um agregado, tem outro agregado, que é o nosso objeto de valor vou completar aqui aí beleza, a gente criou nosso Adress, então tem que passar o Adress aqui vamos ver se faltou ainda alguma coisa, User, ainda tem que passar um CPF ainda, muita coisa CPF

**[03:41]** não sei se esse valor aqui é válido, se não for ele já vai chear, já vai dar um erro aqui aqui, vamos passar o nosso Type finalmente o nosso User está feito, veja que é bem complexo, a gente vai criando esses agregados, agora tem o Plano Plano é um pouco mais simples, New Plan temos o Name e a Description o Name e a Description opcional o Plano está criado, o próximo que eu tenho que passar aqui agora é o New DateTime, no DateTime eu posso passar uma data qualquer dia, mês e ano qual que é o próximo?

**[05:18]** Executive vou pegar essas propriedades que é mais fácil trabalhar com elas aqui, vamos passar o UserPlan o próximo que eu tenho que passar agora é o LastBilling, também é um DateTime Executive, eu posso passar um True e o Cancelado eu vou passar um Falso e pronto, com muito custo a gente criou esse carinha, nosso subscript, nossa assinatura assinatura para o usuário e por hora eu vou usar um Expect True, Subtrue só para ter algum tipo de exceção, eu enfio um Only aqui e vamos ver tem um erro aqui, o CPF ali tem válido, não tem problema, vamos gerar aqui, gerador podia até pegar de algum lugar que eu já gerei também CPF aqui, e a gente já tem um teste ali com o CPF será que é um CPF? tanto faz, só gera o CPF e o CMPJ só para o nosso objeto de valor não estourar, não é exception

**[07:02]** agora qual que é o próximo? o nosso endereço, o endereço ali está errado eu nunca disse exatamente qual foi o argumento, porque a gente validou todos de forma geral mas está errado em algum lugar a gente já criou o endereço, vamos pegar ele de lá porque ficou mais fácil o nosso address test, vou copiar aqui o nosso address, eu passo esse endereço aqui e agora eu sei que é um endereço válido vamos ver passou, então a gente conseguiu criar a nossa entidade, nosso agregado de UserSideScript é isso aí, e bora continuar

---

← [Criar o agregado de user subscription](../m11-finalizando-as-entidades/f340-m11-a16-criar-o-agregado-de-user-subscription.md) · [Testes usar hooks do pest e validar tipo das propriedades](../m11-finalizando-as-entidades/f340-m11-a18-testes-usar-hooks-do-pest-e-validar-tipo-das.md) →
