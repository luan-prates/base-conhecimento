---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "OpenTelemetry Collector"
aula: 3
titulo: "Alterações de Código"
duracao: "14:24"
status: transcrita
conteudo_id: 1251
video_id: "d83d06f2-e382-412d-814a-d502b96a03ec"
temas: []
---

# Alterações de Código

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [OpenTelemetry Collector](dp19-m05-opentelemetry-collector.md)

← [O que é o OpenTelemetry Collector](../m05-opentelemetry-collector/dp19-m05-a02-o-que-e-o-opentelemetry-collector.md) · [OpenTelemetry Collector no Docker](../m05-opentelemetry-collector/dp19-m05-a04-opentelemetry-collector-no-docker.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui a fazer as alterações de código para começar a trabalhar com o OpenTelemetry Collector. Então, vamos lá aqui para a minha aplicação. Eu vou botar só aqui na tela, porque agora o que importa é o código. E até agora, como é que a gente fez aqui a implementação de código? Vamos aqui em cada um dos das informações aqui das pilares que nós trabalhamos dos provai-los que nós utilizamos aqui logmática e três se você perceber aqui em log eu trabalhei aqui colocando as informações no meu terminal simplesmente imprimia a informação lá no terminal e exibia lá da minha aplicação. Rodando a minha aplicação tinha lá no terminal as informações de log.

**[00:54]** Na métrica, nós utilizamos aqui o exporter do Prometheus, onde eu tinha ali o endpoint barra metrics e disponibilizava lá a informação. E no tracing nós fizemos o seguinte, nós pegamos aqui o IEG e enviamos direto para o IEG. Por acaso, com o IEG, eu já utilizei aqui o OTLP, o Open Telemetry Protocol, porque o IEG já tem esse suporte. Então, eu já utilizei. Esse cara é o que nós vamos alterar minimamente. Nós só vamos mudar o endereço. Já o log e a métrica, eu preciso ter uma alteração maior. Então, vamos lá.

**[01:40]** A primeira coisa que eu vou fazer aqui, deixa eu abrir o meu terminal, eu vou carregar aqui o meu ambiente virtual. Já que eu estou utilizando o Python, eu vou carregar aqui o meu ambiente virtual, porque eu também vou trabalhar com as bibliotecas. Então, deixa eu vir aqui. Source, VM, BIM, aqui, Activate. Então, aqui, já carreguei o ambiente virtual e agora o que que eu vou fazer eu vou importar aqui eu vou baixar as dependências que eu vou utilizar então vou executar aqui o pip install e aí aqui eu vou baixar a biblioteca do Open telelemetry Protocol. Então, vamos lá.

**[02:25]** OpenTelemetry-Exporter. Opa, botei aqui errado. Faz certo que dá certo. ExporterOTLP. E aí, ele vai baixar aqui. No caso, como eu utilizei ele no tracing, então ele já tem aqui, mas eu quero mostrar esse passo a passo. Depois eu vou vir aqui, vou baixar aqui o outro que é o Proto HTTP, certo? E aí, beleza. No nosso caso aqui, eu vou trabalhar utilizando HTTP, mas você pode utilizar GRPC também sem problema sem problema nenhum qualquer dúvida só olhar na documentação colocar lá no fórum e no nosso grupo do discord legal então aqui eu baixei as bibliotecas e agora vamos começar aqui a fazer as alterações eu vou começar aqui pelo blog certo eu não vou remover o que a gente já implementou. Eu vou deixar ele colocar ali a informação no terminal, sem problema nenhum. Isso não vai gerar impacto pra mim.

**[03:32]** Eu vou só adicionar aqui o console. E a métrica, vou fazer a mesma coisa aqui com o Prometheus. Eu vou deixar, mas você pode remover caso você queira. De novo, esse projeto aqui da forma que eu estou utilizando nesse momento, está disponível aí para você. É só você dar uma conferida aí no repositório para você pegar e já começar a utilizar e acompanhar aqui junto comigo. Então, aqui, um detalhe que eu fiz, que eu alterei em relação aos projetos anteriores, é que eu criei aqui um arquivo na biblioteca aqui, config, um arquivo config, e eu coloquei aqui as variáveis de ambiente. Eu finalmente centralizei aqui as variáveis de ambiente num gerenciador de configuração.

**[04:24]** Então, config.py, eu centralizei aqui todas as variáveis de ambiente num gerenciador de configuração. Então, config.py, eu centralizei aqui todas as variáveis de ambiente. Fechado? Então, foi só essa alteração aqui que eu fiz. O código vai estar aí. É só você dar uma olhada. Então, vamos voltar aqui para o logs.py e vamos começar aqui a fazer a implementação. Primeira coisa, eu tenho que importar a biblioteca, ou melhor, a classe do otlp log exporter, porque agora eu vou exportar esse cara utilizando o OpenTelemetry protocolo, lá para o meu OpenTelemetry collector. Então aqui eu vou botar mais esse import. Então eu vou definir aqui from from open telemetry exporter otlp.proto.http log exporter e aí é importante que como eu estou utilizando o log e o log não está em versão final ele está em desenvolvimento ele tem aqui um underscore aqui na frente, porque ele ainda está em desenvolvimento.

**[05:27]** E aí eu vou definir aqui a classe otlp-log-export, que é o que eu vou utilizar agora para exportar os dados de log lá para o collector. E agora eu preciso adicionar esse exporter. Eu posso colocar aqui junto com o console exporter. Então agora o que eu vou fazer aqui? Eu junto com o console exporter, eu vou adicionar aqui também o exportador de logs otlp. Então ok. o exportador de logs otlp então ok e aí para isso eu vou utilizar aqui otlp exporter vou criar aqui uma variável assim como eu fiz aqui ó no console exporter e aí eu vou definir aqui otlp log exporter vou usar aquela classe lá que eu importei aqui eu vou ter o console e aqui eu vou ter o otlp e aí aqui dentro da classe eu preciso colocar as configurações e no caso aqui vai ser o end point que eu vou utilizar aqui que vai ser o endereço do meu OpenTelemetryCollector.

**[06:47]** Então, aqui no caso ele está vazio. Como é que eu vou definir esse endereço? Eu vou pegar ele daqui do config. Eu já criei aqui, já deixei aqui criado, uma variável de ambiente otlpEndpoint, que vai ser o endereço lá do Open telemetry collector E aí no caso o que que eu vou fazer eu vou pegar dali essa informação então aqui eu vou botar aqui ó config.otlp endpoint e aí aqui junto com o endereço, eu vou colocar barra V1, barra logs. Por quê? Porque é o Endpoint. O Endpoint de logs do OpenTelemetry Collector é o endereço aqui do OpenTelemetry junto com o caminho, o path, barrara v1 barra logs.

**[07:46]** Pode ser que esse cara mude numa nova implementação, numa nova versão, vá para, sei lá, v2 e por aí vai? Pode, mas se isso acontecer eu vou atualizar aqui e fica de olho sempre na documentação do OpenTelemetry. É importante você não só acompanhar aqui as aulas, mas verificar na documentação se teve alguma alteração. Então, defini aqui o meu exporter, tanto para o console quanto para o OTLP. E aí, agora, o que eu vou fazer? Aqui embaixo, onde eu adicionei aqui o meu recorde processo. Eu vou adicionar esse cara também. Aqui no console export, eu utilizei o logger provider para adicionar esse recorde processo.

**[08:34]** Quem vai processar esses registros, utilizando aqui o export do console. Aqui embaixo, eu vou fazer a mesma coisa. Então, vou vir aqui, logger Provider, Add Log Record Process. Vou utilizar aqui o Simple Log Record Process também. Só que agora eu vou adicionar o OTLP. E aí dessa forma ele vai exportar para o console, para o terminal. E também vai exportar lá para o meu Open telemetry Collector pegando aqui o endereço da obedecendo aqui esse endereço e o endpoint correto então isso aqui é implementação do log que que eu tô fazendo a nível de log agora o que que eu preciso fazer eu preciso fazer em relação a métrica então eu vou vir aqui no prometeu eu vou ver aqui na configuração do prometeu e vou fazer aqui a mesma coisa eu vou importar aqui deixa eu pegar aqui eu vou vir. Vou botar aqui, ó.

**[09:45]** Open Telemetry.sdk.matrix.export. E aí eu vou botar aqui, ó. O Periodic Exporting Metric Reader. Que eu vou utilizar aqui para exportar os dados do OTLP. E aí vou ter também aqui o otlp metric exporter então eu preciso adicionar esses dois exporters aqui, ok? Legal feito isso, agora o que eu vou fazer? eu vou adicionar, eu vou botar aqui embaixo do prometheus metric reader que eu vou deixar aqui o do Prometheus e aí eu vou adicionar aqui agora o OTIP Exporter, ou seja eu vou fazer aqui o Exporter do Prometheus e também do OpenTelemetry beleza? E aí aqui a IA já está até me ajudando a completar, eu vou definir o endpoint.

**[10:47]** Da mesma forma que eu fiz lá com o log. Você vê que é bem parecido aqui a configuração. Eu vou pegar aqui o meu endpoint do collector, o otlp endpoint. Vou adicionar também aqui o caminho das métricas, que é o barra V1 barra metrics, para formar aqui o endpoint completo. E aí agora, junto aqui com o meu exporter, eu vou botar aqui também o reader, que vai ser o que vai montar ali os dados para enviar. E aí eu vou colocar aqui o otlpreader, e aí eu vou utilizar o periodic export metric reader, utilizando aqui, opa, aqui, utilizando aqui o exporter otlp, então esse reader, ele vai montar a estrutura de métricas para poder enviar para esse exporter.

**[11:45]** Aqui o exporter define qual o formato e para onde eu vou enviar. E aqui o reader vai ler os dados de métrica e vai montar para ser exportado. E aí, junto aqui, eu vou colocar o export intervalo milissegundos. Ou seja, eu vou botar aqui para ele fazer essa construção a cada mil milissegundos. Ou seja, a cada um segundo, eu vou botar aqui, exporta a cada um segundo os dados. E aí, é claro, isso daqui vai onerar na aplicação. Você precisa ver qual periodicidade que você quer enviar esses dados e aí isso tem que estar alinhado também com a periodicidade que vai ser coletada ali as informações.

**[12:34]** Legal, então eu defini aqui o metric reader do Prometheus e também do OTLP e aí aqui no Niter Provider na configuração do Provider de métrica eu vou adicionar o Reader do Prometheus que no caso já está e vou adicionar também aqui o OTLP Reader. Tão simples quanto isso. Você vê que alterar aqui as configurações do OpenTelemetry na sua aplicação não é algo complexo. Ainda mais quando você utiliza aqui as configurações do OpenTelemetry na sua aplicação não é algo complexo, ainda mais quando você utiliza aqui as boas práticas de código, deixa tudo estruturado, bonitinho. Depois aqui eu vou comentar aqui também, vou deixar aqui esses comentários e vou disponibilizar a solução completa aí para vocês utilizarem até como um guia mas você vê que é bem simples fazer aqui as alterações agora vamos aqui em três sim e no três se como eu já tinha feito a implementação aqui utilizando esse protocolo lá com o IE, eu não vou fazer aqui praticamente nenhuma alteração.

**[13:46]** Por quê? Porque eu já tenho aqui o endpoint, ele já está enviando, então aqui no trace eu não vou fazer nenhuma alteração, porque já está tudo implementado corretamente, eu só vou colocar aqui o endereço correto do endpoint lá do meu collector. Bom, então agora você já sabe como fazer aí os ajustes no seu código para a instrumentação da sua aplicação para suportar o OpenTelement Collector. Agora, vamos testar esse cara, a Vera, mundo real aqui, utilizando primeiro o Docker, depois a gente vai para o Kubernetes. Vamos lá para o Docker.

---

← [O que é o OpenTelemetry Collector](../m05-opentelemetry-collector/dp19-m05-a02-o-que-e-o-opentelemetry-collector.md) · [OpenTelemetry Collector no Docker](../m05-opentelemetry-collector/dp19-m05-a04-opentelemetry-collector-no-docker.md) →
