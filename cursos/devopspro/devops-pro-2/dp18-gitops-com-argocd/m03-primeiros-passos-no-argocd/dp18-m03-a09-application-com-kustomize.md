---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitOps com ArgoCD"
modulo: "Primeiros passos no ArgoCD"
aula: 9
titulo: "Application com Kustomize"
duracao: "07:47"
status: transcrita
conteudo_id: 1072
video_id: "35bd8f9b-c7cf-4dee-a6a3-6a98fd46796d"
temas: []
---

# Application com Kustomize

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitOps com ArgoCD](../dp18-gitops-com-argocd.md) › [Primeiros passos no ArgoCD](dp18-m03-primeiros-passos-no-argocd.md)

← [Definição de valores no Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a08-definicao-de-valores-no-application-com-helm.md) · [Repositório como Setup do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a10-repositorio-como-setup-do-argocd.md) →

## Conteúdo

Código Kustomize:

```yaml
apiVersion: kustomize.config.k8s.io/v1beta1
kind: Kustomization

namePrefix: appconversao-

resources:
  - deployment.yaml

commonLabels:
  environment: development
```

 

Manifesto do Conversão:

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: conversao
spec:
  selector:
    matchLabels:
      app: conversao
  template:
    metadata:
      labels:
        app: conversao
    spec:
      containers:
      - name: conversao
        image: fabricioveronez/conversao-temperatura:v1
        ports:
        - containerPort: 8080
---
apiVersion: v1
kind: Service
metadata:
  name: conversao
spec:
  selector:
    app: conversao
  ports:
  - port: 80
    targetPort: 8080
  type: LoadBalancer
