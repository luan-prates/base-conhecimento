---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 8
titulo: "Criando CreateAccountUseCase"
duracao: "06:05"
status: transcrita
conteudo_id: 9647
video_id: "b0818c01-967f-4cc2-b77b-514a356ae37b"
temas: []
---

# Criando CreateAccountUseCase

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Testando caso de uso](../m08-microsservico-walletcore/f324-m08-a07-testando-caso-de-uso.md) · [Criando testes do CreateAccountUseCase pt1](../m08-microsservico-walletcore/f324-m08-a09-criando-testes-do-createaccountusecase-pt1.md) →

## Transcrição

**[00:00]** Bom pessoal, no nosso vídeo anterior, a gente criou o nosso client, né, com o nosso caso de uso. Agora a gente vai fazer a mesma coisa aqui e a gente precisa criar o que? A nossa account, tá? Então isso aí é um ponto importante aqui pra gente, tá? E como toda account, como a gente fez que nem no caso de uso anterior, a gente precisa de uma gateway de account aqui também, tá? O que vai ter na nossa account? Eu vou ter um type account gateway, que vai ser uma interface, onde eu vou poder salvar uma account aqui pra gente, tá? A gente vai poder salvar esse camarada, só não tô entendendo por que ele não, aqui é entity.account, não sei porque ele não tá importando, ae, agora sim, e eu vou dar um findById aqui pra gente, onde eu passo o ID da account e eu recebo a account aqui pra gente.

**[01:07]** A gente vai precisar disso invariavelmente por causa da nossa transação, inclusive, tá? Então eu já tô botando esse cara aqui pra gente, legal? Bom, sabendo disso, o que a gente vai fazer? Aqui no meu use case, eu vou criar aqui um createAccount aqui pra gente e eu vou criar um createAccount.go aqui, igualzinho que a gente fez nos anteriores, legal? Agora, o que a gente vai fazer nesse cara no final das contas? Igualzinho o outro caso, pra eu criar uma account, eu tenho que saber qual é o cliente que eu tenho, então eu preciso de um objeto de entrada, né? Um createAccount input.id, onde eu preciso de um client ID, tá?

**[01:55]** Lembrando que, como um DTO ele é um objeto burro, né, então ele só tem um ID, porque ele não tem conhecimento da minha camada interna, do meu, da minha entidade de cliente, né? Então ele só tem um ID mesmo. E quando eu retornar, né, quando eu criar minha account, eu só quero retornar no final das contas o ID da account, vamos dizer assim, como output, legal? E agora a gente tem que criar o objeto do nosso caso de uso, então vamos lá. Type createAccount use case, é uma struct, da outra vez a gente vacilou, né? Eu vacilei. E agora aqui eu preciso de um account gateway, e eu preciso daqui também de um client gateway.

**[02:46]** Aqui também, tá? Que é gateway.clientGateway, e esse aqui é gateway.accountGateway. Wesley, por que eu preciso de dois aqui? Porque pra eu criar uma conta, eu tenho que buscar os dados do meu client pra eu criar minha conta, lembra? Então eu vou ter que fazer uma consulta no meu client, show? Então agora o que eu vou fazer? Eu vou simplesmente dar um func new createAccount use case, onde eu vou passar o meu gateway aqui, né? Ou seja, o account e o client, account e client aqui pra mim, show? E agora chegou o momento do nosso execute, tá? O nosso execute, no final das contas, ele é um pouco diferente do outro, no outro a gente só deu um save, esse a gente vai ter que fazer uma consulta pra depois dar um save.

**[03:37]** Então vamos lá, eu vou dar um func execute, eu vou tirar tudo daqui porque eu não sei como é que ele tá colocando, eu só tô aproveitando a assinatura do nosso método, e eu vou colocar assim ó, clientError, dois pontos igual, o nosso useCase, eu gosto de chamar isso aqui de useCase, useCase.clientGateway.findById, legal? Por que que eu tô colocando aqui um client gateway findById, findById não, get? Porque eu quero consultar e pegar o client pra mim, porque quando eu pegar o client pra mim, aí sim eu posso criar a minha account. Se eu não encontrar meu client, eu já vou retornar um erro aqui, legal?

**[04:23]** Vou retornar o meu DTO de output vazio e o meu error. Agora se eu encontrar meu client, o que que eu vou fazer agora? Eu vou criar uma conta, account igual a new account, onde eu passo o meu client, ok? E agora, o que que eu vou fazer? Agora que eu já tenho a minha account, eu quero salvar essa account no banco de dados. Como é que eu vou salvar essa minha account no banco de dados? Eu vou fazer o seguinte, eu vou dar um error, dois pontos igual, o C, account gateway.save aqui pra mim. Por que que esse save não tá dando ruim?

**[05:12]** Porque o meu save, eu tô retornando um error, deixa eu ver, error, já tinha aqui, show. Então o account, eu vou dar um error, e se não tiver erro, tô feliz, se tiver tudo certo, eu vou retornar só o account ID aqui pra gente, e o erro em branco, legal? Então perceba, agora aqui eu tenho uma consulta, com o resultado dessa consulta, eu crio uma conta, passando o client por parâmetro, aí eu salvo, aí eu retorno. Então já dá pra você perceber que quando a gente for criar o nosso teste, o nosso mock, vão ter que ser dois mocks, né? A gente vai ter que ter um mock de get, e a gente vai escolher no get, retornar um client.

**[06:00]** Então essa que vai ser a pegada aí, e a gente vê isso no nosso próximo vídeo. Vamos nessa.

---

← [Testando caso de uso](../m08-microsservico-walletcore/f324-m08-a07-testando-caso-de-uso.md) · [Criando testes do CreateAccountUseCase pt1](../m08-microsservico-walletcore/f324-m08-a09-criando-testes-do-createaccountusecase-pt1.md) →
