---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 15
titulo: "Testando ClientDB"
duracao: "03:55"
status: transcrita
conteudo_id: 9801
video_id: "54e6bb6e-3a6c-41fa-86c0-14de72a89cfb"
temas: []
---

# Testando ClientDB

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Preparando suite de testes](../m08-microsservico-walletcore/f324-m08-a14-preparando-suite-de-testes.md) · [Criando AccountDB](../m08-microsservico-walletcore/f324-m08-a16-criando-accountdb.md) →

## Transcrição

**[00:00]** Bom meu povo, agora que a gente já configurou a nossa test switch, agora a coisa vai ficar fácil. A primeira coisa que a gente precisa fazer é fazer o nosso teste para salvar o registro. Como que a gente vai fazer? Eu vou colocar o seguinte, o Copilot está querendo fazer o nosso test get. Vamos dar essa moral para o Copilot hoje, vamos? Então vamos lá galera. Seguinte, primeira coisa que nós vamos fazer para o nosso test get, a gente precisa fazer. Primeira coisa que eu preciso fazer é criar um novo client, legal? Então eu vou fazer o seguinte, um client, vírgula, error que eu não vou colocar aqui, é igual a entity.newclient, aqui para mim, onde eu vou ter o nome dele, John, e o segundo nome que é o email, que é .com, legal?

**[01:03]** Então aqui a gente já tem o nosso client, legal? Agora que nós temos o nosso client, o que eu quero fazer? Eu quero dar um s.clientdb.saveclient aqui para mim, e a minha ideia é que realmente esse cara possa ter sido salvo no banco de dados, legal? Agora já que em tese esse cara foi salvo no banco de dados, eu tenho que poder, por exemplo, selecionar, pegar esse cara aqui para mim. Então o que eu vou fazer? Eu vou fazer o seguinte, eu vou dar um clientdb.error, vou pegar esse cara onde o clientd é esse cara aqui, o error aqui não pode ter sido em branco, e agora o clientid tem que ser igual ao clientid, o clientname igual ao clientname, todos os dados tem que bater, legal?

**[02:02]** Aqui não precisa, vamos ver, eu vou clicar em rodar aqui. Ixi, não funcionou galera, não funcionou. Eu pensei que, ah, tá faltando o driver do SQLite Tree, e isso a gente precisa colocar aqui, senão ele nunca vai funcionar, vamos importar esse driver aqui galera, aqui, show de bola, vou ter que sair, go mod tidy aqui pra gente, e agora ele vai baixar esse drive, e vamos ver se agora vai, vamos lá, passou o nosso teste, show de bola, então a gente conseguiu rodar esse teste. Agora vamos fazer também o nosso test save, a gente já sabe que esse cara tá salvando, porque a gente salvou com ele aqui, mas eu vou deixar ele separado, na realidade eu tinha que ter feito ele primeiro, então vamos colocar aqui o nosso test save, aqui o nosso camarada, onde eu vou colocar j arroba j ponto com, vou finalizar, e agora o que que eu vou fazer?

**[03:13]** Eu vou mandar esse cara salvar, não pode retornar erro agora aqui pra mim, vou rodar, passou aqui pra mim, então nós finalizamos, obviamente dava pra gente estressar muito mais esse teste, ver quando dá erro, eu não passo nome, e todos esses tipos de coisa, mas o meu objetivo aqui é apenas pra gente ter o básico de teste rodando, porque se a gente for testar cada detalhezinho, a gente não termina nunca esse nosso módulo, concorda? Então galera, finalizamos essa parada, agora no próximo vídeo a gente vai pro outro ponto, a gente tem que criar accounts, então vamos nessa aí.

---

← [Preparando suite de testes](../m08-microsservico-walletcore/f324-m08-a14-preparando-suite-de-testes.md) · [Criando AccountDB](../m08-microsservico-walletcore/f324-m08-a16-criando-accountdb.md) →