```

## Transcrição

**[00:00]** Bom, então agora que você já aprendeu como fazer o deploy da sua aplicação utilizando o Application com o Manifesto, com o Helm, vamos aprender agora como utilizar o Customize. Se você não conhece o Customize, o Customize é um gerenciador de configuração para o Kubernetes, muito parecido com o Ansible, e o objetivo dele é você juntar diversos manifestos para montar um setup único, para montar um deployment único. Mas não é só isso, tá? Você consegue combinar diversos deployments, você consegue fazer várias combinações de configuração. É uma ferramenta muito eficiente para ajudar você a configurar os seus deployments no Kubernetes.

**[00:45]** Eu não vou abordar aqui o Customize, mas você pode dar uma olhada no Kubernetes Aplicações, que lá eu falo sobre o Customize e como utilizar ele, certo? Aqui o objetivo não é esse, aqui o objetivo é a gente trabalhar com o Customize já pronto. Então aqui eu vou fazer o seguinte. Eu vou compartilhar aqui a minha tela e eu vou mostrar aqui para você qual o setup que eu vou utilizar. Primeiro, eu vou ter que colocar todo o arquivo do Customize e o deployment aqui no repositório. No repositório, no repositório Git, que vai ser a minha fonte de verdade. Então, eu criei aqui um diretório para o K8S, o Kubernetes, com o Nginx e o WebColor, coloquei aqui o Prometheus, e agora eu vou fazer o seguinte, eu vou utilizar aqui mais um diretório que eu vou chamar de customize, certo?

**[01:49]** Dessa forma aqui. E aí, o que eu vou fazer aqui? Eu vou pegar aqui e vou criar o meu arquivo customize. E aí, para isso, eu vou chamar ele de customization, certo? Ponto yaml, ok? de customization certo? .yaml ok? E eu vou pegar aqui já um arquivo que eu tenho pronto do customize que basicamente vai fazer o deploy aqui de um manifesto, vai combinar aqui um manifesto para fazer o deploy, adicionando aqui o name prefix que vai pegar todos os objetos e juntar com esse prefixo e adicionando aqui o name prefix que vai pegar todos os objetos e juntar com esse prefixo e adicionar também aqui uma label em cada objeto que vai ser o environment development certo? e além disso eu tenho aqui o arquivo de deployment onde eu vou colocar para fazer o deploy do conversão temperatura que é uma aplicação que eu já utilizei em outros cenários, que é uma aplicação que eu já utilizei em outros cenários.

**[02:46]** E ele é uma aplicação em Node.js que converte Fahrenheit para Celsius, Celsius para Fahrenheit. Então, eu vou colocar aqui, deployment.yaml. Esse arquivo, tanto o customize quanto o deploy, vai estar aí embaixo para você pegar e utilizar, beleza? Legal. Então agora eu vou colocar aqui, vou fazer um commit, customize. Opa, beleza. Opa, customize. E vou subir esse carinha, certo? Beleza. Faço aqui o commit e ok. Funcionou aqui, já subiu. Agora que eu tenho o customize também lá no meu repositório, eu vou criar agora aqui o manifesto por application para fazer aqui a criação da minha aplicação no Argo CD e ele gerenciar.

**[03:38]** Então eu vou copiar essa parte aqui inicial e vou adicionar aqui o arquivo app-customize.yml, ok? Dessa forma. E agora eu vou fazer o seguinte, eu vou colar aqui essa parte inicial, vou tirar aqui o Prometheus, eu vou botar o Customize vou botar aqui melhor, vou botar na verdade conversão, né? que é realmente a aplicação e aí eu vou fazer aqui toda a configuração que eu já fiz aqui nos outros cenários, vou definir aqui o meu spec e aí eu vou definir o meu projeto, o meu project como default, eu vou definir o meu projeto, o meu project como default.

**[04:25]** Eu vou definir aqui também o source repo URL, que vai ser o endereço do meu repositório. E aí eu posso pegar aqui também do webcaller, por exemplo, ou de outros, de qualquer outra configuração. Vou colocar aqui para facilitar. configuração, vou colocar aqui pra facilitar vou colocar aqui também o meu target, certo? o meu target revision, e aí eu vou botar aqui o head certo? igualzinho eu fiz das outras vezes, não muda aqui praticamente nada, só realmente os valores, aqui o path, eu vou colocar o customize, deixa eu até copiar aqui a pasta certinho. Beleza. Vou colocar aqui, customize.

**[05:12]** Ok. E aí eu vou botar aqui o destino, que no caso vai ser o meu cluster Kubernetes. Inclusive o Copilot já me ajudou aqui, criando o namespace conversão e colocando aqui o meu servidor. E aí, beleza. Tão simples quanto isso. Então, eu venho aqui agora e executo. kubectl apply menos f app customize. Executo. Ele vai fazer aqui a criação. E agora, vamos lá. Vamos vir aqui no meu painel. E olha lá, ele vai fazer aqui a criação E agora, vamos lá Vamos vir aqui no meu painel E olha lá, ele já colocou aqui o conversão Então já está considerando ali para criar a aplicação Se eu der um sync aqui, vamos ver o que vai acontecer Vai funcionar? Não vai? Vamos ver Olha lá, deu erro Por que deu erro?

**[06:03]** Porque se a gente entrar aqui em synccFate, o que aconteceu? Eu esqueci de colocar aqui o namespace. Na verdade, não coloquei para você ver que vai dar esse erro. Vamos lá agora, ó, kubectl, create namespace, ok, beleza, criou. E aí agora a gente vai sincronizar aqui. Beleza, foi. Show de bola. Olha lá, já fez aqui o deploy para mim. E aí eu posso fazer aqui uma alteração no repositório. Posso vir aqui, por exemplo, no deployment e colocar aqui, por exemplo, réplicas. Vou botar aqui, sei lá, vai, 6. Boto aqui e adiciono.

**[06:51]** Boto aqui réplicas, beleza. Commit. Agora eu venho aqui, se eu der um refresh, ele já dá um out of sync. E aí, aqui o synchronize, ele vai fazer aqui todo o processo pra mim, certo? Então, dessa forma, você pode utilizar o application pra trabalhar com arquivo de manifesto, trabalhar com o Helm, e também pra trabalhar com o Customize. Então, agora, é a hora de você colocar em prática e exercitar no seu ambiente. Lembrando, todo esse setup que eu fiz aqui, eu fiz no Azure, eu utilizei o Cluster Kubernetes na nuvem, mas você pode fazer localmente sem problema nenhum, porque quem vai lá no repositório Git verificar o repositório e aplicar é o Argo CD e não o GitHub ou o Pipeline que a gente nem está utilizando aqui.

**[07:45]** Então, bota aí em prática.

---

← [Definição de valores no Application com Helm](../m03-primeiros-passos-no-argocd/dp18-m03-a08-definicao-de-valores-no-application-com-helm.md) · [Repositório como Setup do ArgoCD](../m03-primeiros-passos-no-argocd/dp18-m03-a10-repositorio-como-setup-do-argocd.md) →
