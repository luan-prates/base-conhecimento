---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura do projeto prático - Codeflix"
modulo: "Visão geral"
aula: 13
titulo: "Desenvolvimento e deploy"
duracao: "05:37"
status: transcrita
conteudo_id: 7617
video_id: "bd82c1f7-3c48-433b-ab03-2a5258414d94"
temas: []
---

# Desenvolvimento e deploy

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura do projeto prático - Codeflix](../f329-arquitetura-do-projeto-pratico-codeflix.md) › [Visão geral](f329-m01-visao-geral.md)

← [Autenticação](../m01-visao-geral/f329-m01-a12-autenticacao.md) · [Diagrama C4 do sistema](../m01-visao-geral/f329-m01-a14-diagrama-c4-do-sistema.md) →

## Transcrição

**[00:00]** E agora, meu povo, a gente vai falar sobre ambientes de desenvolvimento e esse nosso processo de como que a gente vai trabalhar. E como você já consegue olhar ali na imagem do lado direito, o seguinte, a gente vai trabalhar com Docker, é isso mesmo, o Docker ele vai fazer parte de todo o nosso processo. Então o Docker ele é protagonista do nosso ambiente de desenvolvimento, porque a gente vai utilizar o Docker tanto para subir RabbitMQ, para subir Kafka, Kafka Connect, para subir aplicação, para subir os nossos bancos de dados, para subir Elasticsearch, então a gente vai precisar muito do Docker para nos ajudar, então ele vai permitir rapidamente a criação do nosso ambiente, ele vai garantir inclusive que o nosso ambiente eles vão ser os mesmos.

**[00:49]** Um outro ponto importante é que ele vai nos ajudar na criação de diversos componentes e o mais bacana é que através do Docker ali, a gente também vai ter a capacidade de gerar builds, gerar imagens para que a gente consiga fazer testes ali em ambientes de produção. Legal? E falando em gerar builds em relação a isso, a gente vai falar algo super importante que é referente a parte de CI e CD, ou seja, Continuous Integration e Continuous Deployment ou Continuous Delivery. Então o que acontece aqui? A nossa ideia é que para cada microserviço nosso, a gente vai ter no final das contas uma pipeline criada, ou seja, para cada pull request que a gente fizer para um branch de develop, por exemplo, para um branch de development, o que vai acontecer?

**[01:41]** A gente vai iniciar nossa pipeline de CI e essa pipeline de CI a gente vai trabalhar com GitHub Actions, a gente sabe que existem diversas opções, tem para trabalhar com GitLab, com o Cloud Build, CircleCI, tem o Azure DevOps, mas a gente vai trabalhar um bem genérico, funciona muito bem, e daí se você tiver uma necessidade muito forte, você pode trocar e utilizar a da sua preferência, mas do que a gente está dando suporte aqui e o que a gente está ensinando é o GitHub Actions. Legal? Então o que acontece? O nosso processo de CI vai ser capaz de subir uma aplicação usando o Docker, executar os testes da nossa aplicação, então todas as nossas aplicações terão testes, eventualmente a gente pode rodar um Sonar Cube ali para ele verificar débitos técnicos, segurança ali na nossa aplicação, e caso rolar o merge dessa pull request, no master, por exemplo, a gente faz o processo de CD, e esse processo de CD a gente vai fazer um pouco diferente utilizando recursos de GitOps juntamente com o Argo CD, então isso aí vai ser algo extremamente interessante que você vai aprender durante todo esse processo, legal?

**[02:53]** Nesse processo todo aí de CD, a gente vai gerar a nossa imagem Docker, baseado em todo aquele processo que rodou, e a gente vai subir essa imagem num container registry para armazenar essa imagem lá dentro, e daí quando a gente for montar um ambiente, por exemplo, no Kubernetes da vida, ele vai baixar essa imagem ali no nosso processo de CD. Esse deploy da aplicação, para rodar no ar essa aplicação, ela vai rodar utilizando o Kubernetes, que é um orquestrador de containers, que você vai aprender e vai trabalhar aí que vai ajudar a gente demais durante todo esse processo, legal? E falando em orquestrador de containers e Kubernetes, tá aqui como é que esse cara vai funcionar, né?

**[03:45]** A gente vai trabalhar com clusters no formato gerenciado, tanto na AWS quanto na Azure quanto no GCP, a gente também vai trabalhar com infra-s code, a gente vai criar esses clusters de forma automatizada, a gente vai fazer o deploy da nossa aplicação no Kubernetes, a gente vai verificar se a nossa aplicação está pronta para ficar disponível no Kubernetes utilizando probes de startup, de readiness, de liveness, para self-healing, a gente vai ativar aí nesses deployments o HPA, que é Horizontal Pod Autoscaler, para a gente conseguir fazer o processo de escala horizontal de todas as nossas aplicações, tá? E como eu disse aqui para você, a gente vai utilizar esses cloud providers aqui, tá?

**[04:34]** Então a gente vai subir todos os nossos clusters de Kubernetes utilizando infra-s code, trabalhando com recursos do Terraform e o Ansible, a gente vai utilizar a AWS, GCP e Azure, tá? E lembrando galera, e isso é muito importante, tá? Isso aqui não é um curso de AWS, ele não é um curso de Azure, não é um curso de GCP, tá? A gente vai utilizar esses recursos para a gente conseguir fazer o deploy da nossa aplicação. Então basicamente, a grande parte dos recursos que a gente vai utilizar nesse cloud provider vai ser o que, no final das contas, vão ser baseados ali no nosso Kubernetes, no nosso Kubernetes, né? Um EKS, um AKS, um GKE, aí que são os clusters para cada aplicação.

**[05:24]** Então basicamente é essa a ideia que a gente vai trabalhar para fazer todo o processo de deploy, de CI, de CD, e tudo mais na nossa aplicação. É isso aí então.

---

← [Autenticação](../m01-visao-geral/f329-m01-a12-autenticacao.md) · [Diagrama C4 do sistema](../m01-visao-geral/f329-m01-a14-diagrama-c4-do-sistema.md) →
