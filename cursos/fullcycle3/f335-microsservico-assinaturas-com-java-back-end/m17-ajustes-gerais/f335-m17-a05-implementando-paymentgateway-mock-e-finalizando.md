---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com Java (Back-end)"
modulo: "Ajustes Gerais"
aula: 5
titulo: "Implementando paymentgateway mock e finalizando teste de regressão"
duracao: "05:38"
status: transcrita
conteudo_id: 13439
video_id: "ff552987-4b9b-4086-aa82-e387cb0c169a"
temas: []
---

# Implementando paymentgateway mock e finalizando teste de regressão

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com Java (Back-end)](../f335-microsservico-assinaturas-com-java-back-end.md) › [Ajustes Gerais](f335-m17-ajustes-gerais.md)

← [Criando endpoint e caso de uso de atualizar billing address da account](../m17-ajustes-gerais/f335-m17-a04-criando-endpoint-e-caso-de-uso-de-atualizar.md) · [Configurando restclient do keycloak admin](../m18-identity-provider-gateway/f335-m18-a01-configurando-restclient-do-keycloak-admin.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Sejam todos muito bem-vindos a mais uma aula. E bom, na última aula eu falei que a gente ia criar um endpoint de cobrança, mas na verdade a gente já tinha criado e tinha me esquecido. A gente tem onde cobrar, onde cancelar e onde criar. Então, o server já está de pé, a gente já tinha acabado de gerar essa subscription aqui, e aí eu vou então chamar o charge dela, pra gente simular já uma cobrança. Não preciso, na verdade, ter o identificador dela. Vou tirar esse bidding address que a gente não precisa mais mandar. Agora a gente já tem ele pré-cadastrado. E eu vou falar que vai ser com o PIX, né? Deixa eu ver aqui o que a gente recebe. É payment token, credit card e o principal.

**[00:45]** Beleza, aqui é quem está logado. Então, quando ele vier aqui no charge, vou até colocar aqui o breakpoint dentro do nosso queridão. Pra gente ver, porque eu acho que como não está na data certa, ele talvez não vá cobrar. Então, caiu aqui. Caiu aqui o nosso input. Tem o account.id do usuário logado, beleza. Vai buscar subscription. Ele não vai fazer nada porque, de fato, a subscription bleedage está after. Então, ele não retorna nada. Inclusive, a gente tem uma pequena correção pra fazer aqui. Aqui, exato.

**[01:30]** Porque justamente pra essas subscriptions que ainda estão em trailing e não efetuou cobrança, a gente não tem transação aqui. Então, é basicamente igual a igual a nulo. Então, nulo, dois pontos, aquilo ali. E aí a mesma coisa eu vou fazer pra cá. Se for nulo, retorna nulo. Se não, pega ali. Beleza, vou até rolar o nosso server de novo, só pra gente ver que vai parar de dar esse null pointer. Então, retornou que o bleedage é só naquele mês. Então, vamos fazer o seguinte, eu vou lá na base e vou mudar a mão mesmo. Vou colocar o due date sendo maio, sendo ontem.

**[02:16]** Cadê? Ou hoje? Hoje. Então, agora o due date é hoje. E, opa, algum outro problema? IsSuccess. Ah, a gente não tem nenhum payment processor. A gente não fez a implementação desse client pra simular esse card. Então, a gente pode fazer o seguinte. Ah, vou fazer uma apariçãozinha. NotEnoughPayments Agora sim.

**[03:28]** Estamos com o nosso gateway implementado aqui, mocado. Então, chamei aqui. Opa, perdi a sessão. Chamei aqui e a gente está no minuto par. Estamos no minuto par, vamos ver. Opa, e deu sucesso, hein, e cobrança. Então, ele vai aplicar o comando sucesso aqui. E retornou o transaction ID e falou que o novo subscription due date é aquele data e ele está ativo, hein. Se a gente for lá no banco, a nossa subscription que estava como trailing, agora ela está como ativa. Show de bola. Vamos fazer um teste de novo? Ela está como active. Vou colocar aqui o due date novamente. É hoje.

**[04:14]** Só que agora a gente vai fazer uma cobrança no minuto ímpar para simular uma falha. Vamos fazer uma cobrança agora. E ele já deu falha. NotEnoughFund, porque está com minuto ímpar. Está dentro do período de tolerância. Então, está dentro do período de tolerância. Retornou a falha aqui. E ele foi para incomplete. Agora, se a gente voltar dois dias aqui, que eu acho que já não está mais dentro do período de tolerância, e tentar cobrar de novo, deu falha, hasTolerableDays, ainda está como tolerância. Então, espera aí. Vamos mudar de novo. Ah não, eu não submeti.

**[05:00]** Espera aí. Yes. Não, tinha submetido sim. Então, agora sim. Voltei mais dias. Vou cobrar de novo. E agora já não está mais em tolerância. Então, ele cancelou a nossa subscrição. E foi para cancelada. Show de bola, hein? Teste de regressão manual feito com sucesso. Estamos prontos para continuar. Nosso sistema já está todo funcional. Agora a gente vai fazer só a última ponta do listener dos eventos, para fazer outras coisas. Mas é isso aí. Espero que vocês tenham gostado. Forte abraço.

---

← [Criando endpoint e caso de uso de atualizar billing address da account](../m17-ajustes-gerais/f335-m17-a04-criando-endpoint-e-caso-de-uso-de-atualizar.md) · [Configurando restclient do keycloak admin](../m18-identity-provider-gateway/f335-m18-a01-configurando-restclient-do-keycloak-admin.md) →
