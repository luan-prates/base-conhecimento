---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Design de API's"
modulo: "Tópicos sobre design de API"
aula: 5
titulo: "Granularidade e Coesão em APIs"
duracao: "05:58"
status: transcrita
conteudo_id: 17032
video_id: "727e4a3f-6d4b-4c1f-9c18-a6d8fd1971cd"
temas: []
---

# Granularidade e Coesão em APIs

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Design de API's](../f409-design-de-api-s.md) › [Tópicos sobre design de API](f409-m05-topicos-sobre-design-de-api.md)

← [Arquiteturas orientadas a recursos vs. capacidades](../m05-topicos-sobre-design-de-api/f409-m05-a04-arquiteturas-orientadas-a-recursos-vs-capacidades.md)

## Transcrição

**[00:00]** E aí pessoal, então agora pra gente fechar, vamos falar só pra relembrar sobre a questão de padrões de design de APIs aqui. Então a gente tem, a gente viu né, aqui no nosso curso API First, Code First, a gente viu Contract First, API Composition, CQRS, Event Driven, Hypermedia, a gente viu tudo isso aqui juntos, onde Hypermedia era aqueles links que vinham na resposta que você poderia simplesmente clicar e já fazer a nova request. A gente tem o API First x Code First só pra relembrar. Onde o API First a gente tem uma latência maior, então ela é lenta inicialmente. Onde o Code First ele é mais rápido inicialmente, já que eu já sei, eu já saio codando. Enquanto o API First tem que documentar, entender a regra, alinhar com o meu time. A qualidade geralmente no API First é maior do que no Code First, porque você tem basicamente tudo definido com base na API. Já no Code First pode ter muitas alterações, porque não tem uma definição concreta do que você está codando. A integração é mais fácil com o API First, porque você manda o contrato para a pessoa que tem que chamar seu projeto e ela vai criar na parte dela. Já é difícil no Code First, porque a pessoa tem que esperar você desenvolver tudo.

**[01:07]** A manutenção do IPIForch é facílima porque eu simplesmente vejo algo errado na API e altero no código, sei onde alterar. E no Codeforch é difícil porque eu tenho que procurar no código a minha alteração, né? Então, o Contract First, geralmente, você utiliza o API, Swagger, Async API, JSON Schema, API Blueprint, e aí você define o contrato, gera a documentação, implementa o servidor, implementa o cliente e valida o contrato. Então, é simples assim o Contract First, né? Ele só é um pouco mais demorado de você criar a API. Então, a API Composition, basicamente, você utiliza um pouco do que você viu na parte de API para compor a sua API. basicamente então como que você vai ordenar se você vai criar o seu oriente de se não vai se a sua p já está definida se não vai como que você vai agregar as rotas então eu tenho a ordem de teios que ele precisa ter a informação do orders que precisa ter informação do customer que precisa ter informação do produto como que eu vou agregar esses três endpoints Como que eu vou fazer uma coreografia, um pattern, um choreography pattern? Como que eu vou fazer? Eu vou chamar o Order Created, depois o Customer Updated, depois o Inventor Updated? Ou eu vou chamar o Inverse? Como que eu vou organizar meu projeto? Tudo isso é API Contract First, tá? Então a gente tem o Orchestration Pattern.

**[02:23]** A gente vai colocar qual serviço é pra chamar quem. O serviço do hardware chama o orquestrador, que chama o customer, ou o customer chama o hardware, que chama o orquestrador. Enfim, tudo isso você pode chamar, utilizar um MyRMID, que utiliza um diagrama, aí você define qual serviço chama quem, qual orquestrador vai ser chamado. Isso é muito bom pra um Contract First, pra poder fazer uma composição da sua API, tá? A gente viu um pouquinho de CQRS, onde a gente separa operações de leitura escrita, onde a gente consegue fazer otimização específica para a parte de leitura, por exemplo, colocando Read Replica, escalando Read Replica, utilizando RDS Proxy, por exemplo, se você estiver utilizando RDS, colocando cache mais robusto na parte do Read, colocando CloudFront, se você estiver usando AWS, A escalabilidade é independente, eu posso escalar a escrita e não escalar a leitura e vice-versa, dependendo do período do dia, talvez. Então, por exemplo, durante a madrugada eu escalo só a escrita, porque eu tenho um batch de OBS rodando. E durante o dia eu coloco só o Read, porque eu tenho meus usuários utilizando. Você pode escalar da forma que você preferir. O CQRS é muito bom pra isso, tá?

**[03:27]** Você tem o Event Drive API Design, que você faz uma API baseada em eventos, onde a gente viu como funciona o Webhook, que eu te envio uma informação e envio qual URL você tem que me avisar que terminou o processamento. Você tem o Event Streaming, que eu faço o streaming de informações utilizando o Kafka, o RabbitMQ, o SQS e assim por diante. E você tem o Event Sourcing, que é basicamente você dividir por eventos. Então eu criei uma ordem, eu te envio um evento. Eu coloquei um item na minha ordem, eu te envio um evento. E assim por diante, com o Event Sourcing fica bem legal também. Hypermedia a gente viu, eu basicamente te retorno uma resposta com vários links e você sabe se encontrar nesses links. Você sabe que se você criou uma ordem, você consegue com o order barra 123 ver o seu order, o cancel barra cancel você vê o cancelamento, o barra pay você faz o pagamento e o barra customers você pega os usuários dessa order. Então você consegue ir com base em links, não precisa ficar procurando, lendo documentação, porque a API fica autodescritiva para a navegação. Fica muito legal também.

**[04:28]** Sem o responsibility endpoint, você tem basicamente o princípio de um endpoint e uma responsabilidade. Se eu tenho o barra users, ele tem que só criar o usuário. Porque aí entra na questão do resource oriented também. Então eu tenho o barra users, ele só cria o usuário. Eu tenho o barra notification, ele só envia a notificação. Eu tenho o barra reports, ele só gera relatório. E eu tenho o barra cache, ele atualiza o cache. Eu não posso criar um barra users que cria o usuário, envia e-mail, gera relatório, atualiza cache, faz tudo, tá? Porque aí fica muito difícil de refatorar um dia, fica muito difícil de utilizar também, tá? Microserviços, rightsizing, tamanho adequado para o domínio. Então sempre coloca um bom dimensionamento dos seus services, dos seus endpoints. Nunca coloca um mega serviço que cria tudo junto e nem um nano serviço que você cria um API gate inteiro para colocar um endpoint. Então é legal a gente saber fazer rightsizing dos nossos microserviços também, beleza?

**[05:21]** API Gateway vs BFF, só relembrando, API Gateway tem o propósito de ser mais genérico, ele geralmente vai atender mais demandas, mais endpoints, mais empresas, mais equipes, enquanto BFF geralmente é algo específico, vou criar um BFF pra aquela empresa, pra ela, pra atender o front-end dela, pra atender o aplicativo de celular dela, pra atender a CLI dela, pra atender a CI dela, então você cria um BFF pra isso, tá? Algo específico pra um cliente específico, essa é a diferença pra um API Gateway, beleza? Então, só um resumo aqui do que a gente viu no curso. Espero que vocês tenham gostado e nos vemos na próxima. Até lá!

---

← [Arquiteturas orientadas a recursos vs. capacidades](../m05-topicos-sobre-design-de-api/f409-m05-a04-arquiteturas-orientadas-a-recursos-vs-capacidades.md)
