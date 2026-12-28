---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "Kafka Consumer Genérico"
aula: 5
titulo: "Dividindo CategoryMessageHandler de acordo com as responsabilidades"
duracao: "08:14"
status: transcrita
conteudo_id: 12251
video_id: "a7c10d0a-4dc0-46fa-ba82-44eb5ee0e879"
temas: []
---

# Dividindo CategoryMessageHandler de acordo com as responsabilidades

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [Kafka Consumer Genérico](f337-m12-kafka-consumer-generico.md)

← [Consumidor com múltiplos Message Handlers](../m12-kafka-consumer-generico/f337-m12-a04-consumidor-com-multiplos-message-handlers.md) · [Builder para Kafka Consumer e registro de Message Handlers Parte 1](../m12-kafka-consumer-generico/f337-m12-a06-builder-para-kafka-consumer-e-registro-de-message.md) →

## Transcrição

**[00:00]** Olá, seja muito bem-vindo a mais uma aula aqui do nosso curso. Como eu já adiantei pra você na aula anterior, nós iremos trabalhar agora na divisão dessa classe CategoryMessageRender. Primeiro nós iremos criar uma outra classe que será a classe SaveCategoryMessageRender e nós já vamos criar também a classe DeleteCategoryMessageRender. DeleteCategoryMessageRender. Vamos trabalhar primeiro aqui na SaveCategoryMessageRender, onde nós teremos aqui a implementação da mesma interface, porque o tipo da mensagem, a estrutura da mensagem é exatamente a mesma. Vamos importar aqui as referências, vamos implementar o método randomMessageAsync. Nós teremos aqui uma dependência do mediator, então nós vamos criar essa propriedade privada ReadOnly.

**[00:47]** Vamos novamente importar as referências e vamos aqui criar um construtor pra receber esse mediator. Perfeito. E agora nós teremos essa lógica aqui dentro relacionada ao SaveCategoryInput, aqui replicada pra dentro do randomMessage da classe SaveCategoryMessageRender. Nós iremos aqui deixar esse método assíncrono, aqui nós não precisamos desse break. E beleza, nós temos um método bem simples agora, que ele recebe esse message model, converte em um SaveCategoryInput e envia pro mediator. Bom, os nossos interface adapters, eles devem ser realmente simples. A ideia deles é de fato receber um determinado input de um meio externo, converter esse input na forma que o useCase espera e passar esse input pra useCase.

**[01:39]** A ideia é exatamente essa. Já temos então o nosso SaveCategoryMessageRender. Em seguida nós vamos trabalhar no DeleteCategoryMessageRender, então nós teremos aqui a necessidade de utilizar um logger também, porque no caso de nós termos um NotFoundException, nós estamos logando o erro. Então vamos aqui navegar até DeleteCategoryMessageRender e nós vamos ter essas duas dependências, mediator e logger. Nós teremos um construtor pra inicializar os campos, faremos a mesma coisa aqui para o logger. Nós não podemos nos esquecer da interface, nós precisamos implementar essa mesma interface. Vamos lá, MessageRenderCategoryPayloadModel também, da mesma forma. Vamos implementar e aqui nós vamos copiar essa lógica, extrair essa lógica aqui do Delete.

**[02:31]** Beleza, vamos aqui adicionar as quebras de linha. Vamos colocar também esse método como sendo um método assíncrono. Vamos importar o NotFoundException, importar as referências. E perfeito, já não temos mais nenhum erro e já temos a lógica do DeleteCategory aqui dentro. Bom, agora nós não precisamos mais do nosso CategoryMessageRender, então daqui a pouco nós vamos excluir, porque pode ser que a gente precise dar uma olhada aqui. Agora nós precisamos alterar o nosso ServiceRegistration, porque nós temos agora diversos MessageRenders. Primeiro, nós não precisamos mais desse CategoryMessageRender, então nós vamos comentar aqui e depois nós podemos remover. Nós iremos agora adicionar um outro serviço que nós podemos colocar aqui no primeiro momento dessa forma, SaveCategoryMessageRender, porém eu já adianto que isso não vai funcionar.

