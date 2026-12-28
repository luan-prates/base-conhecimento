---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Avançando com testes"
aula: 3
titulo: "Testando Customer"
duracao: "11:47"
status: transcrita
conteudo_id: 7664
video_id: "ed2cb057-7860-4ad0-b920-11bc94243f6d"
temas: []
---

# Testando Customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Avançando com testes](f319-m06-avancando-com-testes.md)

← [Preparando ambiente com testes](../m06-avancando-com-testes/f319-m06-a02-preparando-ambiente-com-testes.md) · [Criando testes de Order](../m06-avancando-com-testes/f319-m06-a04-criando-testes-de-order.md) →

## Transcrição

**[00:00]** Bom, pessoal, agora que a gente já tem toda a nossa estrutura de testes que nós precisávamos aqui, nós vamos iniciar agora, de forma geral, os testes mais básicos do nosso cliente, dessa nossa classe aqui de cliente, para a gente esquentar. Então vamos dar uma olhada aqui. Algumas coisinhas aqui que eu gostaria de fazer já de cara é que tornar essa parada aqui realmente privada, todos esses nossos atributos, para dar mais segurança aqui na nossa classe, mas se você perceber, toda vez que a gente cria classe, ela tem que estourar um erro caso o nome esteja em branco e caso o ID dessa classe ela também esteja em branco.

**[00:46]** Então o que eu vou fazer aqui nesse nosso caso, deixa eu até inverter a ordem aqui para a gente, para ficar um pouco mais legível. Então o que eu vou fazer? Eu vou fazer um teste que caso esse ID não estiver preenchido, ele tem que estourar esse erro aqui para mim. Então esse aqui é o nosso primeiro ponto aqui. Então eu vou mudar aqui, eu vou colocar assim, it should throw error when ID is empty. E aqui o que eu vou fazer? Hoje eu vou dar um expect, olha só que legal, o copilot já me ajudou aqui, mas basicamente é o seguinte, eu vou esperar que toda vez que eu instanciar esse cara com o ID em branco aqui nesse nosso caso, ele vai retornar um erro chamado ID is required.

**[01:42]** Então eu vou colocar aqui, it should throw error when ID is required. E obviamente ele não importou, eu vou dar um contraspaço aqui na minha IDE, vou selecionar aqui essa minha querida classe, ele já vai fazer o import automaticamente aqui para mim. E agora, maravilha, estou feliz, contente, vou rodar o meu teste aqui para ver se ele vai passar. Tem que passar esse camarada. Show de bola, vou aproveitar o embalo já que eu estou testando exatamente esse tipo de validação, e eu vou fazer o mesmo aqui para o nosso name, quando o name é empty, eu vou colocar um ID aqui, 123, vou passar o nome em branco, e ele tem que retornar o erro falando que name is required, então eu vou falar aqui, name is required, então aqui nós temos que passar também o nosso segundo testezinho querido do nosso coração, legal?

**[02:43]** Agora, uma coisa importante que nós temos que testar também, mudar o nome é obviamente aqui bem interessante, mas perceba que ele está validando também, então se eu tentar mudar o nome para em branco, essa parada também tem que dar um erro para a gente de forma geral, legal? Então o que eu vou fazer? Eu vou criar um teste aqui, e eu vou falar, it should change name, então nesse meu caso aqui, eu vou criar aqui um customer, sendo que esse meu new customer é 123 e John, legal?

**[03:39]** Agora eu vou dar um customer change name, legal? customer para Jane, aqui por exemplo, pode ser, e agora eu vou dar um expect nesse camarada aqui para mim, legal? E esse meu expect vai ser da seguinte forma, que customer.name seja Jane, legal? Isso aqui galera, basicamente é o que a gente chama de AAA, que nós temos aqui o arrange, a gente tem aqui o act, e a gente tem aqui o assert, é mais ou menos essa pegada, quando a gente está preparando e organizando aqui os nossos testes, o grande ponto é que eu deixei o name como um atributo privado, e nesse caso aqui, ele vai falhar, pode perceber aqui que ele não está tendo acesso ao name, então se eu rodar aqui você vai perceber que o meu teste vai falhar, porque ele não tem acesso ao name, então nesse nosso caso aqui, o que eu vou fazer, eu vou criar um pegador de name, e o TypeScript tem uma parada muito bacana, então eu vou colocar aqui, por exemplo, eu vou colocar assim, get name, dessa forma, e o que ele vai fazer, ele vai transformar essa propriedade aqui para mim, para eu conseguir retornar o meu nome que eu estou querendo, e agora perceba que .name para mim vai funcionar, então eu vou dar um enter no meu teste, também ele tem que passar, legal?

