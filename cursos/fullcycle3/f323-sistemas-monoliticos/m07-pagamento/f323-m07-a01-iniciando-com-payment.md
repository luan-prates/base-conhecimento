---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Pagamento"
aula: 1
titulo: "Iniciando com Payment"
duracao: "05:32"
status: transcrita
conteudo_id: 8743
video_id: "f34c6271-339d-448e-9097-4e3266f6dd60"
temas: []
---

# Iniciando com Payment

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Pagamento](f323-m07-pagamento.md)

← [Finalizando Facade e Factory](../m06-modulo-clientadm/f323-m06-a09-finalizando-facade-e-factory.md) · [Finalizando criação da entidade](../m07-pagamento/f323-m07-a02-finalizando-criacao-da-entidade.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora, nesse capítulo aqui, o que a gente vai fazer? Nós vamos criar o nosso módulo de Payment, né? A gente tem algumas coisas para criar, Payment, Invoice e, depois, Checkout. Basicamente, tudo que a gente vai fazer no Payment e no Invoice, tudo que a gente fez até agora, é para que a gente chegue aonde? No Checkout, para que o Checkout possa utilizar todas as nossas façades, legal? Então, isso aí é um dos pontos importantes. Então, vamos lá, galera. Espero fazer isso bem rápido, de uma forma bem simplificada, para que a gente consiga atingir o nosso objetivo aí. Maravilha? Então, vamos nessa.

**[00:45]** Vou criar aqui a minha pastinha para Payment, legal? Dentro de Payment, eu vou criar, opa, eu vou criar aqui o meu Domain. Dentro do meu Domain, eu vou criar um arquivinho chamado de Transaction.ts, legal? Esse meu Transaction.ts, basicamente, ele vai ter propriedade, né, que é Transaction Props, legal? E esse meu Transaction Props, ele vai ter o meu ID, show? Sendo que esse meu ID, ele pode ser opcional. Ele vai ter o Amount, ele vai ter um Order ID, legal? E nesse caso aqui, esse cara eu vou deixar como String mesmo.

**[01:32]** What else? Nós teremos o Status, que eu vou deixar ele como opcional. Vou deixar aqui um Created At e um Updated At aqui para a gente, legal? Pessoal, perceba, eu estou criando isso de uma forma extremamente simplificada, para que a gente consiga apenas gerar uma ordem de serviço para a gente conseguir trabalhar, legal? Então, vamos lá, pessoal. Seguinte, eu vou dar aqui um Export Default Class Transaction, e eu vou dar esse cara aqui com Extends, ok? O nosso Base Entity aqui, legal? Implementando um Aggregate Root, legal?

**[02:21]** Agora, galera, uma coisa que eu gostaria de falar para vocês é extremamente importante. Eu não sei se você percebeu, mas nós temos aqui sempre um ID, legal? Porque esse ID é um objeto de valor, e para a gente é importante. O grande ponto que vocês vão perceber é que muitas vezes, inclusive, é recomendado você fazer algo do seguinte tipo, tá? Você pode criar algo dessa forma. Você pode dar um Export Class Transaction ID, Extends ID, legal?

**[03:16]** E o porquê que eu estou dizendo isso? Porque daí, você cria um tipo de ID especificamente para Transaction, e então não tem perigo de você enfiar esse ID como ID de outra classe, por exemplo. O Vernon fala bastante disso, inclusive, lá quando a gente está falando do Domain Driven Design, na parte de Patterns. Então olha só que interessante, tá? Isso aqui é muito comum de você acostumar. Aqui, de forma geral, a gente não está usando dessa forma, mas sim, é recomendável, legal? Então sempre quando você puder, crie um objeto de valor, de ID, específico para a sua entidade.

**[04:06]** Então nesse Transaction aqui, eu poderia simplesmente, aqui em vez de ID, colocar Transaction ID. Porque daí, nesse meu caso, faria muito mais sentido, para inclusive não ter perigo de eu colocar um Order ID, o ID de uma Order dentro de uma Transaction, ou qualquer coisa desse tipo, tá? Eu não vou fazer isso, mas eu gostaria de deixar isso crystal clear aí para vocês. Beleza, galera? E agora, baseado nisso, o que eu vou fazer? Eu vou colocar aqui um Private Amount, eu vou colocar um Private Order ID e um Private Status aqui para mim, e vou criar o meu construtor, onde eu vou receber o Transaction Props, onde ele vai dar esses caras aqui, ó, Order ID e o Status.

**[04:59]** E olha só que interessante, o VS Code já se tocou, né? Se o Status não tiver nada, ele é Pending aqui para a gente, legal? Show de bola, galera? E baseado nisso então, o que nós podemos fazer? No próximo vídeo, eu quero terminar algumas validaçõezinhas básicas, colocar alguns métodos que a gente vai utilizar nessa Transaction, para a gente continuar e já ir para os próximos passos, legal? Então é isso aí, galera, um grande abraço e até o nosso próximo vídeo.

---

← [Finalizando Facade e Factory](../m06-modulo-clientadm/f323-m06-a09-finalizando-facade-e-factory.md) · [Finalizando criação da entidade](../m07-pagamento/f323-m07-a02-finalizando-criacao-da-entidade.md) →
