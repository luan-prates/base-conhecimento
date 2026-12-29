---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Service Mesh e Istio"
modulo: "Observabilidade"
aula: 4
titulo: "Instalação do Istio"
duracao: "09:19"
status: transcrita
conteudo_id: 1405
video_id: "1840377e-9dde-4e2f-bcf1-e75be67aecbd"
temas: []
---

# Instalação do Istio

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Service Mesh e Istio](../dp22-service-mesh-e-istio.md) › [Observabilidade](dp22-m03-observabilidade.md)

← [Introdução](../m03-observabilidade/dp22-m03-a03-introducao.md) · [Instalação da Aplicação](../m03-observabilidade/dp22-m03-a05-instalacao-da-aplicacao.md) →

## Transcrição

**[00:00]** Bom, então vamos fazer agora o processo de instalação do issue para esse nosso capítulo de observabilidade. Ah, Fabrício, mas eu já fiz a instalação do issue lá atrás e tudo mais. Sim, mas aqui nós vamos adicionar a nossa stack de observabilidade e configurar os providers que nós vamos utilizar. Então, vamos fazer aqui todo o passo a passo de novo. como um pré-requisito, basicamente a mesma coisa que nós tínhamos lá atrás. Preciso ter o cluster Kubernetes, que no caso pode ser local, pode ser na nuvem, pode ser datacenter. Aqui no caso, eu tenho já criado aqui um cluster Kubernetes utilizando o isho. Assim como a gente fez da última vez, você pode fazer do jeito que você quiser. Inclusive, eu vou disponibilizar o YAML de configuração do Kind e também aquele script que a gente utilizou no último vídeo de instalação também aqui. E aí, cara, vai por sua vontade aí o que você quer utilizar, ok? Então vamos lá fazer a instalação. Da mesma forma que eu fiz antes com você, eu vou disponibilizar aqui todos os arquivos de configuração. Vai estar aí embaixo pra você pegar, acompanhar e executar os comandos. Novamente, vou reforçar aqui pra você, esse ambiente aqui, ele é ambiente de estudo, ele é focado para fazer aqui as aulas, ele não é um ambiente de produção, ambiente de produção a gente vai ver mais na frente. Então eu tenho aqui todos os manifestos da stack de observabilidade, o Grafana, o Jäger, o Prometheus e também aqui o Chiari que a gente vai falar mais na frente. Ah, tem o Jäger aqui, quase que eu esqueci, a gente vai utilizar esses carinhas aqui.

**[01:52]** O que vai mudar em relação ao setup que a gente fez antes? O que vai mudar é que agora nós vamos fazer a configuração do Istio, não só definindo o profile de demonstração, mas também nós vamos adicionar o Istio Operator, que vai ser o objeto de configuração do issue que nós vamos utilizar para habilitar os nossos providers de observabilidade, nossas ferramentas de observabilidade. Antes de a gente executar, Eu quero mostrar pra você esse arquivo de configuração. Ele é um arquivo de manifesto, porque ele utiliza um CRD, então ele trabalha junto com o operador do isho.

**[02:43]** Eu vou declarar o API Version que é o install-issue.io, vou trabalhar aqui com o Kind Issue Operator e aqui eu tenho toda a parte de configuração, o meu Mesh Config que vai definir a configuração do meu Service Mesh. Esse primeiro cara é onde eu vou escrever aqui os logs de saída do Envoy. Esse carinha aqui, ele é muito importante, ó, esse Enable Prometheus Merge, ele é muito importante que ele diz que eu vou trabalhar com a coleta de métricas junto da minha aplicação. Vou juntar aqui as métricas da minha aplicação e também do Envoy. Vou habilitar também o Tracing e vou deixar habilitado aqui a configuração padrão de todos os sidecars do Envoy.

**[03:37]** Aqui eu estou deixando a configuração de sample, a taxa de amostragem do meu tracing. Isso aqui é importante para fazer com que eu economize aqui com armazenamento de dados do meu tracing. Quando eu boto aqui um sample de 100%, um sample de 100%, eu estou dizendo que todos os dados de tracing eu vou coletar. Então, quando eu coloco aqui 1, por exemplo, ele vai registrar e vai coletar só 1% das requisições. Quando eu coloco ali 2, 2%, 50% e por aí vai. Isso é uma questão de amostragem dos meus dados de tracing. Quando a gente tem ali um sistema onde eu tenho um volume maior de requisições, eu tenho que diminuir esse carinha.

