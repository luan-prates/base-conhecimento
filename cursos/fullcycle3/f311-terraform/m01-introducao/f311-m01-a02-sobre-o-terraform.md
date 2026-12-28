---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Introdução"
aula: 2
titulo: "Sobre o Terraform"
duracao: "05:58"
status: transcrita
conteudo_id: 7286
video_id: "a3f8041c-81c5-4c95-84e4-a5041e936a21"
temas: []
---

# Sobre o Terraform

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Introdução](f311-m01-introducao.md)

← [Introdução](../m01-introducao/f311-m01-a01-introducao.md) · [idempotência](../m01-introducao/f311-m01-a03-idempotencia.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora nesse vídeo eu quero falar um pouco melhor pra você do Terraform, o que ele faz bem, o que ele não faz tão bem, quais são as alternativas para essas situações e o que você pode esperar inclusive aqui desse módulo, o que a gente vai fazer e como que a gente vai fazer. Maravilha? Então vamos lá, vamos entender um pouco melhor sobre o Terraform. Eu falei no vídeo anterior sobre IAC, Infrastructure as Code, e o Terraform faz exatamente isso, você consegue através de um manifesto, de um arquivo de configuração, conseguir fazer com que o Terraform provisione a sua infraestrutura, o Terraform consiga instalar serviços na sua infraestrutura e que o Terraform também consiga fazer configurações aí na sua infraestrutura. Mas uma coisa que eu aprendi nesse mundo, eu acredito também que você já passou por algumas situações, é que não dá pra ser bom em tudo, e é a mesma coisa que pelo menos até o momento acontece com o Terraform.

**[01:03]** Apesar do Terraform conseguir provisionar, instalar, configurar a sua infraestrutura, o Terraform de forma geral, ele não faz bem tudo isso, e eu sei que você deve ter algumas perguntas, poxa, quem que faz bem? O que ele faz bem? O que ele não faz bem? Então vamos começar e vamos entender um pouco melhor. Primeiramente, o Terraform é uma ferramenta open source, foi criada pela Hashcorp, que é uma das empresas mais fantásticas, principalmente quando a gente está falando aí nesse mundo maluco de infraestrutura, DevOps, SRE, então você vai perceber que a Hashcorp fez o Terraform, ela fez o Node, o Nomad, ela fez o Vault, ela fez o Consul, ela fez o que mais?

**[01:54]** O Waypoint, então assim, tem muita coisa interessante e de ferramentas espetaculares aí que a Hashcorp fez. O Terraform, ele é desenvolvido em Golang, é uma linguagem bem comum que a Hashcorp utiliza, e ele veio aí pra facilitar nossa vida. O grande ponto é que o que o Terraform faz de melhor aí pra gente é o que? Provisionar a nossa infraestrutura. E o que que significa, no final das contas, provisionar a nossa infraestrutura? É pegar todos os nossos componentes da nossa infra e conseguir fazer com que esses componentes sejam criados no seu Cloud Provider ou até mesmo em plataformas PaaS e etc.

**[02:43]** Agora o grande ponto é que quando eu falo em componentes, você deve estar pensando, como assim componentes? Eu sou servidor, eu sou banco de dados? Também, mas também componentes mais baixo nível. Por exemplo, pra você criar uma máquina, por exemplo na AWS, não adianta só querer criar uma máquina, você precisa de uma VPC, você precisa de Security Group, você precisa de Subnet, você precisa de Internet Gateway. Então tem diversos componentes que você precisa para que eles fiquem totalmente amarrados e totalmente configurados de acordo com o que você precisa, inclusive atendendo tudo o que você coloca como regras e normas de segurança. Então o que o Terraform faz de melhor hoje em dia, é exatamente isso. E o mais bacana disso é que o Terraform não é uma ferramenta que foi criada, por exemplo, para trabalhar com Amazon. O Terraform é uma ferramenta que tem diversos Providers. O que isso significa? Providers significa uma camada de abstração que faz com que eu consiga me conectar com diversos tipos de Clouds e diversos tipos de serviços. Então, por exemplo, se em algum momento eu quiser trabalhar com a AWS, eu vou utilizar um Provider da AWS. Olha só que interessante. Mas, se ao mesmo tempo eu precisar trabalhar no Google, eu vou utilizar um Provider do Google. Se eu precisar trabalhar diretamente para mexer e utilizar um Cluster Kubernetes, eu vou utilizar um Provider do Kubernetes. Então essa que é a ideia super bacana

**[04:26]** do Terraform. Por outro lado, o que acontece? Um dos conceitos mais importantes que uma ferramenta dessa pode ter, é um conceito chamado de Indepotência. E para que você consiga entender um pouco melhor, o que eu resolvi fazer? Resolvi gravar um vídeo específico, que vai ser o nosso próximo vídeo, para falar sobre duas coisas. Quais são essas duas coisas nesse ponto? A gente tem que falar sobre Indepotência e nós temos que falar sobre Imperatividade e também sobre Declaratividade. Não sei nem se essa palavra existe, mas vai ficar mais claro para você quando a gente for no nosso próximo vídeo. Então, fique tranquilo, fique tranquila, aproveite, vai ter muita coisa prática aqui nesse módulo e eu estou super empolgado para levar você nessa jornada. Mas, obviamente, como sempre, eu sempre prefiro passar os principais fundamentos de tudo, para que você não fique boiando na hora que a gente for trabalhar realmente na prática com Terraform. Eu preciso que você seja sólido, seja sólida, antes de você colocar a mão na massa, para que você consiga entender as coisas de uma forma mais clara. Maravilha? Então, vamos lá, vamos aí para o nosso próximo vídeo.

---

← [Introdução](../m01-introducao/f311-m01-a01-introducao.md) · [idempotência](../m01-introducao/f311-m01-a03-idempotencia.md) →
