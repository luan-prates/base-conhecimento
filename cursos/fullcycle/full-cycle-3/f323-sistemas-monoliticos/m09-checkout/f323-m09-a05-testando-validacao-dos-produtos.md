---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 5
titulo: "Testando validação dos produtos"
duracao: "05:43"
status: transcrita
conteudo_id: 9106
video_id: "9a421713-9f20-4c43-b0b6-c515c56f48af"
temas: []
---

# Testando validação dos produtos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Criando primeiro teste para client](../m09-checkout/f323-m09-a04-criando-primeiro-teste-para-client.md) · [Implementando validateProducts](../m09-checkout/f323-m09-a06-implementando-validateproducts.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai para o próximo passo aqui, tá? Se você olhar, a gente falou que a gente iria validar o produto, tá? Validar o produto tem bastante etapas também, então isso aqui eu vou deixar como um método à parte, tá? Uma função à parte para fazer essa validação. Então, o que eu vou fazer aqui para nos ajudar? Vou pensar como é que vai funcionar esse primeiro ponto. Eu quero que ele gere um erro caso os produtos não sejam validados, tá? Então, eu vou fazer o seguinte, vamos lá. Aqui eu vou colocar assim, ó.

**[00:45]** Quase isso que o nosso, como se diz, autopilot colocou, mas é quando o produt are not valid, legal? Então, o que acontece aqui que a gente precisa fazer? Primeira coisa, fazer o mock do client façade, né, porque ele vai ter que passar por essa parte aqui também. Outra coisa que a gente vai ter que fazer é o mesmo esquema aqui, ó, no place order use case, tá? Então, eu já estou pegando ali de cima para a gente não ficar gastando saliva aqui, né? E agora, o que eu vou fazer? Eu vou criar um mock para validar o produto, tá?

**[01:33]** Esse mock, galera, ele vai utilizar um camarada chamado SPY. O SPY, ele vai verificar aquele método que vai ser externo que a gente vai criar para verificar se esse cara foi chamado e qual é o resultado desse camarada ali. Então, eu vou colocar assim, ó, const mock validate products é igual a jest. E aqui eu vou pular a linha para ficar melhor, porque a gente vai ter que utilizar uns tests ignore aqui. Por quê? Porque a gente vai simplesmente validar um método privado que a gente vai colocar ali, né? Porque eu vou colocar assim, ó, .spy on, tá?

**[02:18]** E aqui eu vou colocar place order use case validate products, legal? Então, ele vai espiar esse cara. Mas na hora que ele, opa, não tem ponto e vírgula, na hora que ele espiar esse cara, a gente tem que ter o seguinte, que ele vai ter que rejeitar o camarada falando que não foi nenhum produto selecionado. Então eu vou colocar aqui .mock reject a value e aqui eu vou colocar new error e aqui eu vou colocar no product selected, tá? Aqui para a gente. Porém, né, o que que acontece? Ele vai precisar com isso, na hora que ele fizer essa injeção, pode ser que não tenha, nunca tenha nenhum retorno.

**[03:12]** Então o que que eu vou fazer? Eu vou, só para garantir caso esse cara não tenha um retorno, eu vou colocar um expect error not return aqui para a gente, legal? Então temos aqui o nosso mock. E agora a gente tem também o nosso, a gente tem que fazer o que a gente fez da outra vez, que é forçar o client façade aqui também, né? Então eu vou colocar esse cara aqui, né? Para conseguir utilizar o client façade, senão a gente não ia conseguir utilizar. E agora a parada é um pouco diferente, por quê? Porque a gente vai passar o client ID igualzinho que a gente fez da outra vez, sem nenhum produto, legal?

**[04:03]** E o que que vai acontecer quando a gente não tem nenhum produto? Vou colocar até client ID 1 aqui, tá? O que que vai acontecer? A gente vai ter que receber o erro de no product selected. Então eu vou colocar aqui, await, vamos lá, await, expect, aí place order use case, reject strong, new error, no product selected. Então esse é o erro que a gente vai colocar. E somente para garantir que esse nosso validate product foi chamado, eu posso colocar um expect aqui, mock, validate product have been called, times, uma vez, ele pode ter sido chamado apenas uma vez, legal?

**[05:02]** Então isso aí para a gente é super importante, legal? Então basicamente o que a gente quer ver é se esse nosso método validate product foi chamado e está retornando para a gente no product selected, porque a gente não vai passar nenhum produto, então a gente tem que receber esse erro aqui, legal? Então basicamente essa é a pegada que a gente vai utilizar aqui nessa parte. Para o nosso vídeo não ficar muito grande, o que que eu vou fazer? Eu vou cortar aqui, próximo vídeo a gente continua para implementação disso aqui, aqui no caso de uso, fechou? Grande abraço e é isso aí.

---

← [Criando primeiro teste para client](../m09-checkout/f323-m09-a04-criando-primeiro-teste-para-client.md) · [Implementando validateProducts](../m09-checkout/f323-m09-a06-implementando-validateproducts.md) →
