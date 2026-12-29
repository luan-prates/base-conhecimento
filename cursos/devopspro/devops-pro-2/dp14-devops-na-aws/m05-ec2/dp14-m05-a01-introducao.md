---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "EC2"
aula: 1
titulo: "Introdução"
duracao: "08:57"
status: transcrita
conteudo_id: 351
video_id: "2441bb29-d61f-4dbe-81e1-8af60d46d559"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [EC2](dp14-m05-ec2.md)

← [AWS CLI](../m04-iam/dp14-m04-a04-aws-cli.md) · [Criando uma máquina Windows](../m05-ec2/dp14-m05-a02-criando-uma-maquina-windows.md) →

## Transcrição

**[00:00]** Bom, galera, então agora que você já sabe como gerenciar o permissionamento na AWS, já criou usuário, já criou grupo, definiu a senha, botou autenticação por múltiplos fatores, eu quero falar com você sobre o primeiro recurso da AWS. Eu quero falar com você sobre o EC2. O EC2 é o serviço de virtualização de máquinas virtuais da AWS. Ele foi um dos primeiros serviços criados pela AWS. Ele permite a criação de máquinas virtuais, tanto Linux quanto Windows e Mac. Então, cara, você precisa de uma máquina Windows para trabalhar? Você pode criar um SE2. Você precisa de uma máquina Linux para trabalhar, você pode criar um EC2.

**[00:45]** Se você quer trabalhar com Mac OS, você pode criar também um EC2 utilizando o serviço da AWS. Além de poder trabalhar com Windows, Linux e Mac, você pode escolher a arquitetura de processadores. Você pode trabalhar com um processador de 64-bits x86, que é o classicão Intel AMD, ou você pode também trabalhar com o ARM, que é a arquitetura de processadores da Apple. Não necessariamente você vai utilizar o processador Apple, mas é semelhante a arquitetura de processadores da Apple e também muito semelhante ao dos celulares. Essa nova arquitetura tem um poder computacional bem interessante e também uma economia energética maior.

**[01:36]** Tem diversos projetos hoje que adotam o ARM ao invés do x86. Depende de cada caso, você tem que analisar qual que você vai utilizar, mas você tem a opção. Você pode utilizar o x86 ou você pode utilizar o ARM. A cobrança do EC2 é feita por segundo, mas você deve ter consumido no mínimo 60 segundos. O que acontece? A cobrança em si do EC2 vai ser cobrada, o taxímetro da AWS vai estar rodando a cada segundo para te cobrar. Mas você tem que ter um consumo mínimo de 60 segundos. Então vamos dizer o seguinte, você ligou uma máquina, você criou uma máquina virtual, uma EC2, e 10 segundos depois você viu que não era essa máquina que eu queria, era outra.

**[02:35]** Não importa, ele vai te cobrar ali 60 segundos. Passaram ali os 60 segundos, você vai ser cobrado os 60 segundos iniciais, claro, e também os segundos em seguida. Então, a partir dos 600 segundos, você é cobrado ali a cada segundo. Então, cara, com o EC2 você tem uma otimização de gasto e de custo muito enxuta, né? Porque ele vai te cobrar exatamente mesmo o que você tá realmente consumindo, né? Não tem aquela gordura, vamos dizer assim. E você pode criar as máquinas virtuais, as EC2, de forma pública ou você pode utilizar de forma privada na sua rede. A gente vai ver mais sobre rede depois, certo? E é importante você ter em mente o seguinte, a AWS tem diversos tipos de EC2, de instâncias EC2.

