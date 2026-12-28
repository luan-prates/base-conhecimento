---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 18
titulo: "Criando Adaptador CLI"
duracao: "10:37"
status: transcrita
conteudo_id: 7010
video_id: "4e8f4588-674c-46f9-b5f9-4ce4b66db827"
temas: []
---

# Criando Adaptador CLI

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Considerações sobre adapters](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a17-consideracoes-sobre-adapters.md) · [Testando CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a19-testando-cli.md) →

## Transcrição

**[00:00]** Bom pessoal, agora já que a gente fez o nosso primeiro adaptador aqui, utilizando o nosso adaptador DB, a gente vai fazer algo diferente agora. Nós vamos tratar do lado esquerdo da arquitetura hexagonal. A gente mexeu com o lado direito, que é para conseguir fazer a gente conseguir trabalhar ali com o banco de dados, mas agora como que eu executo essa operação? E é por conta disso que a gente vai criar um outro adaptador, e esse adaptador vai ser um CLI, um Command Line Interface, e quando eu rodar determinado comando, o que vai acontecer? A gente vai conseguir executar essas operações que a gente está querendo em relação ao produto.

**[00:46]** Então, vamos lá fazer isso aqui. Então a primeira coisa que eu vou fazer, eu vou criar uma nova pastinha aqui para mim chamada de CLI, é isso mesmo. Nessa pastinha aqui de CLI, a gente vai criar o nosso programa, tanto que a gente está querendo. Então, no CLI eu vou criar uma pastinha aqui chamada também de Product, porque a gente vai tratar dos comandos de Product aqui no final das contas, e no nosso comando de Product, o que nós faremos aqui no final das contas? A gente vai criar uma função aqui chamada de Run, e essa função Run vai receber alguns parâmetros. E esses parâmetros aqui, quando utilizados, a gente vai conseguir trabalhar da forma que a gente quiser.

**[01:35]** Então, vamos fazer essa parada. Primeiro parâmetro que a gente vai trabalhar, a gente vai trabalhar com o Product Service que a gente vai trabalhar, mas obviamente a gente vai trabalhar com a interface dele para a gente conseguir deixar isso também bem desacoplado, assim essa nossa classe não depende diretamente também do nosso Service aqui no nosso caso. Outro comando que a gente vai trabalhar aqui agora vai ser a Action, qual é a ação que a gente vai querer executar, e em qual produto ID que a gente vai querer executar, deixa eu esconder isso aqui para sobrar um pouco mais de espaço, aí se eu quiser também, eu posso passar o Product Name que eu vou querer trabalhar, vai ser uma String, e eu posso colocar aqui também o Product, Product não, só o Price que a gente vai trabalhar também, que vai ser o nosso float aqui, 64.

**[02:36]** E qual que é o retorno disso no final das contas? O nosso retorno, eu vou retornar uma String, você já vai entender porquê, ou um erro, o resultado da String vai ser o resultado que a gente vai trabalhar lá no Command Line Interface. Galera, olha só que interessante que é para a gente conseguir fazer algo que de certa forma é simples, porque a gente vai conseguir rodar essa nossa função, e essa função ela vai nos ajudar dentro desse processo. Obviamente eu poderia chamar o nome dela de Run Product ou qualquer outra coisa, porque a gente poderia ter outros caras que a gente poderia trabalhar, mas de qualquer forma vamos trabalhar dessa forma, a gente só vai ter um produto, é um exemplo mesmo que a gente está criando. Então, para facilitar a nossa vida, eu vou fazer o seguinte, eu vou criar aqui um Vial Result, e vou deixar esse Vial Result em branco.

**[03:28]** E agora a gente vai fazer o que muita gente adora fazer no final das contas, que é criar um Switch Case aqui para a gente, onde esse Switch vai basear na nossa ação. Então eu vou colocar assim, caso o cara escolher Create aqui para a gente, simplesmente eu vou colocar Product e o Error, dois pontos iguais a Service.create, e agora eu vou passar o meu Product Name e o meu Price, que a gente trabalhou aqui, e eu vou fazer aquele if maroto aqui se a gente tiver algum problema. Se a gente tiver esse problema, o que a gente vai fazer no final das contas? Eu vou retornar o Result aqui para o cara e o Error.