**[05:17]** Outro cara aqui que eu quero também testar, é para ativar o nosso cliente, legal? Então olha só que interessante, e agora a coisa vai começar a ficar bem bacana, que vai ser o seguinte, para eu ativar um cliente, tem que estar evidente aqui que eu tenho que ter um endereço, se não ele vai retornar para mim, um erro, legal? Então primeira coisa aqui, eu vou colocar assim, should activate customer, legal? Vou apagar esse cara aqui, e eu vou colocar aqui, const customer é igual a new customer com id 1, e eu vou colocar assim, com o nome customer 1, legal?

**[06:13]** Agora o meu cliente, ele precisa ter um endereço, então eu vou colocar aqui, const address é igual a new address aqui para mim, legal? E esse meu address eu vou colocar aqui, street1, o número é 123, eu vou colocar o CEP, vou colocar aqui uma cidade, sei lá, Pirapora, São Paulo, vai, aqui para a gente. E eu vou atribuir o meu customer.address para esse meu endereço, e agora o que eu vou fazer?

**[07:04]** Eu vou dar um customer activate, e eu vou ter que dar um expect, que customer.active ele tem que ser true, porém, o que eu vou fazer? Eu vou criar um método aqui, que vai ficar melhor aqui para a gente, chamado de isActive, então fica um pouco mais claro, então eu vou criar aqui um isActive aqui para a gente, então eu vou dizer o seguinte, se o customer isActive, ele vai falhar, obviamente, porque não existe, então eu vou criar esse camarada aqui, então nesse nosso caso, eu vou criar aqui um isActive, que é um boolean, ele vai retornar o resultado, que se esse cara ele é ativo ou não, e agora eu vou botar esse cara aqui para funcionar, e passou se o meu cara ele é ativo ou não, legal?

**[08:04]** Então isso aí é um ponto assim bem bacana aqui para a gente conseguir trabalhar, legal? Outro cara que eu quero fazer aqui é para desativar um cliente, então eu vou fazer o seguinte, vou copiar, vou colar esse nosso camarada, e vou falar should deactivate o nosso customer, legal? E para desativar o nosso customer, eu não preciso de endereço, eu apenas preciso dar um deactivate, e aqui eu vou esperar que esse cara seja falso aqui para mim, vou dar um teste aqui no meu npm, e passou aqui também o meu camarada, legal?

**[08:57]** E o que eu vou fazer aqui também é, que quando eu vou ativar um cliente, por exemplo, o que vai acontecer? Ele tem que retornar um erro quando ele não tem endereço, só para garantir que ele vai cair nesse if aqui, desse nosso activate, a gente tem que testar essa pegada aqui também, então vou colocar esse cara aqui, legal? E eu vou colocar should throwError when address is undefined, aqui para a gente, e aqui eu vou criar um cliente, não vou ter endereço, vou mandar ativar throwError when address is undefined, should throwError when address is undefined, when you activate a customer.

**[10:05]** Então o que vai acontecer, quando eu der um ativar, ele tem que retornar um erro aqui para mim, legal? Então nesse meu caso, eu acho que fica até mais fácil eu trabalhar dessa forma, eu dou um expect geral já aqui, legal? Nesse meu expect geral, posso passar, falar que isso aqui já tem uma função, legal? Essa função, ele já vai ter um throwError aqui para mim, e esse throwError, ele vai dar esse cara, e esse expect vai ser mais ou menos dessa forma aqui, e eu tiro esse cara daqui, legal?

**[10:53]** Então o que vai acontecer, eu vou criar um cliente, vou ativar e imediatamente ele tem que dar um erro falando que o endereço é mandatório para a gente trabalhar com esse cara. Então eu vou rodar um npmtest aqui, e ele tem que ter passado. Eu acredito que com isso a gente conseguiu cobrir tudo, a gente conseguiu cobrir o deactivate, o activate, o isActive, o changeName, o validate, esses caras vão ser usados aqui por padrão, e a gente já tem aqui a nossa primeira classe testada bonitinha, somente para garantir que nós tenhamos o nosso comportamento padrão, e isso aqui é aquecimento galera, porque a gente tem que fazer a mesma coisa para o nosso order também.

**[11:41]** Maravilha? Então um grande abraço aí para você, tudo de bom, e até o nosso próximo vídeo.

---

← [Preparando ambiente com testes](../m06-avancando-com-testes/f319-m06-a02-preparando-ambiente-com-testes.md) · [Criando testes de Order](../m06-avancando-com-testes/f319-m06-a04-criando-testes-de-order.md) →