**[04:23]** E aí aqui embaixo é o ponto mais importante, que é a configuração dos meus extensions providers. Quais são as ferramentas que eu vou deixar aqui disponíveis para serem utilizadas. No caso aqui, estou trabalhando com o IEG, que no caso vai trabalhar com o OpenTelemetry, que vai trabalhar com a porta 4317. E eu estou definindo aqui o service que ele vai enviar os dados. Então, é importante que o collector do IEG esteja configurado corretamente com o IEG que eu estou rodando aqui. No caso, é um IEG e o service... EagerCollector, o nome é EagerCollector, eu tô botando no namespace IstioSystem, botando aqui em Service, Cluster e Local. Então, é importante você ter isso definido, o endereço que ele vai enviar os dados para o Eager, ok? E aqui eu tô botando o full name.

**[05:27]** Eu gosto de colocar dessa forma, por mais que se eu colocar aqui ele vai interpretar o Issue System, mas eu gosto de colocar dessa forma aqui, ok? Então depois eu vou botar aqui o Prometheus. O Prometheus eu não preciso colocar nada porque os dados são enviados, ou melhor, o Prometheus vai coletar os dados ao invés de enviar. E aí eu tenho aqui também a configuração de OpenTelemetry, certo? E aqui eu estou deixando as configurações também de log que eu vou utilizar do Envoy, que vai ser ali registrado diretamente no std alt e também aqui eu tenho envio para o OpenTelemetry, beleza? Eu vou deixar essa documentação aqui toda Pronto aqui para você, eu vou deixar isso aqui tudo documentado, vou deixar aqui explicado para você cada um desses caras, o que é cada um, vou fornecer aí para você junto aqui com o material e aí a gente vai só seguir aqui com a instalação. Então vamos lá, eu vou executar aqui dentro do meu diretório, deixa eu entrar aqui Corretamente. Parará. Beleza. Aqui, ó. Legal. Eu tenho aqui o Istio CTR instalado. Tá aqui instalado, ó. Beleza. E aí eu vou executar o comando istio ctr install, passando aqui com o set o profile, que no caso vai ser demo, que a gente fez da última vez.

**[06:56]** e vou passar aqui o arquivo de configuração que vai ser esse IstioOperator.yml. Vou executar, e aí faz certo que dá certo, não é Istio, é Istio.ctl, executo, e aí ele vai fazer aqui o processo de instalação. Você quer instalar? Quero. Aí ele vai fazer aqui a instalação para mim. Esse processo demora um pouquinho, deixa ele terminar. Legal, ele terminou de fazer a instalação, E aí agora eu posso dar uma olhada aqui ó, kubectl getall-n isto system. Ah lá, beleza. Tem aqui tudo já instalado, certo? E eu vou agora... vir aqui e vou instalar de novo cubectl apply-f vou instalar aqui né os meus arquivos em emul com a stack de observabilidade cubectl apply-f vou colocar aqui tudo provavelmente aí vai dar erro ali por causa do issue operator mas vou botar aqui vamos botar cada um aqui mais fácil faz certo que dá certo né então beleza grafana e agger botar aqui o Kiari, era ruim de fazer porque tem o Kind aqui também, mas enfim vamos botar aqui tudo, vamos botar aqui o "-f", Prometheus, Grafana, Jäger, Kiari, Prometheus, deixa eu ver se está faltando aqui algum, 1, 2, 3, 4, beleza, ah, vamos botar aqui "-n", Istio, System, deixa eu ver o que aconteceu vamos ver aqui, apply-f, acho que eu botei aqui junto, vamos ver, ah lá, estava junto, beleza, aqui ó, agora ele foi, vamos ver aqui de novo, kubectl get all issue system, e aí, aqui ó,

**[08:45]** Legal. Ele fez aqui o processo de instalação de todos os elementos que eu preciso. Grafana, o issue egress, que eu também não vou precisar, o ingress, que a gente vai utilizar aqui, e o issued, o yager, o qiali e o prometheus. Certo? Então, agora, eu já tenho aqui instalado a minha stack necessária. Vamos para o próximo vídeo, para esse aqui não ficar muito grande. fazer a instalação também da aplicação que nós vamos utilizar. Vamos lá.

---

← [Introdução](../m03-observabilidade/dp22-m03-a03-introducao.md) · [Instalação da Aplicação](../m03-observabilidade/dp22-m03-a05-instalacao-da-aplicacao.md) →
