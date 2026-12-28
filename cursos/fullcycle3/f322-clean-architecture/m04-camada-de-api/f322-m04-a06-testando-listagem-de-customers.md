---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Camada de API"
aula: 6
titulo: "Testando listagem de Customers"
duracao: "05:17"
status: transcrita
conteudo_id: 8054
video_id: "073c37c3-946f-4b8b-8e7b-d1cff6c25beb"
temas: []
---

# Testando listagem de Customers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Camada de API](f322-m04-camada-de-api.md)

← [Fazendo nosso teste retornar 500](../m04-camada-de-api/f322-m04-a05-fazendo-nosso-teste-retornar-500.md) · [Implementando endpoint de listagem](../m04-camada-de-api/f322-m04-a07-implementando-endpoint-de-listagem.md) →

## Transcrição revisada pela plataforma

Olá pessoal, tudo bem? Agora chegou a hora de fazermos a listagem dos nossos clientes, dos customers que vamos trabalhar. Como a gente pode fazer isso? Eu vou começar pelos testes, it should list all customers. Esse aqui vai fazer o seguinte: ele vai nos ajudar, vai fazer a gente listar todos, mas, para que a gente consiga fazer, eu vou copiar, para nos ajudar só um pouquinho. Então, vou cadastrar como John, tem que retornar 200 pelo menos. Vou cadastrar mais um, que vai ser o meu response2 e aqui vai ser a minha Jane, ela está na street2, na city2, number 1234, no zip code 12344, eles vão me ajudar nesse meu caso, a trabalhar nisto. Portanto, vou criar dois registros, mas isso, no final das contas, eu já sei que funciona, inclusive, se eu clicar nesse teste, tem que funcionar. O grande ponto é que agora eu tenho dois registros naquele meu processo. Está passando, mas eu quero colocar um agora que vai fazer a gente listar todos e é aqui que vem o nosso ponto. Assim, vamos colocar o const listResponse = await request app.get/customer.send. O meu copilot se atrapalhou inteiro agora aqui, request app.get/customer.send, agora sim. Então, eu vou fazer essa chamada aqui para mim, certo? E agora, o que vou fazer aqui nesse momento? Eu quero esperar que, nesse caso, tenha o meu status igual a 200. Eu também quero receber dois registros no body, dentro de customers e eu quero um cliente para mim, const customer é esse aqui para mim. É isso, e sendo que o nome dele vai ser John e o address vai ser street, eu não quero verificar todos, vou colocar const customer2, ele vai pegar o outro para mim, vai pegar minha Jane e ela vai pegar minha street2. 

 

Basicamente é isso, então, triple way, é isso que eu estou esperando que aconteça, eu vou rodar, e obviamente tem que falhar, porque eu não implementei esse meu endpoint ainda para a gente conseguir utilizar, então, retornou 404 e era pra ter retornado 200. Mas, é basicamente isso que eu quero. Então, quero que venham dois registros no meu customers, sendo que eu tenho acesso a algumas propriedades deles. No final das contas, o que eu estou fazendo aqui é conseguindo criar dois registros e listar esses dois registros. Mas, tudo isso de uma forma simulada. No nosso próximo vídeo, vamos fazer essa implementação e a gente vai ver se o nosso teste realmente está funcionando. Então vamos nessa!

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a hora de a gente fazer a listagem, tá? A listagem aqui dos nossos clientes, né? Dos nossos customers aqui que a gente vai trabalhar. Legal? Como que a gente pode fazer isso aqui? Eu vou começar pelos testes. It should... Opa, tá vivo? It should list all customers. Legal? Esse cara aqui, galera, ele vai fazer o seguinte pra gente. Ele vai nos ajudar, não é if, é it, né? Ele vai fazer a gente listar todos os caras, mas pra que a gente consiga fazer, eu vou fazer o seguinte, tá?

**[00:51]** Eu vou copiar esses caras pra nos ajudar um pouquinho só, né? Então eu vou cadastrar um cara, como o John, tem que retornar 200 pelo menos. Vou cadastrar mais um cara aqui, tá? Aqui vai ser o meu Response 2 e aqui vai ser a minha Jane. Ela tá na Street 2, na City 2, number 1234 e no Zip Code 12344. Show de bola. Então aqui eles vão me ajudar, aqui nesse meu caso, a trabalhar nessa pegada. Então eu vou criar dois registros. Mas isso aqui, no final das contas, eu já sei que funciona, tá? Não tem essa. Isso eu já sei que funciona. Inclusive se eu clicar aqui, nesse teste, tem que funcionar. Legal?

**[01:49]** O grande ponto é que agora eu tenho dois registros naquele meu processo, tá? Tá passando. Mas eu quero colocar um camarada agora aqui, que ele vai fazer a gente listar todos os caras. E aqui que vem o nosso ponto. Então vamos colocar aqui, const listResponse é igual a await. Aqui, olha só que interessante. .get .send, né? Aqui, customer. Opa, o Visual Studio Code aqui, ele tá me ajudando. Opa, tá muito ruim isso aqui, galera. O meu Copilot, ele se embananou inteiro. Agora aqui, olha. Request app getCustomer, tá? .send. Agora sim. Show de bola. Então eu vou fazer essa chamada aqui pra mim, tá? E agora o que que eu vou fazer aqui nesse meu momento, tá? Eu quero esperar que nesse caso eu tenha o meu status igual a 200, tá? Eu quero também que eu receba dois registros, tá? No meu body dentro de customers, tá? Aqui pra mim. Legal? E eu quero também que um cliente aqui pra mim, const customer, é esse cara aqui pra mim. É isso aí, ó. E sendo que o nome

**[03:36]** desse cara vai ser John e o address vai ser street. E eu não quero verificar todos, tá Então eu vou colocar const customer, customer2, ele vai pegar o outro cara aqui pra mim, const. Vai pegar minha Jane e ela vai pegar minha street2. Basicamente é isso, galera, tá? Então, ó, AAA, né? Show de bola aqui pra mim. É basicamente isso que eu tô esperando que aconteça, legal? Então eu vou rodar e obviamente essa parada tem que falhar porque eu não implementei esse meu endpoint ainda aqui pra gente conseguir utilizar. Então, ó, retornou 404, né? Era pra ter retornado 200, mas é basicamente isso que eu quero.

**[04:39]** Então eu quero que venham dois registros no meu customers, né? Sendo que eu tenho acesso a algumas propriedades desses caras. No final das contas, né, o que eu tô fazendo aqui é conseguindo, opa, aqui é o response2, olha só. O que eu tô conseguindo fazer aqui é criar dois registros e listar esses dois registros, mas tudo isso de uma forma simulada, beleza? No nosso próximo vídeo a gente vai fazer essa implementação e a gente vai ver se o nosso teste, ele realmente tá funcionando. Então vamos nessa, meu povo!

---

← [Fazendo nosso teste retornar 500](../m04-camada-de-api/f322-m04-a05-fazendo-nosso-teste-retornar-500.md) · [Implementando endpoint de listagem](../m04-camada-de-api/f322-m04-a07-implementando-endpoint-de-listagem.md) →
