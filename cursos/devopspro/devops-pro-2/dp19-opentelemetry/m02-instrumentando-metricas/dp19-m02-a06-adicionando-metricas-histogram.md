---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "OpenTelemetry"
modulo: "Instrumentando Métricas"
aula: 6
titulo: "Adicionando métricas Histogram"
duracao: "12:49"
status: transcrita
conteudo_id: 1235
video_id: "fccec306-edfd-4f43-9708-180ab159a181"
temas: []
---

# Adicionando métricas Histogram

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [OpenTelemetry](../dp19-opentelemetry.md) › [Instrumentando Métricas](dp19-m02-instrumentando-metricas.md)

← [Adicionando métricas Gauge](../m02-instrumentando-metricas/dp19-m02-a05-adicionando-metricas-gauge.md) · [Conferindo os dados no Prometheus](../m02-instrumentando-metricas/dp19-m02-a07-conferindo-os-dados-no-prometheus.md) →

## Conteúdo

Lista Espera do curso de automação com Python, N8N e IA

[https://dvpro.co/lista-auto-dop](https://dvpro.co/lista-auto-dop)

Código do Projeto:

[https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing](https://drive.google.com/file/d/15_ZQWFukxU55dH1ZB8RNszJu2yjFCGaj/view?usp=sharing)

## Transcrição

**[00:00]** Bom, então agora que a gente já viu aqui como utilizar o Gauss, vamos ver como trabalhar com o histograma. E revisando aqui um pouquinho, o histograma, ele trabalha com ranges de valores, com amostras de valores, com buckets de valores. Então aqui, no histograma, vai ser um pouquinho diferente. A forma de trabalhar com o histograma vai ser um pouquinho diferente a forma de trabalhar com o Instagram vai ser um pouquinho diferente então vamos lá vou voltar aqui para minha tela e a gente vai criar aqui o Instagram e para isso a gente vai vir aqui no matrix.py certo e eu vou fazer aqui o seguinte eu vou criar aqui a variável que vai representar minha métrica isso eu sempre vou ter que fazer criar aqui a variável que vai representar a minha métrica isso eu sempre vou ter que fazer criar aqui a minha métrica criar a variável para eu poder trabalhar com a métrica aqui no meu código e aí eu vou colocar aqui response time underscore histogram certo? eu vou chamar aqui de response time eu vou criar aqui uma métrica para o meu tempo de resposta e aí eu botei, response time histogram e aí eu vou criar ele aqui vou botar aqui, ponto meter ponto create histogram histogram ok ponto cliente instagram opa instagram ok e aqui mesma coisa vou botar aqui ó o ney me uma coisa que já fiz antes vou botar aqui, app response time seconds.

**[01:48]** E aí aqui eu vou botar aqui o meu próximo parâmetro, que vai ser o description. Certo? Vai ser aqui a descrição. a descrição e aí eu vou colocar aqui ó tempo de resposta das requisições em segundos vou botar aqui a unidade certo e unit vou botar aqui em segundos e aí o outro ponto que eu vou botar aqui são as buckets. Vou botar aqui as minhas faixas que eu vou dividir aqui o meu histograma. Certo? O meu histograma. E aí, para isso, eu vou botar aqui o explicit.

**[02:37]** Já está até ali. Posso botar aqui? Vai, a gente vai alterar depois. Eu tenho aqui o explicit buckets, é bucket boundaries botar aqui ó advisor cadê ó advisory certo e aí aqui eu vou colocar esse range certo deixa eu fechar aqui beleza o que que houve aqui algum problema no tab a gente é fechado aqui o parênteses eu não tinha aberto aqui o parente só fechei né então aqui ó eu vou colocar o range na as minhas faixas de intervalo nas minhas buckets então aqui ó eu vou colocar 0.005. Eu vou botar aqui 0.005.

**[03:29]** Acho que esse aqui está legal. O que ele fez aqui para mim está até demais. Vou colocar só até aqui. Vou botar aqui 0.005, 0.01, 0.025, 0.05, 1, 0.25 e 0.5. Esse aqui vão ser os intervalos de tempo que eu vou colocar. De novo, qual é a regra que você vai utilizar aqui? Depende de onde você está trabalhando, depende do seu projeto, depende do SIO e por aí vai. Então, não tem uma regra, não tem uma receita de bolo. O importante aqui é estar alinhado com as necessidades da aplicação e também do negócio.

**[04:17]** Mas aqui você vai definir a sua faixa. Legal. Então, aqui eu defini a minha métrica e agora eu vou implementar aqui como eu vou trabalhar com o tempo de resposta o que eu vou fazer aqui eu vou voltar aqui pra minha aplicação e eu vou fazer o seguinte eu vou importar que esse cara não respond response time histogram, certo? Aqui o que eu criei, response time histogram. E aí eu vou fazer o seguinte, aqui eu vou importar um outro cara também. Ah, já está aqui, está aqui o time já. E aí o que eu vou fazer? Eu vou fazer o seguinte, no começo aqui do meu process, aqui do meu processamento, eu vou colocar aqui um start time eu vou pegar aqui data e hora atual eu vou pegar o tempo atual certo vou pegar aqui o exato momento que entrou aqui nesse processo e aí eu vou fazer o seguinte eu vou vir aqui embaixo no final do processamento e aí eu vou fazer isso aqui ó eu vou pegar aqui ó o elapsed time e aí eu vou pegar o tempo atual e vou subtrair do tempo lá no start time eu vou pegar aqui ó o tempo que ele entrou aqui o momento que ele entrou aqui, o momento que ele entrou aqui nesse momento.

**[05:45]** Vou marcar o tempo, como se eu estivesse botando aqui um cronômetro. E aí no final eu vou pegar aqui de novo o momento atual, que vai ter mudado, alguns milissegundos, alguns segundos e tal. Vou subtrair o start time, que é o tempo que eu coloquei aqui em cima. E aí eu vou ter a diferença de tempo. Vou ter aqui a diferença de tempo e aí essa diferença de tempo eu vou registrar response time histogram e aí eu vou executar aqui um record vou botar aqui ó um record certo e aí esse record eu vou colocar o tempo, a diferença de tempo aqui, e aí eu vou adicionar o app, app name, vou colocar aqui o endpoint, que no caso é o process, e aí eu posso colocar outras informações aqui se eu quiser.

**[06:38]** Então, é dessa forma que você vai registrar o tempo. Você vê que é diferente. Você vai executar aqui com o record você vai executar aqui um registro na do tempo certo e aí eu vou fazer aqui também no no meu barra é assim o barra vai ser quase instantâneo né eu vii aqui ó se eu fizer isso aqui na ele vai ser até completou que pra mim ele vai ser praticamente instantâneo porque aquele marco tempo e que eu tenho lá precisa de tudo bem é legal é você colocar isso no final realmente da sua funcionalidade tá é legal então aqui executei na fiz aqui a gravação e agora vamos ver esse cara funcionando.

**[07:28]** Já está rodando. Vamos testar esse cara. Vou atualizar aqui. Beleza. E aí eu vou fazer aqui uma chamada e aí vamos ver. Vou atualizar aqui a minha métrica. E aí, olha lá. Olha só que legal. E aí você percebe o seguinte olha só como no barra aqui ó como no barra é muito rápido ele leva aqui ó menos de 0.0005 segundos e aí tem aqui um registro de uma requisição que eu fiz e e ele mostra aqui o total, ele mostra aqui o count, de uma requisição que eu fiz, aqui é o endpoint barra, ele mostra aqui para mim que, dessa uma, uma foi com menos de 0.005, uma foi com menos de 0.01 segundo, e aí faz sentido, porque, putz, aqui, como ele foi aqui muito rápido né ele vai se repetir aqui também na porque ele está nessa faixa que também ele foi menos de 0.5 então ele entra aqui na faixa não é como se eu tivesse aqui é sei lá é mais de uma requisição não é porque ele vai entrar em todos esses intervalos de tempo é se eu fizer aqui uma requisição não é porque ele vai entrar em todos esses intervalos de tempo se eu fizer aqui uma requisição ó agora eu vou chamar no process e aí eu dou um send request e aí eu venho aqui ela executa de novo mesma coisa é muito rápido na e tem é que o tempo de resposta é muito rápido quem não tem muito processamento certo então é muito rápido agora eu vou fazer o seguinte eu vou

**[09:09]** mudar aqui um pouquinho e aí eu vou fazer o seguinte eu vou pegar aqui e vou utilizar uma variável vou pegar aqui ó o app latência para botar aqui um intervalo um atraso simular uma latência eu vou pegar aqui e aí na execução vou botar aqui ó igual a 100 botar aqui é eu vou pegar aqui vou botar aqui a latência ou botar aqui igual a 100 e aí eu vou executar aqui eu vou simular um delei vou simular um atraso ali no meu process. E aí aqui, eu coloco aqui o teste request, dou um send. Olha lá, o meu response já mudou. Porque ele vai simular uma latência.

**[09:56]** Pô, mil segundos. E por aí vai. Certo? Olha lá. Ele vai simulando. E aí agora, se eu vir aqui e atualizar, olha lá como é que mudou. Olha aqui. Olha aqui como é que mudou o meu barra process. Aqui, se eu botar no raiz, vai ser a mesma coisa. Porque eu não tenho essa simulação na raiz. Ele é muito rápido. Agora, aqui já é diferente. Aqui, que foi realmente muito rápido, eu só tenho duas requisições. De um total, vamos ver aqui, de um total de 19 requisições. Um total de 19 requisições. Então, você vê que aqui, de 19 requisições, eu tenho aqui 19 que foram menos de 0.1, ou seja, todas as minhas requisições, elas levaram menos de 0.1, mas aqui 0.05, eu tenho já 11, então eu sei que aqui, eu tenho 8 requisições que estão aqui, que estão nesse intervalo aqui, que estão aqui.

**[11:07]** Eu tenho oito. Eu tenho oito requisições aqui, certo? Aqui para baixo, menos ainda. Então, percebe como é que funciona o histograma? Você vai trabalhar com buckets, você vai trabalhar com faixas, e aí você consegue montar o seu presente ali você com esse cara você consegue saber como é que tá ali o desempenho da sua aplicação certo só que você consegue fazer isso por amostragem E aí como eu disse o sumário ele não suporta aqui você só vai ter o Instagram mas como eu disse o Sumário ele funciona na ele é um dado já processado então você consegue pegar o Instagram processar na sua ferramenta e ter a informação da mesma forma ok bom então agora você viu aqui como montar, como instrumentar os três tipos de métricas que o OpenTelemetry suporta.

**[12:11]** O Counter, o Gauge e o Instagram. Agora, o que a gente vai fazer aqui? Eu tenho aqui o meu processo, eu já tenho tudo aqui funcionando. Agora, só para a gente finalizar aqui de uma forma legal. Só para a gente finalizar aqui legal esse capítulo. Vamos visualizar essa informação no Prometheus. Então, agora, próxima aula, a gente vai subir aqui o Prometheus. Subir tudo em containers. E ver esse cara funcionando aqui integrado com o Prometheus. Vamos lá.

---

← [Adicionando métricas Gauge](../m02-instrumentando-metricas/dp19-m02-a05-adicionando-metricas-gauge.md) · [Conferindo os dados no Prometheus](../m02-instrumentando-metricas/dp19-m02-a07-conferindo-os-dados-no-prometheus.md) →
