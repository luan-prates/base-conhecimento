---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 10
titulo: "Implementando OrderRepository"
duracao: "10:03"
status: transcrita
conteudo_id: 7803
video_id: "8c36384a-0f56-4be9-bf71-b0490f9cb172"
temas: []
---

# Implementando OrderRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Criando teste para OrderRepository](../m08-repositories/f319-m08-a09-criando-teste-para-orderrepository.md) · [Desafio de Repositórios](../m08-repositories/f319-m08-a11-desafio-de-repositorios.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos lá fazer esse cara funcionar, a gente precisa criar esse order repository aqui, tá? Então eu vou pegar de qualquer um aqui, ó, customer repository, vou duplicar pra gente não criar um arquivo do zero, e eu vou colocar esse cara chamado de order repository. Um ponto importante aqui pra gente, ah, não é spec, né? Um ponto importante, e eu quero sempre deixar claro isso aqui pra vocês, galera, tá? Deixa eu renomear esse cara aqui que deu ruim. Um ponto super importante que eu quero trazer pra vocês, sempre, sempre, sempre, sempre, tá? Coloque isso na sua cabeça. Um repositório por agregado, tá? Então perceba que eu tenho um order repository e eu não tenho um order item repository, tá? Então isso é sempre importante aqui pra gente trabalhar. E eu dupliquei o cara errado.

**[01:01]** Espera um pouquinho, eu vou apagar esse cara. É customer repository que eu tenho que duplicar, não customer repository expect, né? Spec. Repository, aqui é order repository. Show de bola, agora estamos dentro. Então vamos lá, meu povo. Então é order repository, né? Eu vou tirar o implement por enquanto, porque a gente não vai implementar todos os métodos de cara, tá? E aqui ele vai receber order aqui pra mim, que é essa ordem aqui. E agora esse cara é completamente diferente e esses caras aqui absolutamente não existem nesse momento. Legal? Então o que a gente vai fazer, galera? Esse cara aqui a gente vai pegar o nosso order model, tá?

**[02:03]** E nesse order model a gente vai colocar os dados que a gente precisa passar pra gente criar o nosso camarada. Então a gente vai passar o id, que é o entity id, o customer id, que é o o customer id, né? Que é o camarada que a gente precisa. Sendo que esse customer id também tem um underline aqui pra gente. E é esse cara aqui que, opa, customer id, opa, customer id. Vamos lá, esse nosso order, o nosso order, ele tem o customer id e a gente não tem o objeto. Então vamos lá, get customer id aqui, galera. Vamos lá, agora vai rolar, vamos lá. Então order repository, customer id, agora foi. E agora aqui a gente vai ter que passar o total, que é o entity total, aqui pra gente. Mas um outro ponto importante é que a gente vai ter que passar os nossos itens, tá? E isso aqui é um dos pontos mais importantes. Então vou colocar aqui itens, dois pontos, tá? E dentro desses itens aqui eu vou fazer um tipo de um map pra receber todos os meus itens, tá?

**[03:35]** Então isso é um ponto importante. Então eu vou colocar entity.items.mapitem tá vendo o que eu vou fazer aqui? E agora eu vou passar todos os itens que eu preciso. Então item.itemid, o nome do item que a gente precisa, o price do item, o product id e a gente vai passar também a quantidade desse cara, tá? É basicamente isso que a gente precisa. E nesse entity.items a gente não está tendo acesso a esse cara. Então vamos entrar lá na nossa entidade order, perceba que a gente não tem itens, então eu vou dar um get items aqui, onde ele vai retornar os meus itens, legal? E agora vamos lá no nosso repository para ver se ele trabalha. Ele tem produto também, o nosso item, ele tem product id, a gente consegue acessar o product id do nosso item, tá? Então vamos chegar aqui nesse nosso item aqui. Vamos lá entrar no nosso order item.

**[04:46]** E eu tenho o product id? Não tenho. Então eu tenho que poder pegar meu product id, legal? Perceba galera, a gente vai adicionando os métodos conforme a gente precisa. Se a gente não precisa, não tem por que sair fazendo getters insanos aí pra gente, legal? O que mais? Agora que a gente conseguiu colocar todos esses caras aqui, eu preciso falar o seguinte, eu preciso falar que pra ele conseguir inserir esses meus itens, ele tem que incluir o meu model do order item. Então isso aí é um ponto importantíssimo. Então o que eu vou fazer? Eu acho que é aqui, vamos ver, não, aqui...

**[05:37]** Espera um pouquinho, eu acho que é a partir daqui, né? Include, e nesse include aqui eu vou colocar um objeto, e nesse objeto eu vou colocar model, dois pontos, order item, model, aqui pra mim. Por que? Porque eu quero que realmente esse cara aqui, ele consiga trabalhar dessa forma, tá? Então agora quando eu for inserir os dados no meu banco de dados, ele sabe que é pra ele inserir também junto o meu order item model, que faz parte de todos esses caras aqui, legal? Vamos ver, tá galera, se toda essa parada funciona, eu vou remover esses imports aqui que eu não preciso, tá?

**[06:38]** Pelo menos por enquanto, e vamos ver se esse cara funciona, se ele não funcionar porque a gente está comendo bola em alguma coisa, legal? Então agora a gente vai nos nossos testes, tá? Cadê o nosso teste? E aqui a gente vai ter que importar o nosso order repository, e em tese, agora, tá? Vai funcionar, vamos ver, será que a gente acerta de primeira? É difícil, né? Mas vamos ver, nunca se sabe, vamos ver, vamos ver aonde que ele pode estar dando o nosso erro, ou não, opa, falhou galera, e a nossa falha foi no nesse total, hum, já sei galera, ele está gerando uma confusão com o nosso total, acho que eu já sei o que é, vamos lá, esse total aqui, ele tem que ser um método, não é uma propriedade aqui, vamos ver se ele vai agora Falhou, tamo quase indo, product id 123, esse é o cara que ele está falando, ele esperou receber 123, mas ele não esperava esse 123, vamos ver como é que está aqui galera

**[08:19]** Então, aqui está faltando, acho que o product id 123, vamos rodar de novo e vamos ver se vai meu povo, vamos lá, é assim que funciona o desenvolvimento no mundo real, né, aí, passou, passou de novo, então significa que agora a gente está conseguindo incluir produtos no banco de dados com sucesso, legal, eu acho que o ponto mais importante de tudo isso, tá, apesar de que olha quantas linhas a gente digitou, galera, uma dica que eu dou para você, tá, nunca desista dos seus testes, por quê?

**[09:07]** Porque se você não fizer, quando você for testar sua aplicação, quando você for manualmente testar, cada erro que você der, cada teste que você fizer, vai ser exatamente pelo fato de você não ter testado isso agora, tá, então eu sei, eu sei, esse teste ficou meio grande, mas a gente consegue garantir que realmente essas transações elas estão acontecendo, principalmente no caso de a gente estar trabalhando com um ORM, legal, então acredito que esse aí é o nosso ponto principal que você tem que levar em consideração, maravilha, então meu povo, então estamos falado, conseguimos criar aqui o nosso repositório de order, legal, então é isso aí, um grande abraço e até o nosso próximo vídeo E aí

---

← [Criando teste para OrderRepository](../m08-repositories/f319-m08-a09-criando-teste-para-orderrepository.md) · [Desafio de Repositórios](../m08-repositories/f319-m08-a11-desafio-de-repositorios.md) →
