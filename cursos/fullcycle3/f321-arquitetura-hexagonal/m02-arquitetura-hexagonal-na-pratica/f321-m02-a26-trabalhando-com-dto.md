---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 26
titulo: "Trabalhando com DTO"
duracao: "07:49"
status: transcrita
conteudo_id: 7019
video_id: "00b7c735-ea4b-4be9-aaa9-6ab40656b396"
temas: []
---

# Trabalhando com DTO

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Executando webserver](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a25-executando-webserver.md) · [Criando Handler Create](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a27-criando-handler-create.md) →

## Transcrição

**[00:00]** Bom pessoal, é o seguinte, agora a gente vai para uma parte bem interessante aqui para a gente fazer a nossa implementação. Como assim Wesley? Por que essa parte é bem interessante? Porque até agora a gente pegou aqui, a gente deu um GetProduct, mas como que a gente consegue criar um novo produto? Opa, criar o produto vai ser mais ou menos a mesma coisa. Eu pego os dados da requisição, insiro no meu serviço e daí do meu serviço ele segue o barco, vamos dizer assim. Mas o que acontece, galera? Isso aí é um ponto, é um conceito bem importante que você pode utilizar ou não utilizar. Eu vou utilizar aqui como exemplo pra você.

**[00:45]** O grande ponto é que uma coisa é o dado que está vindo diretamente do servidor. Outra coisa são as informações que estão ali sendo passadas para o nosso serviço. Como que eu consigo converter os dados que estão vindo do servidor para deixar eles prontinhos para irem para o meu serviço? Às vezes os dados e os campos que estão vindo do servidor são totalmente diferentes dos campos que a gente utiliza no serviço. Às vezes a gente tem que passar uma validação inclusive, uma pré-validação para não vir já besteira e a gente nem querer mandar essa parada para dentro, vamos dizer assim, para que ele tente persistir os dados e passar pela validação do domínio e tudo mais. E é por isso que a gente tem algo que a gente chama de DTO, que é Data Transfer Object, que é basicamente um tipo de objeto que você cria para fazer a transferência de dados de uma camada para outra. Então, para eu não ter que passar os dados exatamente como eles estão chegando da web direto para o meu serviço, eu crio um objeto intermediário no meio dessa história e esse objeto vai nos ajudar a dar uma filtrada nessas informações e mandar essas informações para o nosso serviço.

**[02:03]** Então, para isso, o que eu vou fazer aqui? Você já vai entender como que a gente vai trabalhar. Aqui nos adapters, eu vou criar o DTO nos adapters mesmo, os que não tem problema. Poderia ser até dentro de web, mas como eles podem ser reutilizáveis em algum outro aspecto, eu vou criar ele solto aqui mesmo. E eu vou criar um DTO para Product, eu vou colocar aqui Product aqui para mim. Como é que vai funcionar essa história do nosso DTO para Product? Vai funcionar da seguinte forma aqui. Eu vou criar um objeto da forma como eu estou trabalhando, então vou criar um Product aqui para mim, com uma struct, e com o que eu quero que esses dados estejam lá, estejam bonitinhos. Então, eu quero que ele tenha um ID, que seja uma string, eu quero que ele tenha um name, que vai ser uma string, eu quero que ele tenha um price, que vai ser um float64.

**[02:59]** Perceba galera, isso não é uma entidade, isso aqui é apenas um objeto anêmico que ele vai fazer algumas validações e vai nos ajudar a trabalhar. Então, vou colocar status, eu vou colocar igual a string, e eu vou colocar o formato em JSON, de como que ele tem que pegar a informação. Então, vou colocar aqui JSON, JSON name, JSON price, opa, JSON status. Então, lembre-se galera, isso aqui não é uma entidade, é algo bem anêmico pra gente conseguir trabalhar. Agora, o que eu vou fazer? Eu vou criar uma função, aqui pra gente, chamado de bind. O bind vai ser algo que a gente vai conseguir pegar os dados desse DTO e grudar esses dados com o nosso Product. Ou seja, eu recebi os dados da internet, no meu controller, e eu quero pegar esses dados e grudar e fazer com que esses dados sejam transferíveis para a minha entidade Product, legal?

**[04:10]** Então, olha só que interessante, eu vou retornar agora aqui um Product mesmo, legal? Mas não esse Product, um Application Product, e ele tem que retornar aqui pra mim um Application.Product ou um erro, caso os dados venham muito errados aqui pra gente. E aqui, eu simplesmente vou fazer um bind, ou seja, eu vou pegar o ID do que eu tô recebendo e botar no ID do produto, o ID que tá no name e botar no produto, e assim que vai. Ou seja, eu faço transferência de um objeto de um lugar para o outro, legal? Então, eu vou fazer um if aqui, if p.id for diferente de vazio, eu vou falar aqui product.id é igual a p.id, legal?

**[05:02]** Por quê? Porque isso pra mim é importante no final das contas, porque se esse produto já tiver um valor, eu nem vou querer atribuir, mas como ele não tem um valor, eu vou falar aqui o meu Product id é igual ao produto que está sendo passado pelo DTO. Isso, normalmente, vai ajudar a gente, sei lá, pra fazer um update, né? A gente só faz update numa informação quando a gente tem um ID, se não tem um ID, normalmente a gente cria, tá? E aqui eu vou fazer o que? Um product.name é igual a p.name, vou falar aqui um product.price é igual a p.price, vou falar aqui um product.status é igual a p.status, e também eu vou fazer uma validação agora do meu produto, né? Pra ver se esses dados estão válidos, então vou colocar product.isvalid, legal? Se esse cara não tiver válido, o que que eu vou fazer? Eu vou retornar aqui, basicamente, na realidade, um produto em branco, né? Um application.product em branco, e o erro. Caso esse cara aqui não esteja... é isso, eu vou retornar um product em branco aqui. E por que que ele tá bravo aqui comigo, esse camarada? Eu vou retornar um produto... ah, tá, eu vou retornar a referência desse cara.

**[06:40]** Tô de bola. Então, com isso, pessoal, na hora que eu recebo os dados da internet, que vem pelo formulário ou qualquer coisa, um método post, a gente vai receber esses dados, eu vou colocar esses dados dentro desse product, legal? E daí eu vou passar pra gente um product da nossa entidade e ele vai fazer o bind pra gente. Se tiver tudo validado, tá ok. Então perceba que isso aí é uma forma mais segura de a gente controlar os dados que tá vindo lá de fora aí pra gente. Maravilha? Então, tá feito aqui o nosso querido DTO. Agora, o que que a gente vai fazer no nosso próximo vídeo? No próximo vídeo, nós vamos criar um outro handler aqui pra gente poder criar um novo produto. E aí, finalmente, na hora que a gente vai criar um produto, a gente vai ter que ter o DTO e a gente vai utilizar aquele erro JSON que a gente criou pra quê? Para que, caso tenha algum erro ali nos dados que estão vindo, a gente retorna e fala qual é o tipo de problema que a gente está trazendo.

**[07:43]** Maravilha? Então, é isso aí. Até o nosso próximo vídeo.

---

← [Executando webserver](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a25-executando-webserver.md) · [Criando Handler Create](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a27-criando-handler-create.md) →
