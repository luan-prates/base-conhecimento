---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 6
titulo: "Implementando Add no ClientRepository"
duracao: "06:51"
status: transcrita
conteudo_id: 8633
video_id: "f9684a3a-7ae9-4a5a-9380-12b64ff69b23"
temas: []
---

# Implementando Add no ClientRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Implementando método find no ClientRepository](../m06-modulo-clientadm/f323-m06-a05-implementando-metodo-find-no-clientrepository.md) · [Definindo interface da facade](../m06-modulo-clientadm/f323-m06-a07-definindo-interface-da-facade.md) →

## Transcrição

**[00:00]** Bom pessoal, mais um vídeo aqui, vamos nessa. O lance é o seguinte, a gente já conseguiu fazer a busca de um cliente e agora o nosso objetivo é fazer a inserção desse novo cliente aqui pra gente. E pra gente fazer a inserção, o negócio vai ser um pouco diferente, né? Então vamos lá. It should create a client, legal, que vai ser async, que vai ser, opa, o Copilot tem hora que, galera, ele realmente faz a gente chorar.

**[00:49]** Vamos lá. Agora o que a gente vai fazer, galera? Eu vou colocar assim, const client="new client", tá? E esse new client aqui não é um client model, é um client normal mesmo, que eu tô criando, x arroba x ponto com, e o address aqui pra mim, vou importar e vou importar. Por que eu tô querendo fazer isso, galera? Porque eu quero ser capaz de pegar esse novo cliente, adicionar no meu repositório pra que ele insira os dados no banco pra mim, legal? Então o que eu vou fazer agora aqui? Eu vou fazer o seguinte, eu vou dar um const repository="new client repository", e agora eu vou dar um repository ad client, e eu tenho que torcer agora pra esses dados irem no banco.

**[01:53]** Mas nessa nossa vida a gente não torce, né? A gente faz e testa pra garantir que a parada tá funcionando. Então o que eu vou fazer nesse momento, meu povo? Vou fazer o seguinte, eu vou testar. E pra isso eu vou fazer o seguinte, const, aqui ó, esse cara já tá ajudando a gente aqui ó. ClientDB, ou seja, ele vai buscar no model mesmo, ou seja, eu não tô usando o repositório aqui de baixo, eu tô usando o SQLite mesmo pra buscar, pra ver se a gente conseguiu inserir um dado com um valor, legal? E agora a gente tem que verificar o quê? Pra ver se esse cara aqui realmente veio. Então eu vou dar um clientDB, ele has to be defined, o expect, aqui é client.clientDB.id, ele tem que ser basicamente 1, basicamente é isso, o name, o email tem que ser, é igual a client.email, né?

**[03:00]** Seria mais decente. Deixa eu colocar esse cara aqui, galera, porque vai ficar mais decente, né? Client.name, e o client, o address aqui pra gente, legal? Com isso, tá? Com isso, e tem o created at também, o updated at, né? Que esse cara tem que funcionar. Obviamente, se a gente rodar, não vai passar, porque a gente não implementou esse método ainda, né? Então olha só, ele tá dando um throwError aqui porque a gente não implementou esse método de adicionar o cara.

**[03:46]** Então é agora que a gente vai implementar e fazer esse cara funcionar aqui bonitão aqui pra gente. Como que a gente faz? Primeira coisa, esse método, ele é async, e agora o que que a gente vai fazer, a gente vai dar um await client.model.create, e os dados que a gente vai receber é o id do cara, o name, email, o address, o created at, o updated at aqui pra gente, legal? Apenas isso, eu retorno void mesmo. Galera, lembrando, tá? Pelo amor de Deus, tudo que a gente tá fazendo aqui, perceba que a gente não tá fazendo validação, exception, esse monte de coisa, porque o nosso ponto, o módulo monolítico é fazer essas comunicações.

**[04:38]** A gente, em módulos anteriores do nosso curso, a gente já viu essas formas de validação, notification, a gente viu bastante coisa. Então, eu sempre fico relembrando isso pra não ter nenhuma confusão pra você olhar e falar, nossa, o Wesley não trata nada. Então, lembrando disso sempre, tá? Vamos rodar o nosso teste e ver se realmente agora ele tá inserindo no nosso banco de dados. E não foi, e não foi, e não foi porque o meu received, ah, porque ele não tá convertendo o dado como data.

**[05:26]** Mas isso aí, pra gente, é o menor dos nossos problemas, né? Se eu não me engano, inclusive, quando ele traz esse created at, esse created at aqui, ele tá vindo como date. E aqui no meu teste, esse também tá vindo como date, e esse cara também tá vindo como date. Então, vamos ver o que ele tá dando. If should pass with deeply equality to be or to equal, serialize the same string. Vamos ver. Galera, farei o seguinte, eu não quero ficar tomando coro de vocês aqui nesse vídeo, tá?

**[06:21]** Então, o que eu vou fazer? Eu vou finalizar esse vídeo aqui, partindo do princípio que esses caras passaram. No próximo vídeo, o que que a gente vai fazer? A gente vai continuar, né, criando aí façade, um monte de coisa, e, obviamente, eu retorno com vocês em relação a essa parada do updated at, created at com as datas aqui, apenas pra a gente poupar tempo e a gente não ficar depurando e etc, beleza? Então, vamos nessa.

---

← [Implementando método find no ClientRepository](../m06-modulo-clientadm/f323-m06-a05-implementando-metodo-find-no-clientrepository.md) · [Definindo interface da facade](../m06-modulo-clientadm/f323-m06-a07-definindo-interface-da-facade.md) →
