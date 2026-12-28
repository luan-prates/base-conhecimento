---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura hexagonal"
modulo: "Arquitetura Hexagonal na Prática"
aula: 24
titulo: "Finalizando implementação do getProduct"
duracao: "10:41"
status: transcrita
conteudo_id: 7017
video_id: "6f3dd19a-73a3-4c1a-a046-b99fcb17119a"
temas: []
---

# Finalizando implementação do getProduct

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura hexagonal](../f321-arquitetura-hexagonal.md) › [Arquitetura Hexagonal na Prática](f321-m02-arquitetura-hexagonal-na-pratica.md)

← [Iniciando implementação dos handlers](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a23-iniciando-implementacao-dos-handlers.md) · [Executando webserver](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a25-executando-webserver.md) →

## Transcrição

**[00:00]** Bom pessoal, como eu prometi aqui pra vocês, o negócio é o seguinte, a partir de agora a gente vai ter que implementar algo que fique mais fácil aqui pra gente lidar com o resultado da operação em JSON, principalmente porque esse JSON pode estar correto, pode estar errado, então a gente vai trabalhar com carinho aqui pra facilitar um pouquinho a nossa vida. Maravilha? E qual que vai ser no final das contas esse cara? A gente vai chamar esse cara aqui de ErrorJSON, então vamos lá, ErrorJSON aqui pra mim, e esse ErrorJSON, o que vai ser no final das contas? Vai ser uma função, eu vou chamar ele aqui de JSONError, onde ele vai receber uma mensagem em string e ele vai retornar o resultado num slice de bytes, que é o formato padrão quando a gente está retornando um JSON.

**[00:55]** Maravilha? Então eu vou fazer o seguinte, olha só que interessante, eu vou colocar Error, dois pontos igual, e isso aqui é bem legal pessoal, essa facilidade que o Go nos dá, eu estou criando uma struct em tempo real, porque eu não vou precisar reusá-la, então eu já estou criando aqui direto na variável, e eu vou falar que eu tenho uma message, legal, que vai ser do formato string, e que ela vai ser um JSON, dois pontos aqui, message, pra mim, legal? E aqui eu já vou popular essa nossa mensagem, que vai ser essa msg aqui, legal? Então agora que eu tenho a minha mensagem, eu tenho a minha variável de Error aqui, deixa eu colocar, Error, aqui, o que eu vou fazer? Eu vou simplesmente converter esse cara pra JSON, então eu vou colocar R,Error, aqui, e eu vou colocar dois pontos igual a json.marshall, onde eu converto esse cara pra JSON, então eu vou pegar esse Error aqui, e aqui eu vou fazer aquele nosso if maroto, aqui pra gente conseguir trabalhar, tá?

**[02:03]** Ou seja, esse R de result, no final das contas, eu vou retornar assim, return um byte, e esse byte vai ser Error.Error aqui pra gente, legal? Caso contrário, eu vou retornar o meu result aqui pra mim. Por que que eu tô fazendo isso no final das contas, tá? Porque dessa forma vai ficar muito, mas muito mais fácil mesmo, eu conseguir trabalhar com as minhas informações, tá? Eu vou criar um teste aqui, somente pra ficar um pouco mais fácil, tá? Eu vou colocar aqui, Error.json.test aqui pra mim, e nesse Error.json.test eu tenho que estar dentro do mesmo pacote, porque ele é uma função aqui não exportada, então não tem problema eu trabalhar com ele nesse formato, então eu vou colocar aqui, Punch.test.handler aqui pra gente, Test.makeProductHandler, não, Test.handlers, aqui, Test.handler.json.error aqui pra gente.

**[03:24]** Show. O que que eu vou fazer? Eu vou fazer uma mensagem chamada de Hello.json aqui pra mim, e o result aqui vai ser json.error onde eu vou passar essa mensagem. O que que eu espero agora aqui pra mim, Require.equal, aqui pra mim o que que eu espero? Eu espero um slice de byte, que ele me retorne da seguinte forma agora aqui, ele vai me retornar, vou descrever nesse formato, calma aí, aqui, aqui, ele vai escrever assim pra mim, Message, dois pontos, aí ele vai colocar o resultado da mensagem aqui pra mim, que vai ser o Hello.json aqui pra mim, dessa forma.