**[03:28]** Não vai funcionar porque nós precisamos registrar o DeleteCategory também. Para registrar o DeleteCategory com essa mesma abordagem, nós teremos que utilizar exatamente a mesma interface. Qual é o problema? Na hora que nós tentarmos obter esse serviço, nós chamarmos um ServiceProvider, passando esse tipo aqui, nós teremos duas instâncias que vão dar Match. Nós teremos duas instâncias que fazem exatamente a mesma implementação. Então o ServiceProvider, se eu não me engano, ele vai entregar o último serviço que foi registrado, mas não é esse o caso, às vezes não é isso que a gente quer. Então nós vamos diretamente registrar, sem passar a interface aqui, vamos registrar diretamente o próprio tipo. E agora, para que funcione, aqui na linha 30, onde nós estamos registrando o nosso MessageRender, ao invés de registrar dessa forma, nós primeiro vamos registrar o SaveCategoryMessageRender, isso vai funcionar porque nós estamos registrando sem a interface, então é isso que nós queremos, e aqui nós precisamos passar a nossa condição.

**[04:31]** Então nós teremos aqui a nossa mensagem, nosso message, e qual é a lógica para que o SaveCategoryMessageRender seja chamado? A mensagem precisa ter um payload com a operação de Create, Read ou Delete. Então vamos colocar essa lógica aqui dentro. Message.Payload.OperationIs, e nós vamos colocar aqui. Deixa eu voltar e pegar o primeiro, Create. Opa, deixa eu copiar aqui certinho. IsCreateOr, em seguida nós vamos colocar aqui, ReadOr, qual que é o outro? Update, então vamos colocar aqui Update.

**[05:18]** E beleza, a lógica é essa. Então quando nós tivermos uma mensagem que atender a essa condição, que o Operation for Create, Read or Delete, nós queremos que o consumidor ele chame esse MessageRender. Perfeito, agora basta nós fazermos a mesma coisa para o Delete. Então nós vamos duplicar aqui, eu vou registrar agora o DeleteCategoryMessageRender, e esse cara aqui, o único tipo de mensagem que ele consegue manipular é quando a operação for de Delete. Perfeito, já temos toda a lógica necessária para que o nosso consumidor funcione. Então deixa eu remover essa linha aqui que está comentada. Agora eu vou excluir a classe CategoryMessageRender, não precisamos mais dela.

**[06:03]** Vamos verificar aqui se nós temos algum erro. Ah sim, nós temos aqui esse erro. Nós precisamos de um logger de DeleteCategoryMessageRender, e a mesma coisa aqui no construtor. Deixa eu adicionar quebra de linha aqui também para melhorar a visualização. E eu acho que agora nós não temos mais nenhum erro. Então vamos conferir se funciona. Vamos executar novamente os nossos testes, e novamente eu vou pausar a aula e esperar que os testes sejam executados. E aqui está, todos os testes foram executados, e todos eles foram executados com sucesso. Então eu espero que você tenha gostado, eu espero que você tenha visto como foi interessante essa lógica para refraturar, para deixar o nosso consumidor da forma mais genérica possível, e também para segregar as responsabilidades dos nossos message handlers.

**[06:52]** Agora nós temos aqui um pouco de complexidade no nosso Service Registration. Ele tem que saber qual é a responsabilidade de cada um dos handlers, mas geralmente são condições simples. E é especificamente porque nós estamos trabalhando com o Kafka Connect, que ele nos entrega em um único tópico as mensagens relacionadas a uma tabela, sejam relacionadas a operações de criação, leitura, atualização, exclusão e assim por diante. Geralmente os cenários mais comuns que nós temos, pelo menos os cenários nos quais eu participei, nas empresas em que eu trabalhei, geralmente nós temos um tópico com um propósito específico. Isso é o mais comum. Então uma lógica desse tipo, às vezes, nem vai se aplicar na maioria dos casos.

**[07:38]** Mas eu achei interessante trazer aqui essa segregação para que a gente tenha uma mente mais aberta e consiga até pensar em possibilidades diferentes nos diversos desafios que nós tivermos na nossa experiência. Talvez, eu acho que faça sentido nós criarmos aqui um Builder para facilitar um pouco o registro desses consumidores. Porque para cada consumidor nós iremos ter toda essa lógica. Eu acho que a gente consegue simplificar um pouquinho, pelo menos essa parte de obter a configuração, o logger e assim por diante. Então nós faremos isso na nossa próxima aula. Vejo você lá!

---

← [Consumidor com múltiplos Message Handlers](../m12-kafka-consumer-generico/f337-m12-a04-consumidor-com-multiplos-message-handlers.md) · [Builder para Kafka Consumer e registro de Message Handlers Parte 1](../m12-kafka-consumer-generico/f337-m12-a06-builder-para-kafka-consumer-e-registro-de-message.md) →
