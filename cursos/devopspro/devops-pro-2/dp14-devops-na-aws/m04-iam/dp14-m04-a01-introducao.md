---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "IAM"
aula: 1
titulo: "Introdução"
duracao: "12:03"
status: transcrita
conteudo_id: 348
video_id: "6b5b6566-2e99-493e-b347-dedb53ffede1"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [IAM](dp14-m04-iam.md)

← [Como criar um orçamento e ser avisado](../m03-primeiros-passos-na-aws/dp14-m03-a03-como-criar-um-orcamento-e-ser-avisado.md) · [Criação de Usuário](../m04-iam/dp14-m04-a02-criacao-de-usuario.md) →

## Transcrição

**[00:00]** Bom, então agora vamos entender um pouquinho mais sobre um ponto fundamental quando a gente fala de AWS. Nós vamos falar agora sobre criação de usuários, gerenciamento de permissão, nós vamos falar sobre o Identity Access Manager, ou também chamado de IAM. Esse cara aqui é fundamental você entender quando você está começando na AWS. É fundamental você entender quando você está começando na AWS. Se você olhar aqui no meu painel da AWS, se você olhar aqui no console web da AWS, eu criei aqui a minha conta e tenho aqui o meu usuário Fabrício Veronese. Só que o que acontece? Esse usuário aqui é o usuário root, é o usuário raiz da minha conta.

**[00:48]** E para você conseguir trabalhar com a AWS da maneira correta, não é recomendado que você utilize esse usuário root. Porque esse usuário root tem acesso a todas as informações da sua conta, inclusive dados financeiros. as informações da sua conta, inclusive dados financeiros. Se eu entrar aqui em Big, em Dashboard, eu tenho aqui todos os dados financeiros referentes à minha conta. E normalmente quando você está trabalhando, ou está trabalhando com uma equipe, você não quer que necessariamente a pessoa que está administrando a infraestrutura tenha acesso a dados financeiros. Não faz sentido. Quem tem que ter acesso financeiro é você que é o usuário raiz. Então, por isso que a gente vai aprender primeiro essa parte de gerenciamento de identidade.

**[01:39]** E eu tenho alguns conceitos chaves quando a gente fala no IAM, que é o Identity e Access Manager. Eu tenho o conceito de User, eu tenho o conceito de Grupo, tenho o conceito de Role e tenho o conceito de Policy. Vamos começar aqui pelo último. Vamos falar primeiro sobre a Policy. A Policy é um objeto que define os acessos e os recursos da AWS. Ou seja, a policy é que vai determinar se o usuário, o grupo ou a role vai ter acesso a um determinado serviço ou a um determinado objeto da AWS. A policy pode ser vinculada a um user, a um grupo ou uma role.

**[02:28]** Acabei dando um spoiler agora quando estava explicando. E a policy, ela nada mais é do que um arquivo JSON. Então, a construção de uma policy, ela é baseada em arquivos JSON. Você pode utilizar policies que já existem ou você pode utilizar as suas. Você pode criar a sua estrutura de policy. Pô, Fabrício, então já tem policies existentes? Eu já posso utilizar algumas pré-determinadas? Pode. Você pode e você vai ter isso no seu dashboard. Esse cara aqui é a listagem de políticas de policies que você tem disponíveis. Então eu tenho aqui Administrator Access, você tem o Power User Access, Read Only Access.

**[03:21]** Read-only access. Você tem diversas policies que você pode utilizar. Cara, você tem diversas policies que você pode utilizar. E se você expandir essa policy, cada uma delas, a gente vai fazer isso daqui a pouquinho, você vai ver essa estrutura aqui de JSON. E o que significa essa estrutura? Essa estrutura vai ter ali a versão, o versionamento, vai ter o statement, que é justamente a lista de permissões que você vai dar. E essas permissões, ela tem aqui alguns campos que você vai preencher. Que é, primeiro, o efeito. Você vai dizer se é um efeito de permissão ou de negação. Você pode botar aqui um allow ou deny, que você vai, na verdade, remover ali o acesso a algum determinado objeto ou um conjunto de objetos.

**[04:15]** Você tem as ações, que é justamente quais ações que você quer dar. Permissão ou você quer dar ali a negação de acesso e aí aqui no caso você pode utilizar é o asterisco pra você generalizar você consegue utilizar aqui de forma wildcard onde você coloca que é esse cara aqui essa policy ela vai ter o efeito de permissão de todas as ações referentes a um S3. E aí você pode também colocar de forma separada, onde você dá aqui a ação de Get, que é para você obter um determinado objeto, para você listar, para você criar e por aí vai.

**[05:01]** Você pode colocar diversas ações. E o Resource, que no caso é o recurso que você vai dar permissão ou não. Pô, Fabrício, mas como é que eu defino esse recurso? A Amazon, a AWS, ela tem uma estrutura de nomeação que é chamada de Amazon Resource Name, que é a nomeação de recursos na AWS, na Amazon, onde você tem essa estrutura aqui, ó, o ARN, partition, service, região, account ID, resource ID, certo? Esses caras, essa estrutura aqui vai definir qual vai ser o resource name que você vai utilizar.