**[04:30]** É assim o meu expected, e é assim que eu quero o meu result. Então no final das contas é, quando eu passar uma string ele vai retornar a minha string escrita o message e o valor da string que eu coloquei aqui. Vamos botar um cara pra rodar aqui pra ver se esse cara funciona, talvez ele vá dar um erro aqui porque esse cara aqui, esse nosso product.go, deixa eu colocar um underline aqui por enquanto, só pra gente conseguir testar esse cara aqui. Ah, ele falou que não é igual o meu resultado querido, alguma coisa eu tô fazendo de diferente, e o problema de tudo isso é que eu não sei o que veio de diferente porque ele tá retornando como bytes.

**[05:17]** Então vamos fazer o seguinte, hellojson, ele retorna um byte, nesse formato que é o message, etc, etc, etc. Eu vou fazer o seguinte, deixa eu colocar, converter isso aqui pra string, eu vou converter esse cara aqui pra string só pra gente ver qual que é o tipo de erro que tá rolando aqui de diferença. Ah, um é letra maiúscula e outro é letra minúscula, é meu querido. Vamos ver aqui, json message, message com letra minúscula, o atual ele tá retornando um message com letra maiúscula, que estranho, porque aqui eu coloquei a minha tag com letra minúscula, que estranho, mensou um message.

**[06:16]** Ah, faltou as aspas, olha só galera, como é que testa é importante, né? Vamos ver como é que vai rolar agora aqui. Agora passou. Show de bola, agora que a gente tem esse cara aqui passado, já deu pra vocês pegarem a gente consegue trabalhar com a nossa querida resposta, nós vamos fazer o seguinte, né? Então eu vou voltar aqui pra product agora, product, a gente tava precisando. Bom, já que não deu status not found, eu vou agora converter esse cara aqui pro json, eu vou colocar json.new encoder w, que vai ser o meu, minha resposta final, ponto, encode o meu product aqui pra mim, legal?

**[07:07]** E agora, simplesmente, eu vou fazer o seguinte, tá? Eu vou colocar o error w.write aqui pra gente, eu vou colocar o write header no final das contas, né? Na realidade eu vou colocar esse cara aqui dessa forma, e esse cara aqui eu vou colocar status internal server error, que é o erro 500, tá? Não sei se você percebeu, por enquanto, a gente ainda não tá trabalhando com aquele camarada que a gente viu, que a gente criou o error json e etc, e tudo mais, mas isso logo logo vai acabar, a gente vai precisar utilizar nas nossas próximas implementações.

**[08:03]** Então, de forma geral, o nosso get product aqui tá ok. O que eu vou fazer aqui agora vai ser o seguinte, eu vou fazer o seguinte, olha só, eu vou criar aqui o seguinte, mate product handlers aqui pra mim, onde eu vou passar o r, o n e o w.service, legal? E agora eu vou colocar o seguinte, http.handle barra e o r aqui pra gente. Agora em tese o nosso webserver está feito, galera, tá? Nosso webserver em tese tá rodando aqui pra gente.

**[08:51]** No nosso próximo vídeo, a gente vai tentar verificar se tá tudo funcionando aí com nosso webserver, se deu tudo certo, se a gente tá conseguindo ter a resposta aqui do nosso produto e tudo mais, mas basicamente é essa pegada aqui. Esse error json a gente vai usar logo logo, então basicamente eu tô pegando o meu produto, convertendo ele pra json e retornando aqui pro nosso camarada aqui pra gente, legal? Uma dúvida que muita gente tem, tá, antes de a gente encerrar é, qual que é a diferença de eu utilizar o marshall, unmarshall pro new encoder? Quando você tá trabalhando com o marshall e o unmarshall, o que que ele faz?

**[09:36]** Ele pega aquele resultado e joga numa variável, ok? Quando a gente tá trabalhando com o new encoder, encode, ele já pega aquele resultado e já manda ver a resposta pra esse cara, tá? Então é basicamente isso que a gente tem de diferença nesse nosso caso aqui, tá? Então ele já tá pegando esse encode e já tá encodando isso aqui e retornando aqui pro nosso writer, que é o que é a nossa função de response aqui, tá? Só pra você não entender, se não ficou claro essa parte aqui pra você, tá? Então a gente tá encodando pra json e já retornando aqui pro usuário final através dessa variável w.

**[10:25]** Tudo que eu escrever na w é o que vai pro usuário final, e se tiver erro a gente retorna o interno server. Basicamente é isso, meu povo! E no próximo vídeo a gente vai aprofundar e fazer alguns testezinhos aqui pra gente brincar. Maravilha?

---

← [Iniciando implementação dos handlers](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a23-iniciando-implementacao-dos-handlers.md) · [Executando webserver](../m02-arquitetura-hexagonal-na-pratica/f321-m02-a25-executando-webserver.md) →
