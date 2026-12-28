---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Domain Services"
aula: 2
titulo: "Definindo nosso ProductService"
duracao: "06:00"
status: transcrita
conteudo_id: 7693
video_id: "b4ae0e8a-f53f-4bb7-ab68-d5cb49d639bb"
temas: []
---

# Definindo nosso ProductService

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Domain Services](f319-m07-domain-services.md)

← [Entendendo Domain Services](../m07-domain-services/f319-m07-a01-entendendo-domain-services.md) · [Implementando ProductService](../m07-domain-services/f319-m07-a03-implementando-productservice.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai começar a colocar a mão na massa e a gente vai falar sobre Domain Services, tá? Vamos tentar consolidar um pouco mais esse conhecimento para ficar mais claro para você, para não ficar só ali na teoria o que a gente falou, legal? Então vamos imaginar aqui a seguinte operação, vamos imaginar que nós temos uma lista de produtos e de repente eu quero aumentar o preço de todos esses produtos de uma vez só, legal? Como que eu faria isso, tá? Se você olhar aqui, eu dentro aqui da minha classe de produto, eu tenho Change Price, mas e se eu quiser mudar o preço em 10%, por exemplo?

**[00:53]** Eu posso criar um outro método aqui falando Increase Price, passar uma porcentagem, posso? Mas esse método aqui vai mudar somente no produto atual, mas eu quero rodar isso em todos os produtos, esse aí é o grande ponto. Percebe como é que a coisa fica um pouquinho fora de lugar? Então é nesse momento que nós vamos fazer o quê? Nós vamos rodar um camarada chamado de Domain Services, tá? Então nesse caso aqui, o que eu vou fazer? Eu vou criar uma pasta aqui para a gente chamada de Service, legal? E dentro dessa pasta de Service, eu vou criar um arquivo, tá? Chamado da seguinte forma, eu acho que fica melhor da seguinte forma, eu vou criar esse cara chamado de Order.Service.Spec.js, legal?

**[01:51]** E por que eu estou criando esse camarada dessa forma? Porque primeiro eu vou criar o nosso teste para a gente entender como que a gente quer esse camarada, e depois a gente faz a implementação. Fechadíssimo? Maravilha então, meu povo! Então eu vou fazer o seguinte, eu vou criar aqui um Describe, legal? E aqui nesse Describe eu vou colocar assim ó, ProductServiceUnityTest, legal? E aqui é onde eu tenho esse camarada aqui pra gente, legal? E agora que eu tenho, o que eu vou fazer? Eu vou fazer o seguinte ó, eu vou falar o seguinte, eu vou falar assim pra ele ó, It should change the prices of all products, legal?

**[02:45]** E agora eu vou passar essa mudança aqui pra gente, legal? Vamos lá, vamos lá, como que eu imagino esse camarada sendo executado? Eu vou imaginar o seguinte, eu vou imaginar que eu tenho um produto 1, tá? Product 1, que é igual a New Product, legal? E aqui eu tenho o Product 1, deixa eu só lembrar como é que era o nosso construtor do nosso product, vamos lá, eu tenho o id, o nome e o price, legal? Então eu tenho o id, o nome do produto, eu vou chamar esse cara aqui de Product 1, como se fosse o nome dele, e o price desse cara aqui é R$10, aí eu vou fazer a mesma coisa, mas aqui eu vou criar um Product 2, onde o id é Product 2, e o produto é 2, e o valor dele é R$20, então o que eu imagino aqui, tá?

**[03:58]** Que eu vou ter uma lista de produtos, e eu quero fazer com que o preço de cada um desses produtos se torne, ele tenha um aumento, e a gente escolhe o quanto por cento que a gente vai ter nesse aumento. Então nesse nosso caso, o que que a gente poderia ser? A gente poderia ter um service, como esse service ele não precisa ter nem estado, ou seja, ele só faz o aumento pra gente desses caras, eu posso criar algo desse tipo, Product Service.IncreasePrice, legal? E aqui eu posso colocar a minha lista de produtos, e eu vou falar que eu quero aumentar o preço em 100%, legal?

**[04:46]** E aí eu vou ter o meu expect, eu vou esperar que o meu produto, número 1, o valor dele agora se torne 20, e eu vou esperar que o meu produto 2 se torne 40, o valor desse produto, então olha só que interessante. Então vocês conseguem perceber que a operação que eu tô rodando aqui, tá? Ela é extremamente interessante porque esse cara aqui, ele é um método estático, eu nem precisei instanciar esse cara, e ele só vai rodar a mudança que eu preciso. Perceba, eu só tô executando uma operação com ele, perfeito? Então tá aqui esse camarada, e o que que nós vamos fazer agora aqui?

**[05:36]** Como que eu indento esse cara aqui? Toda vez eu esqueço, não tem problema. Então o que que vai acontecer agora aqui pra gente vai ser o seguinte, no próximo vídeo a gente vai implementar esse método, ver que tá tudo funcionando, e eu tenho algumas outras considerações pra fazer aí, beleza? Que é uma zona bem cinzenta galera, então fica ligado.

---

← [Entendendo Domain Services](../m07-domain-services/f319-m07-a01-entendendo-domain-services.md) · [Implementando ProductService](../m07-domain-services/f319-m07-a03-implementando-productservice.md) →
