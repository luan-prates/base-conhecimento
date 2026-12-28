---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 12
titulo: "Preparando transação para ser processada"
duracao: "04:10"
status: transcrita
conteudo_id: 9267
video_id: "a4b2ba08-a48d-4c89-8da3-51a8737e6c52"
temas: []
---

# Preparando transação para ser processada

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Testando retorno de um product](../m09-checkout/f323-m09-a11-testando-retorno-de-um-product.md) · [Preparando testes para place order](../m09-checkout/f323-m09-a13-preparando-testes-para-place-order.md) →

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior eu fiquei com débito com vocês, porque a gente estava tendo erro e é o que é, porém, eu descobri o erro, galera, e o erro era isso aqui, essa vírgula. Então, tirando essa vírgula, a parada volta ao normal e agora eu consigo rodar esse meu teste. Vou rodar todos os testes de GetProducts aqui pra gente, pra esse camarada passar, e passou. Então assim, pessoal, eu estou muito feliz porque essa parte passou, mesmo quando a gente tem produto e quando a gente não tem. Porém, agora a gente começa a entrar numa nova etapa, que é o seguinte, agora que eu tenho esse meu GetProducts aqui, eu posso recuperar os meus produtos, e como que eu consigo recuperar esses meus produtos?

**[00:57]** Criando, no final das contas, um ConstProducts aqui, esse cara vai ser um Await, e nesse Await aqui, ele vai ter um PromiseAll, e a gente vai pegar os inputs, fazer um map e retornar todos esses produtos aqui pra gente nesse array. Então vamos lá, ele vai pegar Input, esse cara aqui, dessa forma, então o que vai acontecer? Eu tenho InputProducts, ele faz um map de IP, e pra cada produto que ele pegar, a gente dá um GetProduct, retornando o Product, passando o ProductId, então eu tenho todos os produtos agora aqui comigo.

**[01:44]** Então isso aqui já vai me ajudar pra caramba, porque se eu quero fazer alguma coisa pra comprar algo, eu tenho que ter os produtos na minha mão. Eu validei os produtos, agora eu tenho os produtos na minha mão, porque eu busquei, e esse GetProducts, ele me ajudou a fazer isso, então ele tá me retornando objetos desse produto aqui pra mim, legal? E depois disso, o que nós vamos precisar é criar o nosso cliente, e o nosso cliente basicamente como é que ele fica? Ele fica assim, const myClient, é igual a newClient aqui pra gente, e esse meu newClient, a gente também vai pegar os dados do input, que é o id newClientId, o name clientName, a gente vai pegar o e-mail, e a gente vai pegar o address desse cara aqui, que é o client.

**[02:43]** Eu tô pegando só o address normal, mas poderia ser na realidade a street desse cara, né? Tá deixando como o address mesmo aqui, legal? Então quando eu tenho isso, agora eu tenho os dados do produto, eu tenho os dados do cliente aqui comigo, e depois eu posso criar o objeto da minha order, né? Então eu posso colocar const order é igual a newOrder, que eu tenho aqui comigo, e essa ordem eu vou receber o client, e essa ordem eu vou receber meus produtos. E agora que eu tenho esse cara aqui, eu vou fazer o que?

**[03:29]** Eu vou querer processar o meu pagamento, ou seja, eu vou ter que ter o meu payment chamando a minha façade de processar o pagamento, onde eu vou passar a minha orderId e o valor que eu quero processar, e depois a gente vai fazer aquela verificação, se foi aprovado gera invoice, se não foi aprovado, não gera invoice, beleza? Então esse vídeo aqui é somente pra gente ter um heads up de quais são os próximos passos que a gente está tomando, o próximo passo aqui vai ser a gente conseguir processar esse pagamento, e obviamente a gente vai precisar de mais testes pra gente conseguir trabalhar em cima disso aí. Um grande abraço e vamos nessa!

---

← [Testando retorno de um product](../m09-checkout/f323-m09-a11-testando-retorno-de-um-product.md) · [Preparando testes para place order](../m09-checkout/f323-m09-a13-preparando-testes-para-place-order.md) →
