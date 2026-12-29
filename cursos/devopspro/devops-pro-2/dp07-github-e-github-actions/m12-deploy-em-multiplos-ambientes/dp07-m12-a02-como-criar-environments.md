---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Deploy em Múltiplos Ambientes"
aula: 2
titulo: "Como criar environments"
duracao: "07:35"
status: transcrita
conteudo_id: 938
video_id: "a2a0316c-6562-4f64-baaf-de29c31f4ef6"
temas: []
---

# Como criar environments

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Deploy em Múltiplos Ambientes](dp07-m12-deploy-em-multiplos-ambientes.md)

← [Introdução](../m12-deploy-em-multiplos-ambientes/dp07-m12-a01-introducao.md) · [Construção da Pipeline](../m12-deploy-em-multiplos-ambientes/dp07-m12-a03-construcao-da-pipeline.md) →

## Transcrição

**[00:00]** Então vamos lá, vamos começar aqui na prática a criar o nosso deploy em múltiplos ambientes. Mas primeiro vamos entender como vai ser feito esse deploy, qual vai ser a estrutura que eu vou utilizar. Eu poderia fazer aqui esse deploy de algumas formas diferentes. Eu poderia criar aqui um cluster Kubernetes, um K8S aqui de homologação. Um K8S aqui de homologação. Homologação. E fazer o deploy aqui, tanto no de homologação, quanto no de produção. Certo? Aqui, clusters Kubernetes separados. É claro que eu vou utilizar também o conceito de namespace aqui. Cada ambiente, independente se vai ser em clusters Kubernetes separados ou não, eu vou ter aqui o namespace para separar. Se você não sabe esses conceitos de namespace do Kubernetes, eu recomendo que você assista ao curso de Kubernetes Aplicações pra você entender melhor esse conceito de separação de ambiente no Kubernetes.

**[01:08]** Mas eu poderia fazer dessa forma, tendo aqui um cluster Kubernetes com homologação e outro pra produção criando o namespace pra cada um deles, é claro, ou, que é o que a gente vai fazer aqui, eu ter um cluster Kubernetes apenas e separar aqui os ambientes por namespace. Pô, Fabrício, mas o ideal não é ter ali um cluster de produção separado? Sim, mas como a gente está aqui num ambiente mais simples, um ambiente de demonstração, eu vou fazer dessa forma para você não ter que criar dois clusters Kubernetes para isso. A gente vai utilizar só um cluster Kubernetes, que é o que a gente tem aqui. Beleza? Então, vamos lá. Então, para isso, o que eu vou fazer? Eu vou vir aqui no meu repositório, primeira pipeline de CI, e eu vou fazer o seguinte.

**[01:58]** Vou vir aqui em settings e começar a fazer as configurações de environment. começar a fazer as configurações de environment mas antes vamos fazer o seguinte eu vou vir aqui no secret variables do repositório porque porque eu vou ter aqui é três secret eu tenho docker hub token o docker hub username é que é o nome do usuário do docker hub e eu tenho k8s config o docker hub token e o username eles vão ficar aqui no repositório mesmo porque porque eles fazem parte do processo de CI que é aqui o processo de integração continua onde eu crio a imagem e subo para o repositório agora o K8S config ele é utilizado aqui no deploy, no meu continuous deployment, que inclusive é reaproveitado já, já está aqui separado, com o workflow call, onde ele chama aqui o K8s config.

**[02:53]** Então, esse cara, ele não pode estar aqui no repositório, porque agora eu vou tratar ele em múltiplos ambientes. Mas Fabrício, você não vai utilizar aqui o mesmo k8s config né porque vai utilizar o mesmo que eu chego na net sim mas eu vou me deixar pronto caso eu queira mudar o meu que eu chego na net queira separar é só eu simplesmente no environment lá que eu vou trabalhar separado colocar e vai dar tudo certo. Não faz sentido deixar esse cara aqui. E como eu vou trabalhar também com o namespace, eu preciso especificar no meu environment o namespace que eu vou utilizar. Mas como não é um dado necessariamente sensível, eu vou botar ele como variable, porque aí a gente trabalha com os dois conceitos, o conceito de secret e também o de variables. Então, vamos fazer isso aqui, vamos trabalhar aqui dessa forma. Então, eu vou já deletar esse cara aqui, eu já vou até abrir aqui um notepad para colar aqui o nome certinho, para eu copiar e colar sem problema, e eu vou deletar aqui o k8s-config. Então, deletei aqui. E agora a gente vai criar os environments.

**[04:07]** Eu poderia vir aqui direto. Tá em Management, Environment Secrets. Vamos vir por aqui. Um atalhozinho. Beleza. Então, aqui em environments, eu já vou criar o meu novo environment. O meu novo ambiente. E aí, eu vou criar aqui primeiro homologação. Certo? Não vou colocar acento, nada disso, que eu não quero ter esse problema lá na pipeline. E vou configurar o meu primeiro ambiente. Aqui eu não vou mexer em nada, não vou colocar nenhuma regra de proteção, nada disso. Vamos fazer isso lá no final. E aí eu vou adicionar aqui a minha secret no meu environment. Depois a gente vai botar também no variable. Então eu vou colocar aqui k8s config para a gente poder fazer aqui a configuração e agora eu vou vir aqui também e pegar o meu arquivo config do kubernetes então aqui barra ponto kubi config opa aqui tá certo kubi config certo opa não tem permissão permissão denied permission denied bom deixa eu abrir aqui um outro terminal vamos ver aqui beleza que code barra kubi config algum problema ali no meu terminal beleza abriu aqui agora eu vou colocar aqui meu k8s config beleza já configurei aqui e agora vou botar minha variable eu vou chamar de app underscore

**[05:49]** namespace e aqui no caso vou botar o namespace que vai ser vou botar homologação adicionei aqui ok então agora eu tenho parametrizado o meu kubernetes config e eu tenho aqui também o meu app namespace. E feito isso, show de bola, vou agora adicionar aqui o novo environment, que vai ser produção. Você vê que ele já mostra aqui, uma secret, uma variable, depois ele vai mostrar aqui a proteção também, quando a gente fizer, produção, configure environment Environment E aqui, mesma coisa Vou adicionar aqui o Secret Que vai ser também o meu arquivo kubiconfig Vou adicionar aqui Vou adicionar também aqui a Variable Que no caso vai ser Produção Beleza, adicionei Show de bola Então agora eu criei aqui os meus ambientes os meus environment tem aqui o k8s config e o app namespace agora eu preciso também criar o namespace aqui no kubernetes então vou vir aqui e executar o kubectl get namespace só tem os defaults e agora eu vou vir aqui ctr create namespace vou botar aqui homologação beleza e aqui também produção ok show de bola então agora criado aqui os meus ambientes criado aqui os meus ambientes, criado aqui os meus namespaces no Cluster Kubernetes,

**[07:30]** vamos para a alteração agora do nosso workflow, da nossa pipeline.

---

← [Introdução](../m12-deploy-em-multiplos-ambientes/dp07-m12-a01-introducao.md) · [Construção da Pipeline](../m12-deploy-em-multiplos-ambientes/dp07-m12-a03-construcao-da-pipeline.md) →
