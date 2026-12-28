---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "EDA - Event Driven Architecture"
modulo: "Ajustando arquitetura"
aula: 6
titulo: "Criando CreatClient Handler"
duracao: "05:49"
status: transcrita
conteudo_id: 10546
video_id: "9aaa23d6-d159-4fdc-acb6-18f9a1e4fa45"
temas: []
---

# Criando CreatClient Handler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [EDA - Event Driven Architecture](../f325-eda-event-driven-architecture.md) › [Ajustando arquitetura](f325-m04-ajustando-arquitetura.md)

← [Iniciando criação de dependências](../m04-ajustando-arquitetura/f325-m04-a05-iniciando-criacao-de-dependencias.md) · [Criando handlers de account e transaction](../m04-ajustando-arquitetura/f325-m04-a07-criando-handlers-de-account-e-transaction.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente parou aqui nesse ponto, ou seja, nós criamos os nossos objetos, os nossos use cases, porém a gente não consegue mais avançar para criar o nosso web server, porque nós precisamos dos nossos handlers. Então o que eu vou fazer? Eu vou aqui na parte interna, eu vou criar uma pasta aqui para mim chamada web, e dentro dessa pasta web, o que eu vou fazer? Eu vou criar um arquivo chamado de clienthandler.go. Esse clienthandler.go, o que ele vai fazer? Ele vai ser um cara que vai conseguir ser esse handler que a gente precisa para funcionar com HTTP.

**[00:52]** Então o que eu vou fazer? Olha só. Eu vou fazer o seguinte, eu vou criar um type aqui chamado de webClientHandler, que vai ser uma struct, e esse cara para funcionar, ele vai precisar ter o nosso createClientUseCase, ou seja, a dependência para esse handler funcionar é o nosso use case. Então eu vou colocar assim, createClientUseCase, que vai ser um client, um create, quer dizer, um createClient ponto o nosso createClientUseCase aqui para a gente. E agora eu vou criar aquele método construtor, onde nós simplesmente instanciamos esse cara aqui.

**[01:41]** E agora, simplesmente, a gente vai criar o nosso handler. Como é que vai funcionar o nosso handler? Ele vai ser uma função desse cara aqui, do nosso webClientHandler, legal? Onde ele vai ter um método chamado createClient, onde esse método vai receber um request, quer dizer, um response, um HTTP response writer, e um HTTP ponto request aqui para a gente. E agora é aqui que a gente vai fazer a nossa mágica, por quê? Porque aqui a gente vai receber a resposta e a gente vai criar um DTO, que é o nosso método createClientUseCase input DTO, legal?

**[02:35]** E a gente vai pegar os dados que vêm do nosso request e vai parciar ele para JSON para colocar nesse nosso DTO. Caso aconteça algum erro, a gente dá um bad request para esse cara aqui. Show de bola? Agora caso não tenha um erro, o que nós vamos fazer? Nós vamos executar o nosso use case. Então nesse caso aqui, eu vou dar um output, erro, e vou executar. Caso a gente tenha um erro, dá um internal server error para o cara. E agora a gente vai responder, a gente vai falar que a gente precisa dar um application.json, o content type, e retornar o resultado. Então vamos lá, eu vou colocar o header como application.json, status created aqui para esse cara, legal?

**[03:29]** E antes disso eu vou falar o seguinte, error dois pontos igual a, quer dizer, error igual a jsonEncoder, aqui, e eu estou encodando o nosso output, entendeu o que a gente está fazendo? E agora que a gente encodou esse nosso output, eu vou até colocar esse cara aqui, esse cara aqui, que vai ser o responsável por fazer a resposta que a gente está querendo. Então eu vou colocar assim, se tiver algum erro, a gente vai retornar um internal server error, caso contrário, o que a gente vai fazer? A gente vai dar um status created aqui para esse camarada, legal? Então no final do dia, é isso que a gente precisava, tá?

**[04:15]** Uma outra coisa que eu poderia fazer aqui nesse nosso caso também, é o seguinte, caso esse cara também não seja diferente do vazio, caso esse cara não seja agora também diferente do vazio, eu poderia colocar um write aqui para ele, e nesse write aqui, adivinha que eu posso passar? O resultado desse cara aqui para mim também, entendeu? Então isso aqui eu poderia fazer sem nenhum problema aqui para a gente, tá? Então esse aí é um ponto importante, porque esse encode, no final das contas, ele pega aquele resultado e acaba encodando aqui para a gente, olha só como é que funciona, tá?

**[05:07]** Essa é a interface do nosso encoder, legal? Bom, pessoal, a gente tem esse cara aqui com status created, então com isso aqui, somente de você olhar isso aqui dessa forma, a gente já consegue criar um novo client, legal? E na hora para criar o novo client, o que nós vamos fazer no final das contas? Nós vamos ter que atachar esse novo handler que a gente criou, lá no nosso main aqui que está trabalhando, mas antes da gente fazer isso, vamos criar todos os handlers e daí a gente termina esse main tudo de uma vez, beleza? Vamos nessa, até o nosso próximo vídeo.

---

← [Iniciando criação de dependências](../m04-ajustando-arquitetura/f325-m04-a05-iniciando-criacao-de-dependencias.md) · [Criando handlers de account e transaction](../m04-ajustando-arquitetura/f325-m04-a07-criando-handlers-de-account-e-transaction.md) →
