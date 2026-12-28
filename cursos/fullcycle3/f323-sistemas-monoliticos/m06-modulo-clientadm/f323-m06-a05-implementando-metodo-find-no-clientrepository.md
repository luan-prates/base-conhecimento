---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 5
titulo: "Implementando método find no ClientRepository"
duracao: "08:06"
status: transcrita
conteudo_id: 8632
video_id: "eba7e210-1cdd-4316-85ad-1266578029cf"
temas: []
---

# Implementando método find no ClientRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Criando ClientModel](../m06-modulo-clientadm/f323-m06-a04-criando-clientmodel.md) · [Implementando Add no ClientRepository](../m06-modulo-clientadm/f323-m06-a06-implementando-add-no-clientrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, o vídeo anterior a gente já deixou na boca do Go aqui, para que a gente possa iniciar os nossos testes do nosso repositório. Então o que a gente vai fazer aqui nesse nosso caso, deixa eu lembrar, a gente vai fazer a criação de um novo cliente, então eu vou colocar it should create a client, e agora para a gente conseguir criar um novo cliente eu vou, nossa olha o Copilot está me ajudando para caramba em galera, e o address aqui para a gente, e o created at e o updated at eu não preciso porque ele vai criar automático para mim, e depois disso a gente está aqui, então eu vou criar um novo cliente, ali para mim, na realidade eu preciso de um created at e um updated at, eu vou precisar porque eu vou criar aqui, então vamos lá, created at e updated at, por que?

**[01:00]** Porque eu estou criando esse dado realmente no banco de dados, e na realidade a realidade é should find a client, porque a gente tem que buscar um cliente, então eu vou criar o cliente no banco de dados, e agora o que eu vou fazer? Eu vou fazer o seguinte, eu vou dar um const repository é igual a new client repository, e a gente sabe que esse cara não existe ainda, e agora o que eu vou fazer? Eu vou fazer a minha busca, e como que vai funcionar a minha busca aqui? Eu vou dar um const result é igual a await repository find, onde eu vou passar o client id, que é esse cara aqui que eu estou mandando, legal?

**[01:55]** E com isso a gente em tese tem que receber o resultado, então agora o que eu preciso? Eu preciso que o result id tenha que ser igual ao id, o client name, o client address, o created at e o updated at, porém esse result.id ele vai retornar o meu value object, então ele tem que ser id.id, ainda que a gente vai colocar aqui, legal? E em tese o nosso teste está feito para fazer a busca de um novo cliente, agora o que eu vou fazer? Eu vou entrar realmente no repositório e a gente vai começar a implementação, então vamos lá, export default class client repository, implement client gateway, legal?

**[02:50]** E com isso ele vai mandar eu implementar dois métodos, o método add e o método find. Primeiro a gente vai começar com o find e a gente vai deixar o add sem implementação, legal? Como que a gente vai fazer a busca do cara? Na realidade não tem muito segredo, a gente já fez isso antes, eu vou dar um const client é igual a await, então aqui tem que ter um async, vou dar um await em client model ponto find, é find one, legal? Onde o id é igual ao id que a gente está passando aqui, onde o id é igual ao id, beleza?

**[03:38]** E agora aqui a gente vai retornar o seguinte, se a gente não encontrar um client, a gente vai colocar um client not found, se não eu vou retornar o client como client id, não, não, não, eu tenho que retornar um objeto do client, então vou dar um return new client aqui para a gente e aqui eu vou ter o id é igual a new id, aí, e client email, address, created at, updated at, aqui para a gente, esse cara eu vou importar e esse cara aqui por que ele não está rolando, ah, ele não está deixando eu usar o meu created at, por conta que eu não estou dando um subper nesse cara, deixa eu trabalhar dessa forma e depois a gente dá um jeito de pegar esse cara aqui, não posso deixar de esquecer, deixa eu comentar isso aqui galera, por enquanto, deixa eu dar um import e vamos ver se essa busca vai funcionar, npm test, funcionou meu povo, funcionou, agora sobre esse cara aqui do created at, o que acontece é o seguinte, eu estou recebendo os dados do created at, mas quando eu crio

**[05:19]** um novo client, aqui, eu não estou permitindo passar no construtor um created at, tá, esse que é o nosso grande ponto, então vamos fazer o seguinte, eu vou no meu domain, client entity, tá, e aqui eu tenho que permitir um created at, um updated at, tá, esses caras já existem aqui dentro, eles já existem no meu base entity, ok, e eu vou fazer o seguinte, eu vou fazer uma pequena mudança, que vai ser o seguinte, created at e updated at, e aqui eu vou fazer a mesma coisa, eu vou colocar aqui, this created at é igual a created at, ou new date, e eu vou colocar aqui, created at e updated at, é igual a new date, aqui pra mim, eu acho que é isso, e agora aqui no client, aqui pra mim, eu posso simplesmente passar esse cara, e eu posso sempre passar, caso queira, aqui ó, depois a gente pode fazer com os outros, né, os dados que eu estou passando pra cima, pra ele gerar o created

**[07:00]** at ou o updated at, aqui pra mim, em test, isso deveria funcionar, tá, então vamos fazer o seguinte, meu povo, eu vou rodar meu teste, novamente, sem fazer as modificações, só pra ver se o que eu fiz aqui não vai impactar em nenhum lugar do meu sistema, por isso que é muito bom a gente ter teste, e agora, no meu teste, eu vou ter que colocar esse cara aqui, e esse cara aqui, ele tem que vir e tem que funcionar, vamos ver se vai funcionar o nosso expect aqui galera, funcionou meu povo, funcionou meu povo, então a gente já tem aqui a nossa primeira função do nosso repositório, que é buscar, próximo vídeo a gente vai fazer a gente adicionar um cara, e daí a gente já está chegando mais próximo ao final aqui desse capítulo, beleza, um grande abraço, e vamos nessa.

---

← [Criando ClientModel](../m06-modulo-clientadm/f323-m06-a04-criando-clientmodel.md) · [Implementando Add no ClientRepository](../m06-modulo-clientadm/f323-m06-a06-implementando-add-no-clientrepository.md) →
