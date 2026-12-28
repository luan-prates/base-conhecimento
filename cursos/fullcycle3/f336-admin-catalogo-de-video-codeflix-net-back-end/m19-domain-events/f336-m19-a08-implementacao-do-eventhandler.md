---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Domain Events"
aula: 8
titulo: "Implementação do EventHandler"
duracao: "04:38"
status: transcrita
conteudo_id: 10794
video_id: "3a9ddd3c-52f3-4abb-9cff-4668042d8d39"
temas: []
---

# Implementação do EventHandler

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Domain Events](f336-m19-domain-events.md)

← [Teste unitário do EventHandler](../m19-domain-events/f336-m19-a07-teste-unitario-do-eventhandler.md) · [Adicionando novas dependências ao Unit Of Work e refatorando os testes](../m19-domain-events/f336-m19-a09-adicionando-novas-dependencias-ao-unit-of-work-e.md) →

## Transcrição

**[00:00]** Olá pessoal, sejam muito bem-vindos a mais uma aula aqui do nosso curso. Estou aqui com o teste que nós acabamos de criar na aula anterior aberto e agora chegou o momento de nós criarmos a implementação para esse teste. Eu vou copiar aqui o nome da classe que nós definimos no nosso método de teste e vou criar uma pasta, um diretório aqui no nosso projeto de application chamado event handlers. E aqui dentro dessa nova pasta eu vou criar um novo arquivo. Uma classe chamada SendToEncodedEventHandler, que é o nome que nós colocamos lá no nosso método de teste. Beleza, classe criada. Como é padrão, nós vamos colocar aqui essa classe pública. E essa classe, ela precisa implementar eDomainEventHandler e o tipo de evento que esse event handler vai tratar vai ser o evento vídeo UploadedEvent.

**[00:55]** Beleza? Nós vamos aqui implementar a interface. Com a implementação padrão, o Visual Studio nos dá aqui. E agora nós precisamos criar um construtor. Mas primeiro eu vou definir aqui uma propriedade read-only privada do tipo MessageProducer. Beleza? Nós precisamos desse MessageProducer porque a nossa intenção é simplesmente encaminhar o evento para o RabbitMQ. Beleza, agora nós podemos criar o nosso construtor. E nós esperamos receber uma instância válida de MessageProducer. Beleza, construtor criado. Vamos só refatorar aqui para transformar este construtor no expression body. Perfeito. E agora nós vamos trabalhar no nosso handle async que não tem absolutamente nenhum segredo, pessoal.

**[01:47]** O que nós vamos fazer aqui é simplesmente chamar o nosso MessageProducer, chamar o nosso sendMessageAsync, enviando o nosso domain event. Nós não temos um CancelationToken aqui no nosso sendMessageAsync, mas eu acho que nós podemos adicionar esse CancelationToken. Nós vamos aqui na interface, nós ainda não implementamos esse MessageProducer, não estamos utilizando em outros lugares, então esse é o momento certo de nós colocarmos esse CancelationToken, já que nós percebemos que nós esquecemos de colocar aqui. Perfeito, temos aqui o CancelationToken. E agora nós vamos encaminhar o mesmo CancelationToken que nós estamos recebendo, e é isso, não tem nenhum segredo. Bastante simples a implementação desse event handler.

**[02:35]** Vamos dar uma olhada agora no nosso teste. Mas aqui nós já vemos um problema, nós mudamos aqui a nossa interface do MessageProducer, portanto nós precisamos ajustar o setup do nosso mock. Aqui nós vamos colocar um ItIsAnyCancelationToken. Perfeito, agora nós já conseguimos importar aqui esse event handler. Bom, nós esquecemos aqui de passar o MessageProducer para a interface, na verdade para o construtor do nosso event handler, vamos passar o mock que nós criamos. Beleza. O nosso handleAsync também precisa de um CancelationToken. None.

**[03:22]** Perfeito. E agora nós podemos colocar aqui no nosso verify o CancelationToken mesmo. Poderíamos colocar um ItIsAnyCancelationToken, mas como nós sabemos que vai ser reencaminhado esse mesmo CancelationToken que nós estamos enviando no handleAsync, e esse CancelationToken é um None, nós podemos simplesmente repetir ele aqui no sendMessageAsync. Vamos adicionar uma quebra de linha aqui para facilitar um pouco a visualização. E é isso, pessoal. Vamos remover todos os usings aqui que nós estamos utilizando. Vamos abrir o nosso TestExplorer e vamos verificar se nós já conseguimos ver o teste que nós criamos. E eu já consigo visualizá-lo aqui. Então é esse. FC, CodeFlix, Catalog, Unit Test, Application Event Renderer.

**[04:10]** Beleza. Vamos agora executar esse teste. Vamos esperar até que o projeto seja buildado. Build concluído, execução concluída e o teste passou. Então é isso, pessoal. Em termos de Event Renderer é bastante simples, não tem nenhum segredo. Nós temos um Event Renderer que somente encame uma mensagem. Então é isso, não precisamos fazer mais nada em termos de Event Renderer. Vejo vocês na aula seguinte.

---

← [Teste unitário do EventHandler](../m19-domain-events/f336-m19-a07-teste-unitario-do-eventhandler.md) · [Adicionando novas dependências ao Unit Of Work e refatorando os testes](../m19-domain-events/f336-m19-a09-adicionando-novas-dependencias-ao-unit-of-work-e.md) →
