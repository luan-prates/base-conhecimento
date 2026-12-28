---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 16
titulo: "Criando AccountDB"
duracao: "07:06"
status: transcrita
conteudo_id: 9802
video_id: "20763388-3b5d-4502-b84c-0b809ca54591"
temas: []
---

# Criando AccountDB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Testando ClientDB](../m08-microsservico-walletcore/f324-m08-a15-testando-clientdb.md) · [Criando AccountTestSuite](../m08-microsservico-walletcore/f324-m08-a17-criando-accounttestsuite.md) →

## Transcrição

**[00:00]** Bom, meu povo, agora que a gente já tem client, né, e o client está testado, eu vou criar aqui pra gente o nosso account DB, account.go, e aqui o que que eu vou fazer? Eu vou fazer o seguinte, eu vou colocar type account DB, que é uma struct, essa struct aqui ela vai receber o nosso banco de dados, que é um SQL, aqui pra gente, a interface do SQL. E agora, a gente vai criar o nosso construtor. O que que nós temos aqui no nosso gateway de account? Save e find by ID.

**[00:45]** Então vamos começar aqui com o find by ID mesmo. Vamos lá. Eu vou criar um account DB, onde eu vou ter a assinatura find by ID. Poderia ter uma padronização, né Wesley? Você criou um GET no outro e esse é um find by ID. Poderia ter melhorado isso, sim, poderia mesmo, concordo com vocês, galera. E agora eu coloco o account e o error aqui pra mim, e esse account é o entity.account, entity.account aqui pra gente. Bom, como é que eu faço a busca aqui pra mim? O que nós temos que pensar, galera, é que o nosso, nossa account, ela tem um cliente, que está relacionado com essa nossa account.

**[01:42]** Então a gente vai ter que trazer mais informações de uma vez. Então vamos fazer o seguinte, olha só que interessante. Eu vou criar aqui o var account, que é um entity.account, e eu vou criar um var client, que é o nosso entity.client. Então eu vou fazer que o nosso account, account.client, seja esse client que a gente está trabalhando aqui. Só estou fazendo uma grudança aqui pra gente, né, estou criando esse relacionamento entre essas nossas duas structs. E agora eu vou fazer um inner join aqui pra gente, pra conseguir trazer todas essas informações.

**[02:29]** Então eu vou colocar stmt, vírgula error, dois pontos igual, e agora aqui eu vou colocar a.db.prepare, e agora vem a brincadeira, né, select a.id, vírgula a.client, underline id, vírgula a.balance, a.createdAt aqui pra gente também, né. a.createdAt, vírgula c.id, vírgula c.name, vírgula c.email, vírgula c.createdAt aqui pra mim.

**[03:14]** E agora eu vou fazer aqui, né, from accounts, accounts a, inner join client c, on a.client underline id, é igual a c.id, legal? E agora eu vou ter o bendito do where, né, where a.id é igual a interrogação, legal? Ficou grandão isso aqui, mas eu precisava ter todos os dados da conta e os dados do client também aqui pra mim. Então eu fiz essa junção aqui pra mim, tô feliz e contente, se eu não tiver erro nesse statement eu tô feliz, e agora eu vou dar um defer, stmt close, e agora eu vou querer trazer uma linha, então vamos lá, row, stmt, query row, e agora eu vou ter que fazer aquele nosso scan, legal?

**[04:20]** Então o scan vai ser o seguinte, aqui vai ficar muito difícil pra visualizar porque é muito dado, então eu vou fazer o seguinte, error é igual a row.scan, e agora eu vou pular aqui pra baixo, então vou ter o account id, o client id, o balance, o created at, aí eu vou ter o client id, vou ter o created at, aí agora eu vou ter o client.id, aí eu vou ter o client.name, o client.email, o client.created at aqui pra gente.

**[05:06]** É isso que nós precisamos desse camarada, se tiver algum erro ele vai retornar aqui pra gente, se não vai retornar a account aqui pra nós. Então o que significa nesse momento galera? Significa que quando eu buscar por a minha account, eu também vou ter os dados do dono dessa minha account lá no nosso campo de client, legal? Então essa que foi a nossa ideia aqui nesse momento. Show meu povo, show meu povo, então acabamos de fazer o nosso find aqui, e agora o nosso save, vamos criar o nosso save, o save a gente tem que tomar cuidado tá? Porque o save é pra alterar algum dado, se o dado não existir, a gente tem que tomar esse cuidado também, então vamos fazer o seguinte, olha só, eu vou save account, ele vai receber os dados da account, e agora eu vou colocar stmt, error, a.db.prepare, e agora eu vou dar um insert aqui pra gente, legal?

**[06:19]** Vamos ver se esse cara vai acertar o copilot aqui galera, vamos lá, ele vai dar um insert do cara nas nossas accounts. Se não der nenhum erro, beleza, fecha o stmt, e executa passando os dados, id, client id, o balance e o created at, então beleza, estamos felizes e contentes, criamos aqui o nosso novo camarada aqui pra gente conseguir salvar esses dados, maravilha? Então pessoal, em tese terminamos essa parte do client, do account db, mas nós temos que criar pelo menos uma basezinha de teste só pra garantir que não vai dar ruim, beleza? Então vamos fazer isso em seguida.

---

← [Testando ClientDB](../m08-microsservico-walletcore/f324-m08-a15-testando-clientdb.md) · [Criando AccountTestSuite](../m08-microsservico-walletcore/f324-m08-a17-criando-accounttestsuite.md) →
