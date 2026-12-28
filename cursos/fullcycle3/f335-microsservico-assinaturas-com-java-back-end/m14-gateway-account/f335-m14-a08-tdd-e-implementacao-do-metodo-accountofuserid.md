---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Gateway account"
aula: 8
titulo: "TDD e implementação do método accountOfUserId"
duracao: "02:50"
status: transcrita
conteudo_id: 13249
video_id: "664421d8-e260-4ffa-bfeb-42936ebcee42"
temas: []
---

# TDD e implementação do método accountOfUserId

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Gateway account](f335-m14-gateway-account.md)

← [Aplicando o conceito de interface adapters para inversão de controle nos repositories](../m14-gateway-account/f335-m14-a07-aplicando-o-conceito-de-interface-adapters-para.md) · [TDD e implementação do método planOfId](../m15-gateway-plan/f335-m15-a01-tdd-e-implementacao-do-metodo-planofid.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, para finalizar o repositório de account, a gente precisa fazer o account of id aqui, né, faltou ele, a gente não trabalhou nele ainda, então, bora lá, vamos lá para o nosso repository, account.jdbc.repository. Aqui a gente pode implementar usando esse mesmo cara aqui, o seed do John Doe. Given John Doe persistent when queries by user are used successfully, should return account.

**[00:52]** Então, a gente tem um cara persistido no banco, a gente tem todas essas informações, a diferença é que o seed account de John Doe é que a gente vai ter que buscar por esse cara aqui, né, é isso, ou seja, dis.accountofexpecteduserid.get E aí, na verdade o dem é isso aqui, e a gente não tem esse aqui, e o expected version é 1.

**[01:39]** Show de bola, então, a gente não implementou ainda, não vou nem executar ainda, vamos lá, aqui, vou até copiar esse de cima, vai ser muito igual, accountofuserid, a diferença é que a gente vai utilizar idp.userid, userid aqui, userid, userid.value, e é isso. Então aqui, por exemplo, agora se a gente executar o nosso teste, ele deve passar, ah não, não vai passar porque a gente mudou ali, na verdade tem que ser esses assertions aqui.

**[02:26]** Assertions, não tem endereço? Tem, tem endereço sim, deixa eu ver, ah, é esses assertions aqui que a gente deve pegar. Aí, agora sim. Show de bola.

---

← [Aplicando o conceito de interface adapters para inversão de controle nos repositories](../m14-gateway-account/f335-m14-a07-aplicando-o-conceito-de-interface-adapters-para.md) · [TDD e implementação do método planOfId](../m15-gateway-plan/f335-m15-a01-tdd-e-implementacao-do-metodo-planofid.md) →