**[04:22]** Por enquanto o nosso Result está em branco, e agora a gente vai mudar o valor do Result aqui para a gente. Como vai ser o nosso Result caso o negócio tenha dado certo? Eu vou colocar um fmt, ponto, e eu vou colocar assim para ficar mais fácil, um sprintf, eu vou colocar assim, Product ID, e eu vou colocar assim para ficar um pouco mais fácil para a gente ver, o Product ID, um s, porque é uma string que eu vou querer mostrar, with the name, e também é esse cara aqui, legal, has been created with the price, with price, e agora eu vou passar o preço que ele vai trabalhar aqui, deixa eu colocar, está meio grande, mas depois a gente ajusta, with price, d, eu vou colocar um f, porque é o nosso float, and status, f, aqui para a gente, e agora eu coloco Product.getID, aí eu vou colocar Product.getName, aí eu vou também trabalhar com Product.getPrice e Product.getStatus, deixa eu dar um enter aqui, vai ficar melhor para a gente colocar, Product.getPrice e Product.getStatus,

**[06:08]** aqui para a gente. E agora com isso, com esse cara aqui, a gente já tem a nossa primeira operação, e essa primeira operação, se você perceber, é bem simples no final das contas, porque a gente tem somente um case que a gente está trabalhando. E agora a gente vai para o nosso segundo case aqui, que é o nosso case querido, caso a gente escolha o cara para fazer um enable no nosso produto, e aqui basicamente a gente vai fazer o mesmo esquema, e a gente vai trabalhar, mas aqui ao invés de ser um Product normal, a gente vai dar praticamente um Product.get, e a gente vai precisar pegar o produto para a gente saber qual que é, e aqui eu vou passar o ProductID, uma vez que eu tenho esse nosso ProductID aqui com a gente, o que a gente vai fazer?

**[07:02]** Eu vou pegar um resultado e um erro, e eu vou falar service.enable, e eu vou passar aqui o meu product que eu estava precisando, e depois novamente eu vou retornar esse nosso querido erro aqui para a gente, e agora eu vou ter o nosso result novamente, onde eu vou colocar result é igual a fmt.sprintf, e eu vou colocar o product s has been enabled. E agora simplesmente eu vou colocar o product.getName, e esse é o result, deixa eu só ver uma coisa, a gente pega o resultado e etc, eu acho que essa aqui é a parada mesmo, eu pego o rest, o retorno, o result, é isso mesmo, lembrei, aqui não é o product, aqui é o resultado do produto que a gente estava querendo pegar, no caso aqui, esse resultado é o resultado que o enable retorna aqui para a gente.

**[08:22]** Show de bola, agora que a gente tem o enable, a gente vai ter o disable também, e eu acho que está bem simples fazer esse cara, depois você fica na liberdade para refatorar, a gente não vai focar em refatoração aqui, vou colocar disable aqui para a gente, aqui eu vou mudar para disable também aqui para a gente, e aqui eu vou colocar disable, show de bola, está feito o nosso disable, e agora quando eu quero apenas pegar a ação do nosso produto, ou seja, quando eu passo apenas o produto, eu quero pegar esse produto para a gente, então agora a coisa ficou um pouco mais fácil inclusive, que eu vou usar como um default, o default vai ser o seguinte, eu vou pegar o produto, e o error aqui para mim, eu vou colocar isso aqui como resultado, e agora eu vou simplesmente aqui agora, e esse cara aqui, para a gente não se matar e escrever uma linha muito grande, eu tenho essa linha colocada aqui para mim, senão a gente vai se matar para escrever um texto muito longo, e é esse texto aqui, eu vou colocar que o produto id é esse, o nome é esse, o price é esse, o status é esse, com esses valores aqui para a gente, basicamente é isso que nós temos meu povo, e em tese, agora que a gente tem o switch, perceba que a gente tem a variável result aqui no final, quando era erro, o result era em branco e retornava

**[10:04]** o erro, agora que não é erro, o que a gente vai fazer, eu simplesmente vou retornar o nosso result, e como não tem erro, o resultado é em branco, e agora a gente simplesmente terminou esse cara aqui, o que nós vamos fazer aqui no próximo vídeo, a gente vai testar esse camarada, e quando a gente testa, vai nos ajudar bastante toda essa parada, maravilha? Então vamos lá, vamos para o próximo vídeo testar tudo isso.

---

← [Considerações sobre adapters](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a17-consideracoes-sobre-adapters.md) · [Testando CLI](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a19-testando-cli.md) →
