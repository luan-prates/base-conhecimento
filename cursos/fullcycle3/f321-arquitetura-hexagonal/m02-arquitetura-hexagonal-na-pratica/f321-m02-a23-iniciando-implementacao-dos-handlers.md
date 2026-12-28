---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 23
titulo: "Iniciando implementação dos handlers"
duracao: "08:18"
status: transcrita
conteudo_id: 7016
video_id: "c34ecafb-8edd-4a48-82ca-7410b8102da7"
temas: []
---

# Iniciando implementação dos handlers

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Criando servidor web](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a22-criando-servidor-web.md) · [Finalizando implementação do getProduct](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a24-finalizando-implementacao-do-getproduct.md) →

## Transcrição

**[00:00]** Bom pessoal, seguinte, agora que a gente já tem o nosso web server modelado aqui, o que que a gente vai fazer? A gente vai criar os nossos handlers, tá? Então vou criar uma pasta aqui chamada de handler e nesse nosso handler eu vou criar um arquivinho aqui chamado de product, tá? Que vai ser o nosso product handler no final das contas aqui pra gente, legal? Agora o que que a gente vai fazer nesse cara? Esse cara aqui vai ser como se fossem os nossos controllers, se você tá bem acostumado aí com seus controllers nos seus frameworks, MVC e etc, basicamente esse cara recebe a requisição, executa a requisição pro que a gente tá fazendo. Então no final das contas a gente vai criar um método chamado makeProductHandlers, legal?

**[00:52]** Onde eu vou receber o nosso router, vou receber o nosso querido Negroni, aqui também, e vou receber o nosso service, product service interface. Com isso aqui a gente já é capaz basicamente de começar a organizar os nossos handlers. Como é que funciona isso? Basicamente vai funcionar da seguinte forma. Eu vou colocar assim, r.random, aqui, e aqui eu vou colocar assim, barra product, barra id, legal? Então com isso toda vez que eu passar um produto, barra o id daquele produto, o que que vai acontecer? Ele vai seguir uma regra ali pra gente fazer.

**[01:37]** Dentro disso a gente vai utilizar o Negroni pra pegar o quê? Pra pegar e envolver o que tem que ser executado na hora que alguém acessar esse cara. Então eu vou colocar N, aqui eu vou colocar N na realidade, pra ficar melhor pra gente. Então aqui eu vou colocar N.if, e agora eu vou passar os meus handlers aqui que eu preciso. E no final das contas vai ser Negroni.rep, e agora eu vou colocar getProduct, que é uma função que a gente não tem ainda pronto aqui pra gente, vírgula, ponto, methods, e aqui eu vou falar que a gente tem o método get e options, legal?

**[02:29]** Então galera, o que que eu tô fazendo aqui no final das contas? Eu tô falando o seguinte, toda vez que alguém acessar barra product, barra id, ele vai executar o getProduct aqui pra gente, que vai ser uma função que a gente vai criar. Quando a gente trabalhar com esse getProduct, ele vai receber o nosso service. Mas o que que é esse rep? Se você se lembrar bem, quando a gente criou também o Negroni, a gente colocou um newlogger no meio dessa história. Então tudo que a gente for trabalhar com o Negroni, ele vai trabalhar como se fosse um middleware no meio dessa história, e aí ele vai conseguir aplicar tudo que está acontecendo ali pra gente, tá? Então essa que é a nossa ideia principal. Como que eu crio aqui esse nosso product?

**[03:15]** Basicamente ele é bem simples, de forma geral, mas a gente vai ter que fazer alguns artifícios aqui pra ficar melhor tudo isso que a gente tá trabalhando. Então eu vou fazer o seguinte, meu povo, eu vou criar uma função chamada func getProduct, já até adivinha o que estava faltando nessa função. Essa função recebe um service, que é um product service interface, e ele vai retornar aqui pra gente um HTTP handler, tá? E esse HTTP handler é o camarada que a gente vai precisar. Então primeiramente o que a gente precisa fazer aqui é setar qual é o header que a gente vai trabalhar. A gente vai trabalhar no formato de API, então a gente vai retornar um JSON. Então eu vou colocar, ah, outra coisa que eu já estava esquecendo aqui, quando esse cara for retornar um HTTP handler, a gente precisa criar um objeto HTTP handler pra retornar esse cara.

**[04:17]** Então pra isso a gente pode fazer o seguinte, olha, presta atenção, é a forma mais simples na minha opinião. HTTP.HandlerFunc, legal, e aqui a gente recebe uma função que tem um write, ou seja, aquele cara que vai escrever como resultado, vai ser como se fosse o nosso response, tá? Então vou colocar HTTP.ResponseWriter, e a gente tem aqui o nosso request, que é o do cara que tem a requisição que a gente tá recebendo no final das contas aqui. Então no final das contas a gente sempre vai retornar isso aqui, a gente vai retornar um HTTP handler que vai executar essa função.

**[05:06]** Essa função aqui recebe o writer, que é o camarada que escreve o resultado final pro usuário, e o request que pega todos os cabeçalhos da requisição que a pessoa fez. E uma vez que a gente tem esse cabeçalho, o que a gente pode fazer? Eu já vou fazer o seguinte, de cara pro meu cabeçalho, eu já vou preparar ele falando que ele é um application.json, tá? Então eu já vou dar aqui um content, traço type aqui pra mim, content type, e aqui eu vou colocar um application.json. Então isso aqui de cara já vai me ajudar a, quando eu retornar o usuário final, ele já vai saber que a gente quer um application.json.

**[05:55]** Agora eu quero pegar todas as variáveis que foram passadas ali pra gente na nossa request. Então eu vou colocar assim, vars, dois pontos, igual a mux.vars, e aqui eu vou passar a minha rdrequest. Então eu vou pegar da requisição todas as variáveis que foram passadas. E agora eu vou pegar a variável id, então eu vou colocar vars id, que é esse id que eu tô querendo pegar. Então com isso aqui, ele parceia e ele pega certinho o que a gente tá precisando nesse momento. Legal? Agora, a parte mais bacana de tudo, é que agora eu posso utilizar o meu serviço pra pegar o meu resultado.

**[06:42]** Então olha só que interessante, eu vou colocar product, virgula, erro, e eu vou colocar service.get, e eu vou passar o id aqui pra esse cara. Se a gente tiver um erro, a gente tem que retornar um erro pro usuário, né? Isso eu não tenho o que fazer. Então eu vou colocar w.rightheader, e eu vou colocar http.status not found, cadê? Not found aqui pro cara. E daí eu já dou um return. Por que que eu tô fazendo isso? Porque se passar um id que não existe, ele vai retornar o erro aqui, e uma vez que não existe esse id, ele retorna um 404 ali pro usuário final.

**[07:32]** Caso contrário, a gente tem o nosso product aqui na mão. O que que eu quero fazer agora? Esse product que a gente tem, eu tenho que transformar esse cara pra json, legal? Por que que eu preciso transformar esse cara pra json? Pra que o resultado que a gente traz, que a gente traga pro cara, seja um json aí no final das contas, tá? Então o que que eu quero combinar com você agora? No nosso próximo vídeo, eu vou partir daqui pra gente criar um arquivinho, tá? Pra gerenciar essa transformação em json, pra facilitar a nossa vida, porque a gente vai implementar várias funções dessas aí, conforme a gente for trabalhando. Maravilha? Então, vamos nessa pro nosso próximo vídeo aí!

---

← [Criando servidor web](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a22-criando-servidor-web.md) · [Finalizando implementação do getProduct](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a24-finalizando-implementacao-do-getproduct.md) →
