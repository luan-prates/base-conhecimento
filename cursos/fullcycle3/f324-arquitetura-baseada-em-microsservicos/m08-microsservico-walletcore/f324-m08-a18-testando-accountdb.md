---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 18
titulo: "Testando AccountDB"
duracao: "04:45"
status: transcrita
conteudo_id: 9804
video_id: "b72f2fdb-a1c6-4de1-a2ee-ab1fb01dca84"
temas: []
---

# Testando AccountDB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando AccountTestSuite](../m08-microsservico-walletcore/f324-m08-a17-criando-accounttestsuite.md) · [Implementando e testando Transactions](../m08-microsservico-walletcore/f324-m08-a19-implementando-e-testando-transactions.md) →

## Transcrição

**[00:00]** Bom pessoal, agora sim nós vamos para os finalmentes em relação ao account de BI. E o porquê que eu estou dizendo isso? Porque agora eu consigo, por exemplo, criar o meu test-save. Meu test-save, de forma geral, ele tem que ser o cara mais simples aqui. Por que que eu estou dizendo isso? Deixa eu colocar aqui. Porque eu vou criar uma nova account, um novo client, que é o client que eu setei aqui, e eu vou salvar uma new account DB, que é a nossa nova account DB que a gente criou, para salvar o nosso querido client aqui para mim.

**[00:52]** Então o que eu vou fazer? Eu vou dar um s.accountDB, vou passar a minha account com o meu client aqui dentro, e eu vou poder salvar esse cara. Vou clicar aqui, e já passou para mim. Agora eu vou fazer diferente, eu vou dar um test-findbyid. Esse teste vai dar um pouquinho mais de trabalho, mas ainda assim a gente consegue rodar. Vamos lá. Olha só, func, vamos ver, s.accountDB, test-switch, test-findbyid, aqui para a gente. Como é que esse cara vai funcionar?

**[01:37]** Primeiramente nós precisamos inserir um registro no banco de dados para garantir que nós vamos poder realmente fazer essa busca. Então o que eu vou fazer? Eu já tenho aqui para mim um insert into clients para nos ajudar. Então olha só que interessante, esse cara vai inserir um novo cliente para a gente. Ponto. Final. A gente não tem que se preocupar. Agora é o momento onde nós vamos fazer o quê? Nós vamos criar uma nova conta e salvar essa conta, e depois a gente vai fazer uma busca nessa conta para ver se ela existe.

**[02:23]** Então vamos lá, account, dois pontos iguais, entity new account, onde eu falo quem é o meu cliente, que é esse cara aqui, que a gente acabou de registrar, inclusive no banco de dados. Agora que nós fizemos isso, o que eu vou fazer? Eu vou tentar salvar esses dados no banco. Vou colocar aqui, saccount.save, e não pode vir nenhum erro aqui para mim. E agora eu vou fazer o findbyid. Então vamos lá, account db, legal, s.accountdb, findbyid, aqui para a gente, e eu vou colocar s.accountdb, erro, dois pontos, igual a esse cara aqui.

**[03:12]** O que isso vai acontecer? O que ele vai fazer, pessoal? A gente vai ter o resultado desse camarada. Então primeira coisa, não pode ter erro, e agora eu vou ter que garantir que o meu account que ele achou é igual ao meu account by ID. Então a gente vai ter que garantir que nós temos esses camaradas. Mas além disso, eu tenho que garantir que o client seja o mesmo. Então o que eu vou fazer aqui agora? Eu vou fazer um f.equal, e eu vou colocar assim, olha só que interessante, account.client.id, tem que ser igual o meu account db, client.id.

**[04:02]** Entende? Por isso que aqui nós tivemos que fazer essa relação e atribuir o nosso client, se não ia dar ruim aqui para a gente. Vamos ver se ainda vai estar funcionando esse meu carinha. Então aqui eu garanto que a conta que eu busquei está trazendo o meu cliente no formato certo, que é o mesmo cliente que eu acabei de persistir aqui em cima. Legal? Vamos ver se isso aqui funciona. Pum, passou. Maravilha meu povo! Então nós já fizemos agora o nosso client, o nosso account e por último falta a nossa parte de transaction. Então vamos nessa.

---

← [Criando AccountTestSuite](../m08-microsservico-walletcore/f324-m08-a17-criando-accounttestsuite.md) · [Implementando e testando Transactions](../m08-microsservico-walletcore/f324-m08-a19-implementando-e-testando-transactions.md) →