**[03:31]** Ela tem o uso geral, que são instâncias com equilíbrio de CPU e memória, que são utilizadas para casos mais genéricos, principalmente aplicações web vão utilizar esse cara. E é importante também um outro ponto. Máquina EC2 é a base para diversos serviços da AWS por EKS você vai utilizar EC2, ECS você vai utilizar EC2 também e você vai definir esse tipo de instância que você vai utilizar então não necessariamente só é quando você for trabalhar diretamente com virtualização que você vai estar lidando com EC2 e esses de instância então ver se essas máquinas de uso geral você vai utilizar porque ela tem um equilíbrio de cpu e de memória interessante e de um caso geral se você tá na dúvida com qual máquina você vai utilizar vai no uso geral que dá bom você tem também máquinas que são otimizadas para computação, elas têm ali um foco em CPU e são usadas em projetos que exigem autoprocessamento. Por quê? Porque o foco dessas máquinas é realmente CPU. Eu também tenho casos de máquinas que têm otimização para memória. Então, se você tem uma aplicação que utiliza muito memória RAM ou algum serviço, algum software que utiliza muito memória RAM, Redis, por exemplo, você vai utilizar esse tipo de máquina que tem otimização em memória RAM, que tem ali uma memória RAM muito maior do que CPU.

**[05:05]** Você tem também máquinas que têm foco em computação acelerada. O que é computação acelerada? GPU. Então, se você está trabalhando com máquinas, com projetos que têm como foco machine learning, por exemplo, você vai utilizar esse tipo de máquina por quê? machine learning, por exemplo, você vai utilizar esse tipo de máquina por quê? Porque você precisa ter GPU, você precisa ter ali placa gráfica para processar dados de ponto flutuante, cálculos de ponto flutuante. Você tem também otimizadas para armazenamento, que são máquinas que tem muito mais foco em história de que vão utilizar e um alto volume de acesso de leitura escrita por exemplo banco de dados então você vai trabalhar com um banco mais que é ele com SQL Server com alguma base de dados você vai utilizar esse tipo de serviço e você tem também serviços otimizados para alta performance, máquinas que são utilizadas para alta performance, como, por exemplo, simuladores e serviços, software, que tem ali uma carga muito alta de processamento.

**[06:19]** Esses são os principais tipos de EC2 que você tem. Se você entrar aqui no link, em Instance Types, você tem aqui a explicação sobre cada tipo de serviço, que eu acabei de falar, e quais são as categorias de instâncias disponíveis em cada um desses tipos. A gente vai trabalhar muito com T3, T2 também, que não está aqui. Otimizadas para computação. Você tem aqui esses tipos já definidos. Aqui tem o código inicial da instância. E aqui se é Medium, Large, Extra Large. E aí cada um deles, se a gente vir aqui embaixo, ele diz quanto de VCPU, quanto de memória, quanto de armazenamento e até quanto também de rede.

**[07:11]** Qual é a taxa de transferência de rede. Então, podem ter casos que você vai ter que utilizar um outro tipo de instância por conta também da velocidade de rede. 19 gigabits por segundo e por aí vai. Então é interessante você, antes de definir qual instância você vai utilizar no seu projeto, dar uma olhada aqui na documentação para entender melhor e escolher a categoria correta. Eu vou colocar o link desse Instance Type na plataforma aí da formação DevOps Pro para que você dê uma olhada, ok? Show de bola. Então, dito isso, eu tenho esses tipos e pegando aquele gráfico comparativo que eu mostrei sobre os tipos de serviço de nuvem, os tipos de serviço que eu tenho disponíveis no mercado, quando a gente fala em Cloud Provider, o infraestrutura como serviço, plataforma como serviço e o software como serviço, onde é que entra a EC2?

**[08:20]** A EC2 entra justamente como o infraestrutura um serviço, como Infrastructure as a Service, meu inglês fantástico aí me ajudando, onde o que ele vai fornecer para você? Ele vai fornecer rede, armazenamento, servidores e virtualização. Sistema operacional, middleware, runtime, dados e aplicação, você vai ter que gerenciar esse cara. Você vai ser responsável por todos esses elementos aqui no Cloud Provider. Beleza?

---

← [AWS CLI](../m04-iam/dp14-m04-a04-aws-cli.md) · [Criando uma máquina Windows](../m05-ec2/dp14-m05-a02-criando-uma-maquina-windows.md) →
