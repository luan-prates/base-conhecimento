---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Gênero"
aula: 4
titulo: "Trabalhando com WireMock"
duracao: "05:22"
status: transcrita
conteudo_id: 12259
video_id: "cae1d67a-e5ba-43f8-acfc-a7dec9002c45"
temas: []
---

# Trabalhando com WireMock

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Gênero](f337-m13-cdc-agregado-de-genero.md)

← [Criando esboço dos testes e2e para o GenreConsumer](../m13-cdc-agregado-de-genero/f337-m13-a03-criando-esboco-dos-testes-e2e-para-o-genreconsumer.md) · [Refatoração do use case SaveGenre](../m13-cdc-agregado-de-genero/f337-m13-a05-refatoracao-do-use-case-savegenre.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso. E bom, continuando o assunto da aula anterior, nós precisamos de alguma forma simular uma chamada HTTP à API do Admin do Catálogo de Vídeos. E pra isso nós vamos utilizar um package muito interessante que nós temos pra .NET, que é o wiremock.net. Nós vamos instalar esse package num projeto de testes end-to-end. E a primeira coisa que nós precisamos fazer é iniciar o nosso servidor local. Então, pra isso, nós vamos utilizar aqui o comando wiremockserver.start, onde nós passamos uma porta, a porta onde vai rodar esse servidor, e nós recebemos aqui uma instância de mockserver, uma instância de wiremockserver, que será utilizada pra nós, de fato, configurarmos as respostas pras nossas requisições, beleza?

**[00:45]** Bom, isso significa que o nosso servidor vai rodar na porta 5555. Então, antes que a gente se esqueça, vamos até o nosso appsettings, do nosso projeto de testes end-to-end, appsettings.end-to-endtest.json, e aqui nós vamos colocar o seguinte, nós teremos aqui uma nova sessão de configuração, que será a sessão HTTP Clients, tá? E aqui nós vamos colocar o Admin Catalog, beleza? E aqui nós vamos colocar, podemos colocar Admin Catalog Base URL. Nós vamos colocar HTTP localhost na porta 5555, que foi a porta que nós configuramos pra o nosso servidor local, nosso servidor mockado, tá?

**[01:33]** Vamos fechar aqui o nosso appsettings, vamos voltar aqui ao nosso primeiro cenário de teste, onde a operação é de criação, e por isso nós estamos salvando o gênero quando nós recebermos uma mensagem com a operação de criação. Nesse caso, o ID que nós recebermos ali na nossa mensagem será utilizado pra nós enviarmos uma requisição, um GET, lá pra API do Admin Catálogo de Vídeos, e nós esperamos que seja retornado o gênero, que inclusive é esse gênero aqui, que nós já criamos. Então, a primeira coisa que nós vamos fazer é serializar esse gênero, tá? Porque nós esperamos aqui que o retorno seja um JSON. Então, o retorno que nós esperamos é exatamente esse daqui. Deixa eu importar o system.txt.json, beleza? Então, o retorno da nossa chamada nós esperamos que seja o gênero serializado, e aqui nós estamos colocando as configurações, o JSON Serializer Options, e nós utilizamos aqui o JSON Serializer Defaults.web, que é a desserialização ou a configuração padrão pra serialização que é utilizada nas nossas APIs, tá?

**[02:39]** Então, quando você cria uma API pela primeira vez, essa daqui é a forma como a serialização é configurada por padrão para a sua API, beleza? Então, nós vamos utilizar aqui esse API Response Body como sendo o retorno da nossa chamada. Pra isso, pra que isso aconteça corretamente, nós vamos utilizar o nosso mock server, nós vamos aqui dar um given, então, dado que, aí nós vamos configurar o nosso request, tá? O request tem que atender alguns critérios específicos. Nós vamos utilizar aqui o request.create, e aqui nós colocamos as condições. Primeiro, nós queremos que seja sempre que nós chamarmos, ou que nós fizermos uma requisição no path generies, com o ID específico desse gênero que nós criamos, então vamos lá, genry.id, e utilizando o método get. Então, sempre que for um get pra esse path, nós queremos que o nosso mock server responda com, e nós vamos especificar aqui o response, response.create, e nós vamos dar os detalhes dessa resposta.

**[03:45]** Primeiro, nós queremos que seja com status code de sucesso, então, com status code 200. Nós queremos também que haja um header específico, with header, e nós vamos colocar aqui o header content-type application.json, tá? Beleza, esse daqui é o formato do nosso response, e nós também queremos que o body da requisição seja esse api.response.body. E beleza, dessa forma nós já configuramos o nosso mock server, tá? Então, sempre que houver uma chamada HTTP para genrys, esse ID específico, ID desse gênero criado, utilizando o método get, o nosso mock server deve responder com status code 200, o header content-type application.json, melhor dizendo, e com body, api.response.body, que é o nosso gênero serializado, certo?

**[04:40]** Dessa forma nós já configuramos o nosso server, então nós vamos fazer exatamente a mesma coisa para o nosso outro cenário. Nós vamos aqui copiar toda essa definição, e deixa eu colar aqui, que é exatamente o mesmo cenário, tá? Nós vamos fazer da mesma forma também quando a operação é de update. E dessa forma nós estamos já com a nossa chamada HTTP mockada, né, configurado corretamente. De fato, lembrando que, de fato, acontece uma chamada HTTP, tá? Um HTTP client é utilizado, é feito uma chamada através da rede, porém é feito para um servidor mockado. Beleza? Eu espero que você tenha gostado, eu espero que você tenha aprendido, e nós nos vemos na nossa próxima aula.

---

← [Criando esboço dos testes e2e para o GenreConsumer](../m13-cdc-agregado-de-genero/f337-m13-a03-criando-esboco-dos-testes-e2e-para-o-genreconsumer.md) · [Refatoração do use case SaveGenre](../m13-cdc-agregado-de-genero/f337-m13-a05-refatoracao-do-use-case-savegenre.md) →
