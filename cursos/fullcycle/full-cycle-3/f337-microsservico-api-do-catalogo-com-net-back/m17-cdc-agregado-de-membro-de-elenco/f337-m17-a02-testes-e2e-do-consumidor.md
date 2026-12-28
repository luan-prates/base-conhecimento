---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Membro de Elenco"
aula: 2
titulo: "Testes e2e do consumidor"
duracao: "05:03"
status: transcrita
conteudo_id: 12713
video_id: "5f6ea284-893c-4ac5-ae52-07de9903bdc3"
temas: []
---

# Testes e2e do consumidor

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Membro de Elenco](f337-m17-cdc-agregado-de-membro-de-elenco.md)

← [Introdução e criação da Test Fixture](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a01-introducao-e-criacao-da-test-fixture.md) · [Implementação do SaveCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a03-implementacao-do-savecastmembermessagehandler.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso, e nessa aula nós iremos criar os testes end-to-end para o consumidor de eventos de Cast Member, uma vez que nós já temos ali a nossa fixture criada com os métodos que nós precisamos para gerar massa de teste, tá? Então nós vamos navegar aqui até a pasta Consumers, dentro de Cast Member nós iremos trabalhar na pasta, ou melhor dizendo, na classe Cast Member, Consumer, Teste. Novamente nós iremos utilizar como base o consumidor de eventos de categoria, tá? Nós teremos ali o mesmo comportamento, é por isso que os testes podem ser bem semelhantes aos testes de categoria. Então nós vamos copiar, inclusive, toda essa implementação aqui, tá? Com esses três métodos, vamos só revisá-los aqui, pra gente garantir se é isso mesmo que nós precisamos.

**[00:49]** Nós temos aqui um primeiro método, que é o CategoryEvent, quando a operação de criação salva a categoria. Aqui nós podemos até ajustar, nós podemos colocar quando há operação de criação ou de leitura, tá? Porque nós estamos aqui recebendo dois tipos de operação, nós recebemos como parâmetro um InlineData, onde o primeiro exemplo é um C, e o segundo exemplo é um R. C de Create e R de Read, tá? Então pra essas duas operações, o comportamento deve ser exatamente o mesmo. Lembrando que a operação de leitura acontece sempre que o Debisium, ele se conecta ao nosso banco de dados pela primeira vez, começa a ler os arquivos de log, então ele tira primeiro um snapshot do banco de dados, tá?

**[01:35]** Ele tira um snapshot de todas as informações lá no banco de dados e emite esses eventos com a operação de leitura, beleza? Isso também pode acontecer quando, por algum motivo qualquer, o Debisium se desconecta do banco de dados, fica algum tempo desconectado, e o arquivo de log que ele estava lendo anteriormente é excluído por algum motivo, tá? Então ele não sabe de onde ele deve começar a ler porque o arquivo foi excluído. Então ele tira um snapshot do banco de dados e começa a ler o arquivo de log a partir daquele momento, beleza? Então vamos lá, eu já copiei aqui, deixa eu colar, opa, eu copiei na verdade só o nome do método aqui, né, porque eu havia ajustado, então deixa eu copiar de novo toda a implementação.

**[02:20]** Ah sim, mas eu havia falado somente desse primeiro método, né, quando a operação é de leitura ou de criação. Mas nós temos também a operação de atualização, tá, que é bem semelhante, mas aqui nós estamos adicionando uns passos adicionais que é o seguinte, nós primeiro criamos alguns registros, alguns documentos lá no Elasticsearch, então nós pegamos as informações de um desses documentos, alteramos e enviamos o evento para verificar se o documento foi alterado com sucesso, tá? Nós podemos ver aqui a indexação dos documentos, nós pegamos o exemplo a partir da lista gerada, tá, e assim por diante. Então é só para nós termos um cenário mais próximo da realidade. Nós temos também a operação de delete, que é a operação mais simples de todas, claro que nós precisamos indexar ali alguns documentos no Elasticsearch, para que a gente tenha lá o documento que nós vamos excluir, nós pegamos um desses documentos como exemplo, então construímos uma mensagem com o tipo, com a operação de delete, e a partir desse exemplo que nós criamos e verificamos que de fato este documento foi excluído, tá?

**[03:29]** É exatamente isso que nós precisamos para Cast Member. Então nós vamos copiar toda a implementação, nós vamos até Cast Member Consumer, beleza, nós faremos aquela substituição, nós estamos bem acostumados, Category per Cast Member, vamos verificar se nós temos esse Categories aqui no plural, não temos, então é isso mesmo, parece que eu não apertei aqui o Replace All, então deixa eu fazer novamente, Category per Cast Member, Replace All, vamos verificar aqui agora, Category com sem minúsculo, nós não temos essa ocorrência. Beleza, vamos verificar quais são os erros que nós temos, nós precisamos de um Cast Member Model aqui, então já importei o Use e nós precisamos agora de colocar o nosso Type, ao invés desse Description, esse IsActive, então vamos ajustar aqui, beleza, nós não temos esse método GetValidCastMemberName, mas nós temos aqui um GetValidName, só porque nós adotamos aí um padrão diferente, mas nós podemos inclusive ajustar, vamos colocar GetValidCastMemberName, para manter o mesmo padrão, aqui é a mesma coisa, nós precisamos de verificar o Type, beleza, e para o Delete nós já temos aqui o que nós precisamos, não precisamos alterar nada, tá, e bom, é isso, esses são cenários que nós precisamos de testar para o nosso consumidor.

**[04:57]** Na próxima aula nós iremos começar a criar os nossos Message Renders, eu espero que você esteja gostando, vejo você lá.

---

← [Introdução e criação da Test Fixture](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a01-introducao-e-criacao-da-test-fixture.md) · [Implementação do SaveCastMemberMessageHandler](../m17-cdc-agregado-de-membro-de-elenco/f337-m17-a03-implementacao-do-savecastmembermessagehandler.md) →
