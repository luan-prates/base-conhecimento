---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 2
titulo: "Ajustando o saldo"
duracao: "03:26"
status: transcrita
conteudo_id: 10617
video_id: "791351b9-530f-48e3-9dc1-a5e504232f6c"
temas: []
---

# Ajustando o saldo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Entendendo problema](../m05-unity-of-work/f325-m05-a01-entendendo-problema.md) · [Adicionando UnityOfWork na transação](../m05-unity-of-work/f325-m05-a03-adicionando-unityofwork-na-transacao.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente entendeu que a gente precisa fazer a alteração do balance aqui, ou seja, do saldo das duas contas que a gente acaba trabalhando. E para a gente fazer isso, se você perceber, não é algo nada de forma geral de outro mundo. Eu posso chegar aqui e fazer alguma coisa do tipo error é igual a account repository, por exemplo, posso chamar esse cara aqui. Como que a gente está chamando? A gente está chamando de account gateway, como que a gente está chamando esse cara aqui? Transaction gateway e account gateway aqui pra mim. Então vou colocar aqui, account gateway, legal? Update balance do cara aqui pra mim, e agora eu passo aqui pra mim o account from, legal? Verifico se tem erro, e beleza. E vou fazer a mesma coisa do account to. E agora, fala assim, Wesley agora está fazendo mais sentido, né? Porque eu faço alteração dos saldos e faço a criação desse dado no meu banco de dados.

**[01:14]** Porém, contudo, todavia, entretanto, nós teremos um mega problema aqui, tá? E esse problema muita gente, muitos devs, acabam deixando passar. Qual que é esse problema? O problema é o seguinte, apesar de a gente conseguir fazer essas mudanças no balance, aqui dentro eu estou realizando três transações, se você perceber. Duas mudanças de balance, mais a minha criação da minha transação. O que que acontece se der algum problema no meio dessa transação? Então a gente tem que começar aqui a trabalhar de forma, no modo transação, para nos ajudar com esse tipo de problema. O grande problema aqui é que, como a gente está trabalhando em repositórios, ou seja, a gente tem um acesso a dados externos através de classes diferentes, a gente tem um problemão. Como que eu vou trabalhar em modo transação com repositórios, inclusive, diferentes? E é por conta disso que a gente vai ter que começar a entender um outro padrão, que ele é bem simples de entender, principalmente a galera do .NET usa ele pra caramba, que é chamado de Unit of Work. O que a Unit of Work faz? Primeiro, você registra todas as transações que você quer executar e depois que tudo está registrado, o que você vai fazer? Você executa. Se tiver algum problema, você dá um rollback em todas as transações e a gente não vai ter problema com isso.

**[02:58]** Então, daqui pra frente, o que a gente vai fazer? A gente vai pegar uma implementação pronta, né? Obviamente, a gente não vai fazer do zero, porque a gente quer utilizar a Unit of Work. Então, eu vou trazer uma implementação aqui pra gente de Unit of Work e aí, com essa opção, o que a gente vai fazer? A gente vai fazer isso, vamos dizer assim, do jeito certo para evitar esse tipo de problema aqui. Beleza? Então, vamos que vamos!

---

← [Entendendo problema](../m05-unity-of-work/f325-m05-a01-entendendo-problema.md) · [Adicionando UnityOfWork na transação](../m05-unity-of-work/f325-m05-a03-adicionando-unityofwork-na-transacao.md) →
