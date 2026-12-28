---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Microsserviço WalletCore"
aula: 17
titulo: "Criando AccountTestSuite"
duracao: "03:53"
status: transcrita
conteudo_id: 9803
video_id: "8b9c65d1-3e30-4cf8-8eba-9ff5298009a9"
temas: []
---

# Criando AccountTestSuite

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Microsserviço WalletCore](f324-m08-microsservico-walletcore.md)

← [Criando AccountDB](../m08-microsservico-walletcore/f324-m08-a16-criando-accountdb.md) · [Testando AccountDB](../m08-microsservico-walletcore/f324-m08-a18-testando-accountdb.md) →

## Transcrição

**[00:00]** Bom meu povo, no vídeo anterior a gente criou esse nosso AccountDB, agora o que a gente vai fazer, eu vou criar aqui um accountdbtest.go e aqui a gente vai fazer um teste básico para garantir que tudo está funcionando bonitão, porém nesse nosso caso nós também vamos precisar de uma suite de testes, né, accountdbtestsuite, que vai nos ajudar aqui a trazer o nosso suite.suite, vamos lá, suite.suite aqui para mim, vou precisar ter o db.sql, o accountdb e eu vou precisar também aqui nesse caso ter um client que vai ser o nosso entity.client aqui também, e o porquê que eu estou dizendo isso, porque a gente vai precisar fazer alguns setups aqui, então vamos lá, o setup.suite aqui, vamos ver o que ele vai nos ajudar aqui nesse momento, mas não vai ser muito dessa forma aqui, vamos ver aqui, ele ajudou a gente a criar a conexão, atribuiu e agora vai criar a nossa tabela de accounts, porém a gente precisa da nossa tabela de clients primeiro, então eu já tenho aqui o exec desses dois caras, o create table clients e o create table accounts aqui para a gente

**[01:43]** onde a gente tem inclusive o clientid, legal? E agora que nós já temos, o que eu vou fazer? Eu vou colocar aqui o s.accountdb é igual a new accountdb e eu vou pedir para ele criar um client aqui para mim, e eu vou falar que o s.client aqui está certo, eu vou colocar s.client, vamos pensar que o s.client ele criou aqui para mim, o entity.newclient, s.client é igual a client aqui para mim, deixa eu só pensar qual que é a minha melhor forma de eu conseguir trabalhar em cima desses caras, porque que eu estou dizendo isso pessoal?

**[02:36]** Porque todas as vezes que eu rodar essa minha aplicação, a minha aplicação simplesmente vai executar essas funções aqui para mim, mas eu acho que está em ordem meu povo, eu acho que está em ordem, a gente está falando que o nosso s.client que vai ser o nosso clientid está ok, maravilha! Então vamos que vamos pessoal, vamos que vamos, então o que eu vou fazer agora pessoal vai ser o seguinte, vai ser o nosso teardown também, nós vamos precisar dar o nosso teardown para ele remover todas essas tabelas aqui, então vamos ver, drop clients, drop accounts, então estou feliz, e agora sim, nós vamos fazer o que?

**[03:26]** Nós vamos rodar o test switch que nem a gente fez anteriormente, legal? E agora que a gente fez tudo isso, eu quero fazer no nosso próximo vídeo, obviamente o nosso teste de down find by id, o teste save para ver se deu tudo certo, maravilha? Então um grande abraço e até o nosso próximo vídeo.

---

← [Criando AccountDB](../m08-microsservico-walletcore/f324-m08-a16-criando-accountdb.md) · [Testando AccountDB](../m08-microsservico-walletcore/f324-m08-a18-testando-accountdb.md) →