**[05:49]** E aí, cada um deles significa um elemento na AWS. O partition representa qual é o grupo de região que a sua conta pertence. Hoje você pode utilizar três tipos diferentes de região. A AWS, que são as regiões da AWS. As regiões da AWS na China, que é o AWS-CN. O AWS-US-GOV, que são regiões governamentais da AWS. Basicamente, se você não está na China, se você não está trabalhando ali para um órgão do governo que tem a região na AWS, você vai utilizar o AWS puro. Depois você tem o service, que é o nome do serviço que identifica o produto na AWS. Depois vai ter a região, que vai ser ali o código da região, o account ID, que vai ser o ID da sua conta na AWS e o resource type, que vai ser o tipo de sua conta na AWS e o resource type, certo?

**[06:45]** Que vai ser o tipo de recurso. Em seguida, você vai ter o resource ID, que é o nome do recurso. Sendo que alguns recursos, eles incluem também o recurso pai no formato onde você coloca o sub-resource type, né? O sub-tipo de recurso, e depois o recurso em si. Você pode ter outro recurso em seguida, ou você pode colocar ele todo completo. Um exemplo aqui, alguns exemplos na verdade, é esse aqui, onde eu tenho o AWS, eu tenho aqui o tipo que é o IAM eu tenho o meu account ID, eu tenho aqui depois o qual é o resource, que no caso vai ser o user e o nome do usuário aí eu tenho aqui também para VPC, tenho aqui também para usuários e para grupo, e aqui é a mesma coisa, eu posso botar aqui o yield card para representar aqui que eu estou querendo pegar todos os recursos daquele tipo, certo?

**[07:48]** Depois que eu tenho definido a minha política, a minha policy, eu vou definir também os meus usuários, os meus users. E o que é usuário? Usuário é um usuário. Vai ser você, vai ser alguém da sua equipe, vai ser o profissional DevOps. E aí você pode ter diversos usuários, como eu tenho aqui. Dev1, Dev2, tem o Ops1, tem o Dev3 e tem o Ops2. E aí você vai criar eles individualmente. Chegou uma pessoa nova na sua equipe, você vai lá e vai criar um user, vai criar um usuário para essa pessoa. Não compartilhe usuários quando a gente fala em serviço de nuvem. Isso daí é um dos princípios básicos de segurança. Se você, cara, cria um usuário coringa para todo mundo utilizar, brother, para com esse negócio. Vai lá e cria os usuários individualmente certo e cara quando a gente tem ali é diversas pessoas trabalhando na nossa equipe é muito comum a gente criar também grupos de usuário né então eu vou ter aí diversos profissionais diversos usuários trabalhando como desenvolvedores faz muito sentido agrupar esses profissionais em grupos de desenvolvedores, grupos de operação, grupos de DevOps, grupos de engenheiros de cloud e por aí vai.

**[09:15]** Então, crie sempre o usuário e depois crie o grupo. Por que isso? Para facilitar a organização. Eu vou mostrar depois isso na prática aqui, certo? E aí, entra um outro elemento do IAM que muita gente tem dúvida, que são as roles. O que é uma role? A role é a permissão que você dá a um serviço da AWS. Mas, Fabrício, o que é um serviço na AWS? Qualquer elemento que você cria na AWS, ele pode ser considerado um serviço. Por exemplo, você criou uma instância EC2, você criou uma máquina virtual na AWS. Ela é um serviço e você pode vincular uma role para esse cara.

**[10:05]** Mas, Fabrício, por que eu faria isso? Por que eu criaria uma role para vincular a uma máquina virtual? Qual o sentido disso? Vamos lá, imagina o seguinte cenário. Você tem ali uma máquina virtual que está rodando um Jenkins, que está rodando a ferramenta de pipeline CICD da empresa. Se você está trabalhando com Kubernetes, se você está trabalhando com execução de containers, provavelmente essa pipeline CICD, essa ferramenta Jenkins, vai ter que subir imagens de containers para um ECR. Então, o que vai acontecer? containers para um ECR. Então, o que vai acontecer? Essa máquina virtual, ela precisa ter acesso a um serviço ECR, a o seu repositório de imagens de containers da AWS, é uma instância, um serviço específico, certo? É aí que entra a role, por quê? Porque você vai criar uma role, vincular essa máquina EC2 para quê?

**[11:07]** Para que você pegue uma policy de permissão de acesso ao SR e vincula esse cara. Então, é para isso que serve a role. Para que você comece a dar permissão de acesso de um serviço a outro da AWS. Nesse caso aqui, que a EC2, a máquina virtual que está rodando a sua ferramenta de pipeline, se a ICD tem a permissão de subir uma imagem na sua máquina, ou melhor, no seu repositório SCR, no seu Elastic Container Rage. A gente vai ver muito disso na prática, quando nós trabalharmos lá com a construção de pipelines CICD, subindo no Cluster Kubernetes. O Kubernetes utiliza também esse conceito de role para trabalhar ali com os nós do Cluster Kubernetes.

**[12:00]** A gente vai ver bastante isso aqui, certo?

---

← [Como criar um orçamento e ser avisado](../m03-primeiros-passos-na-aws/dp14-m03-a03-como-criar-um-orcamento-e-ser-avisado.md) · [Criação de Usuário](../m04-iam/dp14-m04-a02-criacao-de-usuario.md) →
