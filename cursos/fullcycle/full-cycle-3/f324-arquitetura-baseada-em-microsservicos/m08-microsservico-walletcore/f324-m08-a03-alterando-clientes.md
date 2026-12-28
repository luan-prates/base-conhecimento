---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 3
titulo: "Alterando clientes"
duracao: "03:35"
status: transcrita
conteudo_id: 9642
video_id: "d03bb453-afa1-4e00-853e-37625a705ac5"
temas: []
---

# Alterando clientes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando entidade Client](../m08-microsservico-walletcore/f324-m08-a02-criando-entidade-client.md) · [Criando Accounts](../m08-microsservico-walletcore/f324-m08-a04-criando-accounts.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente criou uma entidade client, onde a gente consegue criar um novo cliente. O que eu vou fazer aqui, eu vou criar um método também de update pra gente, só pra gente poder alterar os dados aqui do nosso cliente. Como que eu crio um update aqui? Vamos até botar o testizão aqui, porque eu acho que acaba fica até um pouco mais simples de a gente conseguir testar. Como que a gente pode fazer esse tipo de teste? Fazer o seguinte, eu vou clicar aqui, Functest Update Client, onde eu vou receber um teste aqui pra mim, e agora o que eu vou fazer? Para facilitar minha vida, eu vou criar aqui o meu novo cliente, aqui pra mim, vou até ignorar o erro, porque eu sei que ele está sendo testado aqui em cima, e agora eu vou rodar assim, Error, dois pontos igual, Client.Update, e eu vou mudar aqui, JondoUpdated, J arroba G ponto com, agora aqui, mudei aqui pra gente também o nosso e-mail, legal? E agora eu quero dizer que o erro tem que ser em branco, que o valor do meu cliente tem que ser esse cara agora aqui, e o e-mail que esse cara tem que ter agora aqui, é esse cara aqui, que é o e-mail esperado, e não mais aquele e-mail inicial. Então pra isso eu tenho que criar o que? Esse meu método chamado Update, legal? E então o que eu vou fazer? Eu vou chegar aqui, vou criar uma função, um método chamado

**[01:44]** Updated, o Copilot me ajudou, então eu dei um name, um e-mail, e ele retorna um erro, caso tenha um erro. Então eu coloquei C ponto name igual a name, C ponto e-mail igual a e-mail, mudei o Updated, e verifiquei se ele está válido ainda. Então com isso aqui, eu tenho que passar o meu teste. Eu tenho a situação aqui no teste também, caso eu passe argumentos inválidos. Então, Update class with invalid args. Então eu crio um client sem nome, por exemplo, aqui também, legal? Não, eu crio um client, aí eu vou fazer um update com valor sem nome, por exemplo. Então agora eu vou ter um erro realmente, então vou ter aqui, erro, e a mensagem do erro que eu vou ter é que o name is required, legal?

**[02:41]** E eu vou ter aqui que o nosso client, opa, que o nosso client ele é vazio, porque não pode ter vindo nada aqui, acerte, new, o nosso client, não pode ter vindo nada, vou dar um enter, opa, deu ruim aqui, por que que ele deu ruim? Ah, na realidade o meu client não é new, eu tenho só o erro que ele não conseguiu fazer o update, beleza? Então galera, a gente tem essas alterações, está tudo bonitinho aqui em relação a nossa aplicação. No próximo vídeo a gente vai iniciar o nosso processo com as nossas accounts, para criar uma conta, para um cliente ele pode ter várias contas para a gente fazer as transferências e tudo mais, beleza? Então vamos nessa!

---

← [Criando entidade Client](../m08-microsservico-walletcore/f324-m08-a02-criando-entidade-client.md) · [Criando Accounts](../m08-microsservico-walletcore/f324-m08-a04-criando-accounts.md) →
