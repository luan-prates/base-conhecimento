---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 2
titulo: "Terraform e seus concorrentes"
duracao: "04:34"
status: transcrita
conteudo_id: 237
video_id: "8bd9e600-b99a-42ab-a2ed-55dade70ef77"
temas: []
---

# Terraform e seus concorrentes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Introdução](dp12-m01-introducao.md)

← [Infraestrutura como Código e Terraform](../m01-introducao/dp12-m01-a01-infraestrutura-como-codigo-e-terraform.md) · [Hashicorp Configuration Language](../m01-introducao/dp12-m01-a03-hashicorp-configuration-language.md) →

## Transcrição

**[00:00]** Mas antes da gente continuar a falar sobre terraform, vamos entender sobre outras ferramentas de infraestrutura como código e o papel delas também no mercado. Porque é muito comum eu receber o tipo de pergunta que é o seguinte, o que é melhor Fabrício, terraform ou Ansible? E para responder essa pergunta é importante a gente entender o seguinte, existem dois tipos diferentes de ferramentas de infraestrutura como código a ferramenta de infraestrutura como código que vai atuar como provisionador que vai ser uma ferramenta de provisionamento de infraestrutura e ferramentas de gerenciamento de configuração e aí que entra o terraforme e o Ansible. Porque, na verdade, o Terraform é uma ferramenta de provisionamento de infraestrutura.

**[00:50]** E o que significa isso? A ferramenta de provisionamento de infraestrutura, ela declara os elementos de infraestrutura e está ligada, está relacionada à criação de recursos, criação de infraestrutura. Então, o Terraform vai criar seus elementos de infraestrutura. Então, o Terraform ele vai criar seus elementos de infraestrutura no Cloud Provider ou também no seu ambiente Marimetal, se você estiver utilizando lá VMware, Proxmox, enfim, ferramentas que são compatíveis ali com o Terraform. Então, qualquer recurso que você queira criar, você vai utilizar o Terraform. Já ferramentas de gerenciamento de configuração, que aí sim entra o Ansible, ele vai fazer a configuração dos recursos que você criou com o Terraform.

**[01:37]** Então, na verdade, o Ansible e o Terraform não vão competir. Porque quando nós falamos de ferramentas de gerenciamento de configuração, eu estou relacionando a configurar os recursos que eu criei com a ferramenta de provisionamento de infraestrutura. Então, na verdade, o Terraform e o Ansible, eles não competem entre si. Na verdade, eles são grandes aliados, eles se complementam. Assim como o Docker e também o Kubernetes eles não concorrem ali entre si ah Fabrício, mas isso significa que não existe concorrente para o Terraform? Não é isso, você tem aí algumas ferramentas que também podem fazer o que o Terraform faz como por exemplo o Pulum o Pulum ele tem uma outra abordagem porque você consegue criar a sua infraestrutura como código com linguagem de programação.

**[02:29]** Você pode utilizar Python, você pode utilizar .NET, você pode utilizar Java, Go, enfim. Você pode utilizar código realmente de linguagem de programação. Eu particularmente não gosto dessa abordagem. Por quê? Porque você perde muita padronização. Porque uma equipe utiliza Python, outra equipe utiliza Go, outra equipe utiliza C Sharp e aí, cara, vira uma bagunça, vira uma cagada. E fora outro detalhe, você consegue hoje utilizar também o Terraform com linguagem de programação utilizando o Cloud Development Kit, o CDK, que é justamente uma biblioteca para você utilizar linguagem de programação com o Terraform.

**[03:15]** Mas, novamente, na minha opinião, você perde muito padronização para criar a sua infraestrutura. para criar a sua infraestrutura. Eu gosto de seguir o HashCorp Configuration Language, que é justamente o que eu vou abordar aqui no módulo de Terraform, já que é o padrão utilizado hoje no mercado. Existe também o Crossplane, que é uma outra ferramenta de infraestrutura como código para provisionamento, onde você utiliza junto com o Cluster Kubernetes. O Cluster Kubernetes vira uma ferramenta para gerenciamento de plataforma, onde você também utiliza ele para criar a sua infraestrutura como código, você criar a sua infraestrutura utilizando o código.

**[04:01]** O Crossplane utiliza o recurso chamado custom resource definition do kubernetes ele vai CRDs onde você consegue provisionar a sua infraestrutura declarando em manifesto do kubernetes ele também é bem legal gosto bastante da abordagem dele mas não é muito utilizado no mercado ainda então o foco aqui é realmente o terraform então agora vamos seguir ali e realmente aprender o hashcorp configuration language como você vai provisionar a infraestrutura no terraform

---

← [Infraestrutura como Código e Terraform](../m01-introducao/dp12-m01-a01-infraestrutura-como-codigo-e-terraform.md) · [Hashicorp Configuration Language](../m01-introducao/dp12-m01-a03-hashicorp-configuration-language.md) →
