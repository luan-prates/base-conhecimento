---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Unity of Work"
aula: 1
titulo: "Entendendo problema"
duracao: "04:49"
status: transcrita
conteudo_id: 10616
video_id: "ba10ab44-a2c8-4eb4-8c76-0fb2aea45c82"
temas: []
---

# Entendendo problema

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Unity of Work](f325-m05-unity-of-work.md)

← [Criando transação](../m04-ajustando-arquitetura/f325-m04-a11-criando-transacao.md) · [Ajustando o saldo](../m05-unity-of-work/f325-m05-a02-ajustando-o-saldo.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que a gente tem essa parte da transação funcionando, falta um detalhe muito simples. Na realidade é um dos principais detalhes aqui que a gente está fazendo, que no final das contas é o seguinte, aqui eu realmente realizo a transação, porém, o que acontece? Eu não estou subtraindo o saldo de alguém e adicionando algo nesse saldo aqui pra gente. Então nós temos que fazer esses ajustes aqui, isso envolve mudanças em regra de negócio, mas também uma espécie de uma atomicidade na hora que a gente vai executar toda essa transação. Por quê? Porque aqui ele está apenas realizando uma transação no banco de dados. E quando nós tivermos mais transações. Então vamos começar aos poucos aqui pra gente começar a trabalhar. Olha só que interessante, se eu for aqui na minha gateway e a gente chegar aqui nessa minha gateway, eu tenho a parte de transaction, eu tenho uma criação de uma nova transaction. E está tudo ok com isso, legal? Se a gente for na parte de account, legal? A gente pode salvar uma account, a gente pode buscar uma account aqui, porém, o que nós precisamos adicionar aqui nesse momento também é conseguir alterar o saldo dessa conta aqui pra gente, legal? Então o que nós podemos fazer aqui nesse caso? Eu vou trabalhar de uma forma bem tranquila, a gente vai fazer simplesmente a mudança

**[01:43]** de saldo. E essa mudança de saldo, obviamente, ela vai estar atrelada a essa nossa transação. Então olha só o que eu vou fazer para facilitar nossa vida, eu vou criar um método aqui chamado update balance, e esse update balance ele vai receber uma account, e com essa account a gente vai fazer essa nossa mudança, legal? Então olha só que interessante agora aqui o que a gente vai realizar. Se a gente for aqui no nosso, nessa parte de database, e a gente for aqui em account, nessa parte aqui de account, no final das contas, nós vamos simplesmente fazer essas mudanças que a gente está precisando fazer, tá? Então eu tenho o find by ID e eu tenho o meu método save. Esse save aqui no final das contas, o que ele está fazendo? Ele simplesmente está salvando o dado atual da conta, criando então um novo registro. O que a gente quer aqui é um pouco diferente, eu quero alterar o saldo do cara, legal? Então como que eu vou fazer isso aqui? Eu simplesmente vou adicionar um novo método aqui, tá? Eu vou colocar assim, funk a account DB, e eu vou colocar update balance, onde eu vou receber uma account, entity.account, e um erro. Não vou olhar para o copilot aqui, que ele está querendo me ajudar, mas eu quero pensar em outro ponto agora aqui

**[03:24]** para mim. Como que eu vou fazer a alteração desse balance? Basicamente eu vou executar uma alteração nesse banco de dados. Então eu vou fazer o seguinte, stmt, vírgula erro, dois pontos igual, deixa eu dar um, vamos ver se o copilot ele consegue me ajudar aqui. Eu tenho um prepare, onde eu dou um update, accounts, set balance, e onde o account id é igual ao account id, que é o id da nossa account. Se der algum problema, beleza, e agora eu dou um executar com o account balance e com o id da nossa conta aqui. Isso aqui pra gente é importante, porque a gente tem que efetuar essa mudança aqui pra gente, concordam comigo?

**[04:14]** Então, uma vez que a gente já tem esse cara, se nós formos aqui na parte de transação, nós temos que simplesmente fazer a mudança desse cara aqui no meio da minha transação, ou seja, eu realizo a transação e depois mudo o balance das minhas accounts aqui pra mim, legal? Porém, nós vamos começar a entrar num problema, um problema de consistência de dados, e isso a gente vai ver no nosso próximo vídeo. Vamos nessa!

---

← [Criando transação](../m04-ajustando-arquitetura/f325-m04-a11-criando-transacao.md) · [Ajustando o saldo](../m05-unity-of-work/f325-m05-a02-ajustando-o-saldo.md) →
