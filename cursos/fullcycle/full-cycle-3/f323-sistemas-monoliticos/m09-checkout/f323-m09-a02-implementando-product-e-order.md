---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 2
titulo: "Implementando product e order"
duracao: "06:01"
status: transcrita
conteudo_id: 9103
video_id: "d75359ad-3153-4921-97eb-4a8869e20385"
temas: []
---

# Implementando product e order

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Criando entidade client](../m09-checkout/f323-m09-a01-criando-entidade-client.md) · [Preparando UseCase](../m09-checkout/f323-m09-a03-preparando-usecase.md) →

## Transcrição

**[00:00]** Bom galera, agora que a gente já tem essa entidade, nós vamos criar um outro camarada aqui que vai ser de product, product.entity.ts e esse camarada aqui eu também vou ter um type que vai ser product props, onde eu vou ter um id, que é do tipo id, um name, uma description, tá? E a gente vai ter também um sales price, que vai ser um number. Por que que eu tô dizendo isso aqui, galera? Porque a gente pode ter o preço que a gente está comprando, então é sempre deixar muito claro aqui qual tipo de preço que a gente está lidando. E agora novamente vamos nessa parada, export, default, product, extend, opa, extend Base entity, implement, aggregate, aggregate root, esse camarada aqui, tá? Export, default, class, tá faltando o nosso class. E vamos importar esse camarada aqui, importar esse cara aqui, hein? Vamos importar esse camarada aqui e agora novamente nós vamos trabalhar com esses caras aqui. Então, private, underline name, que é uma string, description e sales price. Vou ter meu construtor, que ele adivinhou já todo mundo que eu tenho que trabalhar, então tô feliz e contente.

**[01:42]** Vou também fazer um get name, vou também fazer um get description e também um get sales price pra gente conseguir trabalhar. E estamos feito, já criamos essa outra classe aqui que a gente precisa. E agora a gente vai precisar trabalhar com order aqui também, tá? Então vamos lá, eu vou clicar aqui, vou dar um new, eu vou chamar esse cara aqui de, opa, vou chamar esse cara aqui de order.entity.ts e esse cara aqui, vamos ver como é que funciona, eu vou colocar aqui, type order props e aqui eu vou ter o id da ordem, aqui eu vou ter que ter qual é o client, eu vou ter que ter quais são os produtos que eu vou precisar e qual que é o meu status dessa order.

**[02:43]** Esse cara aqui, eu vou deixar ele como opcional aqui pra gente por enquanto. Beleza? Então, o que eu vou fazer? Vou importar esse cara, vou importar esse nosso client que a gente acabou de fazer e vou importar o nosso product que a gente também acabou de fazer aqui. Deixa eu só garantir que esse nosso client, peguei o client errado em galera, já ia importar o client errado, o client que a gente quer importar é o client que a gente acabou de criar, né? E agora o que que nós vamos fazer? Nós vamos fazer o seguinte, export, default, class, order, extends, base, entity, aqui pra gente, ele não é um aggregate root, aqui, porque a gente tem um produto em cima e coisas desse tipo, e agora o que que nós vamos precisar aqui no final das contas, né? A gente vai precisar ter o client, a gente vai precisar ter os produtos e o status, né? E aqui a gente vai receber esses construtores aqui. Aqui eu vou colocar o seguinte, galera, toda vez que a gente não receber os dados do status, o status vai ser pending, tá?

**[04:12]** Da nossa order que a gente está criando. Por outro lado, eu quero poder aprovar uma ordem. Como que eu aprovo uma ordem? Eu vou criar um método chamado de approved aqui, legal? E esse cara aqui, ele muda o status pra approved, a nossa ordem, legal? Fora isso, eu vou querer pegar aqui no final das contas, get client, eu vou querer pegar get products, vou querer também pegar o get status que a gente está precisando até agora. Porém, ao mesmo tempo, eu quero poder pegar o total das ordens que a gente vai ter, né? O valor total baseado no preço do produto, legal? Então a gente vai ter que fazer um reduce pra somar o valor do produto. Então eu vou dar um get total, opa, será que esse cara aqui vai ajudar, que a gente está colocando? Então, these products reduce, onde eu vou mudar esse aqui pra total, daí product e ele vai retornar aqui no final das contas, ele vai retornar aqui no final das contas o nosso total mais o sales price e ele inicia com zero, beleza? Então agora aqui, galera, nós temos as nossas entidades criadas pra gente conseguir trabalhar com o nosso checkout. Daqui pra frente, a gente vai ter que começar a pensar em caso de uso, repositório e todas essas outras coisas, beleza? Um grande abraço pra

**[05:59]** você e até o nosso próximo vídeo.

---

← [Criando entidade client](../m09-checkout/f323-m09-a01-criando-entidade-client.md) · [Preparando UseCase](../m09-checkout/f323-m09-a03-preparando-usecase.md) →
