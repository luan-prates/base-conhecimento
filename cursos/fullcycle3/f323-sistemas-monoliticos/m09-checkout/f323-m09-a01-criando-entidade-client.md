---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Checkout"
aula: 1
titulo: "Criando entidade client"
duracao: "04:01"
status: transcrita
conteudo_id: 9102
video_id: "0b3444b9-42f2-4405-af1a-58a81c86ead2"
temas: []
---

# Criando entidade client

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Checkout](f323-m09-checkout.md)

← [Criação de módulo de Invoice](../m08-invoice/f323-m08-a01-criacao-de-modulo-de-invoice.md) · [Implementando product e order](../m09-checkout/f323-m09-a02-implementando-product-e-order.md) →

## Transcrição

**[00:00]** Bom pessoal, e agora a gente vai para o nosso último módulo, aqui no final das contas, que é o nosso módulo de checkout. Uma coisa importante que eu já gostaria de já adiantar para você, é que durante, conforme a gente for percorrer esse módulo de checkout, e que provavelmente você vai perceber que a gente vai utilizar as façades dos outros módulos, a gente vai começar a perceber algumas inconsistências de dados, de um dado não caber no outro, e a gente vai ajustando isso conforme a gente precisa, legal? Então é o seguinte, primeira coisa aqui que eu vou fazer, eu vou criar o nosso módulo de checkout, e dentro de checkout eu vou criar aqui, domain, e dentro de domain eu vou criar minha primeira entidade, que é client.entity.ts, legal?

**[00:56]** O que nós vamos ter aqui de cara? Eu vou criar um type aqui para mim, chamado de client.props, e esse client.props aqui para mim, ele vai ter um id, que pode ser opcional, que é uma string, um name, um email, e um address aqui para mim, como string. Perceba bem que esse address aqui é string, perceba bem. E agora a gente vai fazer o que? Nós vamos criar a nossa querida classe aqui. Então vamos lá, export, default, class, client, extends, o nosso base entity, legal?

**[01:44]** E o nosso aggregate root aqui para a gente, legal? E com isso agora aqui, simplesmente eu posso fazer o seguinte, eu vou colocar um private no nosso name, legal, que vai ser uma string, um private no nosso email, e um private no nosso address, e aqui eu vou ter que ter um construtor recebendo a nossa property aqui, legal? Lembrando sempre que a gente vai dar um super, onde o props.id é o que a gente vai chamar aqui nessa nossa base entity.

**[02:32]** Agora por que ele está dando ruim aqui para a gente? Porque ele está falando aqui que esse cara aqui, ele está, string, vamos dar uma olhada nesse cara aqui, vamos lá no nosso base entity, e esse camarada aqui, ele está recebendo obviamente o nosso tipo de ID. Então isso aí é um ponto importante para a gente se ligar, e a gente tem esse camarada. Então ID, new ID, e aqui eu posso ter um get ID onde eu já retorno o meu ID, tudo bonitinho, legal? Então vamos nessa meu povo, porque a gente tem que botar esse nosso super para funcionar.

**[03:18]** Então lembrando que esse cara aqui no final das contas é do tipo ID, se não vai dar ruim né? Show de bola! E agora aqui eu vou colocar alguns setters apenas, get name, vou colocar um outro setter que é o nosso get email, e vou colocar o nosso get address aqui para a gente. Com isso aqui, eu resolvi o meu client, aqui do meu módulo de checkout, é o suficiente para eu conseguir trabalhar, e no próximo vídeo a gente vai criar ali, a gente tem ordem, a gente tem produtos, a gente tem bastante coisa para trabalhar. Vamos nessa!

---

← [Criação de módulo de Invoice](../m08-invoice/f323-m08-a01-criacao-de-modulo-de-invoice.md) · [Implementando product e order](../m09-checkout/f323-m09-a02-implementando-product-e-order.md) →
